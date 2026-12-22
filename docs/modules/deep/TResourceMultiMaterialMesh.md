# TResourceMultiMaterialMesh · 多材质网格资源表

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-meshresource` · 状态 **needs_test** · 置信度 **确定**（结构/计数/引用为只读重算；`UsefulnessMask` 的位义是数据推断，未实测）
>
> 机器可读版：`data/modules/deep/TResourceMultiMaterialMesh.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读解析）+ `data/reports/schema_reference.json` + `data/packs/_base_mesh.spk`（= vfs 的 `mesh_all.spk`）。本次用只读 Python 重算全部计数，未启动游戏、未改游戏数据。

## 0. 一句话

**真正的 3D 网格叶子资源**：只有 `FileName`（指向 `mesh_all.spk` 内的 `.Ase2NdfBin` 多材质网格）与 `UsefulnessMask`（引擎级资源用途位掩码，**不是** LOD 选择器）。它被 `TDepictionDescriptor.MeshDescriptor`（15,906 次）以及导弹挂载、炮塔骨架的 `MeshDescriptor`（489 / 130 次）引用；10,871 个对象只对应 6,025 个文件。T-34 的三张网格是 **#87908（high）/ #87909（mid）/ #87910（low）**。

## 1. 在对象图里的位置

```text
Unit_T34_85M #19914
 └ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
    └ Depiction → TTimelyReceiverFactoryCarrier #41578
       └ DepictionTemplate → TDepictionTemplate #53658
          ├ Selector → TWreckageAndLodSelector #58999
          │      HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000
          └ DepictionAlternatives[6] → TDepictionDescriptor
              ├ #70657 high        ─┐
              ├ #70660 wreckedhigh ─┴─→ MeshDescriptor → TResourceMultiMaterialMesh #87908  (…/RDA/T-34/T-34.Ase2NdfBin)
              ├ #70658 mid         ─┐
              ├ #70661 wreckedmid  ─┴─→ MeshDescriptor → TResourceMultiMaterialMesh #87909  (…/RDA/T-34_MID/T-34_MID.Ase2NdfBin)
              ├ #70659 low         ─┐
              └ #70662 wreckedlow  ─┴─→ MeshDescriptor → TResourceMultiMaterialMesh #87910  (…/RDA/LODS/T-34_LOW.Ase2NdfBin)

TResourceMultiMaterialMesh（只有两个字段，纯叶子，无 ObjectReference 出边）
 ├ FileName        TableStringFile → 虚拟路径；运行时到 mesh_all.spk 的字典/资源表里查
 └ UsefulnessMask  UInt32          → 引擎资源用途位掩码；运行时对象 +0x10
```

- **谁引用它**（全库仅 3 个类、3 个字段名，全部叫 `MeshDescriptor`）：`TDepictionDescriptor` 15,906 次、`TMissileCarriageConnoisseur` 489 次、`TTurretSkeletonModuleDescriptor` 130 次；合计 16,525 次 / 10,403 个不同目标，**无其它引用者**。
- **它引用谁**：没有 ObjectReference；`FileName` 是字符串路径（不是 `@` 引用），`UsefulnessMask` 是整数。运行时才把路径解析为 `TFileName`（字符串 + 根 id）进入网格包。
- **它不参与 LOD 选择**：LOD/残骸由 `TDepictionTemplate.Selector`（`TWreckageAndLodSelector`）+ `TDepictionDescriptor.SelectorId` 决定，本类只是选中后落到的网格指针。

## 2. 全库数据画像

### 2.1 声明属性（就 2 个）

| 属性 | 类型 | 填充 | 值域 |
|---|---|---:|---|
| `FileName` | TableStringFile（0x1C，4 字节字符串池索引） | 10,871 / 10,871 | 6,025 条唯一路径；全部 `.Ase2NdfBin`（10,867）或 `.Ase2NDFBin`（4） |
| `UsefulnessMask` | UInt32 | 10,871 / 10,871 | 10 个值（见 2.2），无空、无 0 |

无第三属性，**没有 `ClassNameForDebug`**。它与 `data/reports/schema_reference.json` 的条目一致（objects 10871）。规模是全库第 3 大（在 TDepictionDescriptor 15,909、TModuleSelector 10,918 之后；本 NDF 实测）。

### 2.2 `UsefulnessMask` 完整分布（10 个值）

| 值 | 十六进制 | 位拆分 | 数量 | 数据上关联的内容 |
|---:|---|---|---:|---|
| 262145 | 0x40001 | bit18 + bit0 | 3,333 | 坦克/飞机/直升机/舰船/车辆等的主流 3D 资产组 |
| 81920 | 0x14000 | bit14 + bit16 | 2,233 | 弹药/炸弹/挂架/BG/场景道具/空模型（低位为 0） |
| 262146 | 0x40002 | bit18 + bit1 | 1,698 | 同 0x40000 组，另一变体位（**T-34 三张都是这个**） |
| 524289 | 0x80001 | bit19 + bit0 | 1,612 | 步兵 + 步兵武器（Ammo/Armes） |
| 524290 | 0x80002 | bit19 + bit1 | 816 | 步兵，同组另一变体位 |
| 2097154 | 0x200002 | bit21 + bit1 | 337 | 轮式/轻装甲 APC/IFV/侦察/后勤/ATGM 等 |
| 2097153 | 0x200001 | bit21 + bit0 | 325 | 同 0x200000 组，另一变体位 |
| 131073 | 0x20001 | bit17 + bit0 | 300 | 支援（炮兵/防空）为主；同一位也用于单位图标贴图 |
| 131074 | 0x20002 | bit17 + bit1 | 216 | 支援为主，同组另一变体位 |
| 65538 | 0x10002 | bit16 + bit1 | 1 | 未引用的 `Decors/campagne_dynamique/port.Ase2NdfBin`（#114588） |

出现过的位只有 **0, 1, 14, 16, 17, 18, 19, 21**（OR = `0x2F4003`）；按实例计：bit0 5,570、bit1 3,068、bit14 2,233、bit16 2,234、bit17 516、bit18 5,031、bit19 2,428、bit21 662。

### 2.3 `FileName` 分布

- **6,025 条唯一路径**：`GameData:` 10,869 条实例（6,023 条路径）/ `CommonData:` 2 条实例（#18564、#94137）。路径方案：`GameData:/Assets/3D/Units/...` 为主。
- 一级目录（按实例）：`Units` 10,856 / `Decors` 13 / `Editor` 1 / `Misc` 1。
- `Units` 下的下一级：**`Ammo` 2,385**（`Missiles` 1701、`Bombes` 483、`Pylones` 18、`Armes` 183；另有 `Units/Common/BG` 14）、国家目录 `URSS` 829、`US` 607、`CHI` 409、`ITA` 396、`POL` 392、`RDA` 388、`UK` 385、`NK` 383、`FR` 367、`SA` 361、`CZ` 358、`ISR` 352、`YUG` 349、`FIN` 320、`RFA` 304、`ROK` 301、`HOL` 300、`ANZ` 277、`CAN` 275、`JAP` 257、`SWE` 249、`DAN` 246、`NOR` 241、`USMC` 111、`Common` 14、`campagne_dynamique` 13。
- **扩展名**：10,867 条 `.Ase2NdfBin` + 4 条 `.Ase2NDFBin`（大写 NDF；全是 CZ Su-25：#80647、#93758、#93759、#108239）。
- **LOD 命名规律**（见 docs/MODELING_GUIDE.md §4）：high = `<model>/<model>.Ase2NdfBin`；mid = `<model>_MID/<model>_MID.Ase2NdfBin`；low = `LODS/<model>_LOW.Ase2NdfBin`。按实例 basename 含 `_MID` 1,805 条、`_LOW` 1,807 条（唯一路径 1,677 / 1,661 条）；`_mid`/`_low` 并不是所有单位都有。
- 两个 `CommonData:` 特殊项：`CommonData:/Assets/3D/Editor/FxBatiment.Ase2NdfBin`（#18564）与 `CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`（#94137，空模型，被 #81200 high 描述符引用）；两者 mask 都是 81920。

### 2.4 重名、孤儿与共享

- 10,871 个对象 → 6,025 条路径：只有 **4,568 条路径恰好 1 个对象**；其余 1,457 条路径被多个对象指向。重名 Top：**AIM_9_Sidewinder 297 个对象**、FAB_500 96、AIM_120_Amraam 80、Hellfire 76、Mk_20_Rockeye_II 60、Malyutka 59、R_60_Molniya 59、AIM_7_Sparrow 55、Shturm 54、AGM_65_Maverick 53、Mk_77 52、R_73_Vympel 52、Kub 50、Strela 50、Mk_82 47。
- **468 个对象没有任何入引用**（4.3%），它们落在 439 条路径上，且这 468 个对象的路径**全都**同时被对象引用（即重复副本）。例：`#114947`（URSS T-34 的第二份对象）、`#114282`（ANZ ASLAV_25_FSV）…。其中 1 个是唯一 65538 的 #114588。
- **145 条唯一路径在不同对象上带不同的 `UsefulnessMask`**（mask 是对象级、不是文件级）。组合前几：`{262145,262146}` 54、`{262145,2097153}` 30、`{262146,2097154}` 28、`{131073,262145}` 17、`{131074,262146}` 5；例：Berliet_Exocet、Crotale、Gepard_1A2、HQ-61。同一条路径的多个对象**不是同一对象**，不能拿路径当身份。
- 对象级入引用：1 次 → 4,900、2 次 → 5,014、3 次 → 359、4 次 → 130；单对象最多 4 次引用（如 `#34448` 2K12_Kub、`#34608` 9K35_Strela10、`#34616` 9K37_Buk、`#34623` 9K37_Buk_M1、`#35228` BMP-1P 都是 ×4）。

### 2.5 入引用画像（16,525 次）

| 引用类 | 字段 | 次数 | 不同目标 | 备注 |
|---|---|---:|---:|---|
| `TDepictionDescriptor` | `MeshDescriptor` | 15,906 | 10,403 | high 5143 / mid 2648 / low 2630 / wreckedhigh 1831 / wreckedmid 1827 / wreckedlow 1827；15,909 个 descriptor 里只有 3 个没指到 mesh |
| `TMissileCarriageConnoisseur` | `MeshDescriptor` | 489 | 489 | 489 个实例**全部**有该字段（导弹挂载外观） |
| `TTurretSkeletonModuleDescriptor` | `MeshDescriptor` | 130 | 130 | 130 个实例**全部**有该字段（炮塔骨架） |
| **合计** | | **16,525** | **10,403**（= 95.7%） | 无其它类/属性；不同目标数恰等于 TDepictionDescriptor 的目标数，三类共用同一批目标 |

## 3. 两个声明属性逐条

### 3.1 `FileName`（TableStringFile，10,871/10,871）

**含义**：一个 `.Ase2NdfBin` 虚拟路径，指向 `mesh_all.spk`（MESH/PCPC v7 包）里的一个**多材质网格**条目。该条目是若干 `SingleMaterialMeshes` 子部件（附带材质/IBUF/VBUF）的组合——`mesh_all.spk` 有 6,142 个字典条目，`MultiMaterialMeshes` 6,142 条、`SingleMaterialMeshes` 9,963 条。本类自己不持有网格序号/哈希：NDF 里只有路径字符串；引擎运行时把它变成 `TFileName` 再去包中查。

**典型值**：见 §2.3。最常被问的 T-34：

| mesh | FileName | 结果 |
|---|---|---|
| #87908 | `GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin` | high 与 wreckedhigh 共用 |
| #87909 | `GameData:/Assets/3D/Units/RDA/T-34_MID/T-34_MID.Ase2NdfBin` | mid 与 wreckedmid 共用 |
| #87910 | `GameData:/Assets/3D/Units/RDA/LODS/T-34_LOW.Ase2NdfBin` | low 与 wreckedlow 共用 |

**怎么改**：**克隆后**改（见 §6）。路径必须保留出厂原文的**大小写**（见 §5.2 / §7）；路径必须存在于 `mesh_all.spk`，且历史上只有被原版 NDF 引用过的网格可实例化；换全新几何四层一起动（mesh/skeleton/NDF/texobject）。

### 3.2 `UsefulnessMask`（UInt32，10,871/10,871）

**含义**：引擎级“资源用途”位掩码（C++ 基类 `TResourceDescriptorWithUsefulnessMask`，运行时对象 +0x10 拷贝该值）。不是大小、不是质量等级、不是 LOD 位。**它在本类不是 LOD 位**：5,174/5,175 个 `TDepictionTemplate` 的 6 个档位全用同一 mask；唯一例外是 ZTQ-62G 的模板 `#54237`（见 §7）。同名字段还用于 `TUIResourceTexture`、`TGfxDescriptorAnimation`、`TResourceTexture`、`TResourceDescriptorTextureAnimation`，说明这是**跨资源类型的全引擎位制**（究竟哪一位代表哪种加载/预载集合，官方无文档）。

**典型值**：§2.2 的 10 个值。T-34 的三张（RDA 这三条路径各只对应一个对象）全为 **262146 = 0x40002 = bit18 + bit1**。`2` 是 0x40000 组的变体位，常与 T-34 的 PACT 图标同侧（见 3.3）。

**怎么改**：**原样抄**（T-34 保留 262146）。它是普通 UInt32，可 `set`，但没有官方位名；改动的后果未测（T-MESH-06/07）。换成别的供体的网格时，连供体的 `UsefulnessMask` 一起抄，别把 A 的 FileName 和 B 的 mask 混搭。

### 3.3 位义能推到哪里（推断，非官方）

数据能确定的：

1. **高位 = 内容族**（与目录/单位类型强相关）：`0x20000` 的 516 个对象在单位层面以支援（Factory=13 炮兵/防空）为主（169 个单位中 160 个 SUP、9 个 Factory=VEH 的机动防空）；`0x40000`（5,031）以坦克、飞机、直升机、舰船等为主；`0x80000`（2,428）几乎全是 `Infanterie`（2,246 中的 2,245）+ `Ammo/Armes`（183）；`0x200000`（662）以轮式/轻装甲 APC/IFV/侦察/后勤/ATGM 为主；`0x14000`（2,233）= `Ammo/Missiles` 1701 + `Ammo/Bombes` 483 + `Ammo/Pylones` 18 + `Units/Common/BG` 14 + 4 个直升机 `Pod_*` + `campagne_dynamique` 11 + Editor 1 + Misc 1；`0x10000` 只 1 条未引用的 `port.Ase2NdfBin`。
2. **低两位是成对的“变体位”**（…01 对 …02）：在同为 `TUIResourceTexture` 的单位图标上，`UnitsIcons/OTAN/` 1,545 条全是 **131073**（低=1），`UnitsIcons/PACT/` 1,046 条全是 **131074**（低=2）；T-34 的图标 `#28613` 正是 `UnitsIcons/PACT/T34_85M.png`、mask 131074，和它的三张网格（262146）同带 bit1。**看起来 1=OTAN、2=PACT 的变体位**。
3. **但 3D 网格不是严格阵营位**：能同时对上同单位图标与网格低两位的 1,831 个单位里，只有 1,504（82.1%）一致，327 个不一致（例：URSS BTR-90 网格 262145 而图标 131074；SWE AMOS 网格 2097154 而图标 131073；ITA M47 网格 262146 而图标 131073）。所以 3D 网格的低两位可能是按资产批次/模型来源填的，或与图标不是同一套语义。**不要把它当严格阵营或 LOD 用**。
4. **同一路径可带不同 mask**（145 条），说明 mask 是对象级属性。

**未确定**：上述位号没有官方/社区枚举名；没有找到反汇编调用点说明引擎拿它做哪种筛选（预载/资源列表/加载优先级只是合理解释）。社区 `field_docs.json` 只写“用途掩码／网格用途位掩码”。

### 3.4 为什么不是 LOD 选择器

- 5,174/5,175 个模板的 6 个 descriptor（high/mid/low/wreckedhigh/wreckedmid/wreckedlow）共用同一 mask；T-34 六条全 262146。
- 同一个 high 组内既有 262145 也有 262146，LOD 高低与 mask 无相关（§2.2 的 high 分布：262145 1224、262146 522、81920 2208、524289 547、…）。
- LOD 的真正开关是 `TDepictionDescriptor.SelectorId` 与 `TWreckageAndLodSelector` 的阈值（#58999：HighMidLimit 20000.0、MidLowLimit 45000.0、WreckedHighMidLimit 10000.0、WreckedMidLowLimit 25000.0）；选择器键名 high/mid/low/wreckedhigh/wreckedmid/wreckedlow。

唯一的反例是 **Unit_Type_62G_CHI #20034（ZTQ-62G）** 的模板 `#54237`：它的 high/wreckedhigh = 262146，mid/low = 262145（同一模板的 3 个 mesh 对象混用两种 mask）。这更像填值不一致，而不是按 LOD 的语义（见 open_questions）。

## 4. T-34 的三张网格（#87908 / #87909 / #87910）

| mesh 对象 | live descriptor | wrecked descriptor | FileName | UsefulnessMask | refcount |
|---|---|---|---|---|---:|
| **#87908** | #70657 `high`（无 DisabledOperators） | #70660 `wreckedhigh`（禁 14 个算子） | `GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin` | 262146 | 2 |
| **#87909** | #70658 `mid`（禁 11 个算子） | #70661 `wreckedmid`（禁 14 个） | `GameData:/Assets/3D/Units/RDA/T-34_MID/T-34_MID.Ase2NdfBin` | 262146 | 2 |
| **#87910** | #70659 `low`（禁 14 个算子） | #70662 `wreckedlow`（禁 14 个） | `GameData:/Assets/3D/Units/RDA/LODS/T-34_LOW.Ase2NdfBin` | 262146 | 2 |

- **完整链**：`Unit_T34_85M #19914 → Modules['ApparenceModel'] → #28611 → Depiction #41578 → DepictionTemplate #53658 → DepictionAlternatives[6] = #70657..#70662 → #87908/#87909/#87910`。T-34 的 selector 是 `#58999`（全库 1,832 个模板共用的单例）。
- **每个 mesh 只被 2 个 descriptor 引用**（自己的 live + wrecked），没有其它单位用 RDA 的这三条路径；同国/邻国 T-34 有自家路径：YUG #87902..#87904、POL #87912..#87914、NK #88301..#88303、URSS #88305..#88307；URSS 另有无人引用的 #114947（FileName 与 #88305 相同）。
- **“三张”各是什么**：按 docs/MODELING_GUIDE.md §4 的命名规律就是同一模型的 **高/中/低三档 LOD**（`<model>` / `<model>_MID` / `LODS/<model>_LOW`）；wrecked 三档**不是独立网格**，而是把同样的 3 个对象再挂一次。`SelectorId` 是选择关键字；`high` 的 0 个禁用算子、`mid` 11、`low` 14 表示远/坏档禁用更多骨骼算子（动画）。
- **T-34 相关交叉证据**：T-34 的图标 `TUIResourceTexture #28613` 路径是 `GameData:/Assets/2D/Interface/Common/UnitsIcons/PACT/T34_85M.png`、mask 131074（低两位=2 / bit1），与三张 mesh 的 262146（低两位=2 / bit1）同为 PACT 侧；T-34 是 RDA 的 “KPz T-34/85M”（`Unit_T34_85M`，Factory 9 = 坦克页签）。六条描述符落在 3 个网格对象上，每档 live + wrecked 共用同一个对象——在 `TResourceMultiMaterialMesh` 这一层，三张的 mask 完全一样。

## 5. 资源本体：mesh_all.spk 与运行时

### 5.1 所有引用路径真的都在包里

- `data/packs/_base_mesh.spk` 的 MD5 `646140AB2F41EDC870F38226B1645EDA` 与 `data/reports/vfs_index.json` 中 `pc\mesh\pack\gfxdescriptor\mesh_all.spk` 的 MD5 一致。
- `core/spkmesh.Spk()` 读出：`mesh_count=6142`、解析 6142 条、`MultiMaterialMeshes` 6142 条、`SingleMaterialMeshes` 9963 条、vbuf 7265、ibuf 5873。
- 把 NDF 的 6,025 条唯一路径按“反斜杠 + 小写”归一后，**全部命中**（0 条缺失）；包内 6,142 条里 117 条未被本类引用（可能由动画等其它类使用）。
- 包字典里的路径是小写（`assets\3d\units\...\...ase2ndfbin`），NDF 的 `FileName` 是混合大小写；**不要用 `lower()` 后的值回写 NDF**（见 5.2）。

### 5.2 实测过的路径行为（历史证据，供判断）

| 改法 | 结果 | 出处 |
|---|---|---|
| FileName → 另一个**原版 NDF 已在引用**的出厂路径（M1 → `…/USMC/LAV_25/LAV_25.Ase2NdfBin`） | ✅ 卡面小预览、部署后模型都变成 LAV-25 | HANDOVER §12.38 |
| FileName → 包里有、但**原版 NDF 从未引用**的网格（M1_Abrams_Dest、Bambou 等） | ❌ 选卡即崩 `0x146DBE2`（TMeshLifeOwner 空指针） | HANDOVER §12.38–12.39；ENGINE_LOAD_RE_FINAL §2–3 |
| FileName → **不在包中**的全新路径 | ❌ 崩 `0xC8637D`（更早的失败点） | HANDOVER §9.2.34 |
| 把出厂混合大小写的路径改成**全小写**（包字典本来小写） | ❌ 进战斗崩 | ENGINE_LOAD_RE_FINAL §7.1 |
| 2026-12-02 `newpath_install.py` 四层配方（新 mesh 节点 + 新 skeleton 叶子/新 sk_idx + NDF ASCII/OBJ Unicode + texobject） | ✅ T-80U→T-80X 显示 LAV-25；M1→M1_Abramx 卡面/部署正常 | MODELING_GUIDE §12；AUTO_OBJ_IMPORT_LOG |
| 2026-12-09（Epic 更新后）同样的新路径配方（T-34 高/中模、T-80X） | ❌ 又在 `0x146DBE2`（TMeshLifeOwner）崩；T-34 是 2 subpart 高模、mid 虽 1 subpart 也崩 | NEWPATH_T34_ANALYSIS §2、§8–9 |
| 把 descriptor 接到**孤儿重复对象**（FileName 与在用对象相同，如 #114947） | 未测（T-MESH-08） | — |

> 结论：**只换模型 = 把 `FileName` 指向另一条出厂/已引用路径**；**加新模型 = 另一条艰难的线**，不是本类两个字段能单独解决的。`FileName` 就是游戏内模型来源（不是军械库大预览；大预览有缓存）。

### 5.3 运行时对象与 TFileName

- 本类的 C++ 基类链含 `TResourceDescriptorWithUsefulnessMask` / `TResourceDescriptorOneFile`；失败资源 `#85376` 的 NDF `UsefulnessMask=0x200001` 与运行时实例 `+0x10` 一致（PLAN_NEWPATH2、HANDOVER 5816）。
- 冻结对象布局笔记：`+0x10`=UsefulnessMask，`+0x1C` 名字指针，`+0x20`=u16（根 id），`+0x24`=载入句柄，`+0x28`=已载数据；失败时 `+0x28=0`。
- `FileName` 在运行时变成 `TFileName={TString*, u16 根 id}`；`GameData:/CommonData:` 是根前缀，`u16` 是运行时补出的根 id（不是扩展名，也不随改路径失效）。引擎按名查 mesh pack 的 hash 表；未命中时异步请求、最终 `+0x28` 仍为 0。
- 载入期访问：引擎在**进战斗/实例化单位**时才真正解析（主菜单不崩、开局崩）。所以主菜单正常不能说明网格链生效（HANDOVER §12.21）。

## 6. 拼装与修改（步骤）

**A. 只是把一个单位换成另一个已有模型（最稳）**

1. 用 `unit_editor.py tree Unit_X` 或编辑器对象页，沿 `ApparenceModel → Depiction → DepictionTemplate → DepictionAlternatives` 找到每个 `TDepictionDescriptor.MeshDescriptor` 的目标 mesh 对象 id（T-34 例见 §4）。
2. 在克隆链 / 克隆单位上 **clone mesh 对象**（以 T-34 high 为例，对象 id 以项目为准）：
   ```text
   python core\unit_editor.py clone-module tresourcemultimaterialmesh_87908 --id g_mesh_high
   python core\unit_editor.py set g_mesh_high FileName "str:GameData:/Assets/3D/Units/RDA/T-34_MID/T-34_MID.Ase2NdfBin"
   python core\unit_editor.py set g_mesh_high UsefulnessMask 262146
   ```
   `FileName` 的编辑器语法用 `str:`（TableString）；`UsefulnessMask` 是十进制整数。
3. 改指针：`set tdepictiondescriptor_70657 MeshDescriptor @g_mesh_high`。**T-34 的 high 与 wreckedhigh 共用 #87908**——想只改 live 高模就只接 #70657；想两档一起变就接 #70657 和 #70660。mid/low 同理。
4. 接回单位：`link Unit_GuideTank MainApparenceController g_app`（保持 ApparenceModel 模块；controller 名是 MainApparenceController 不是模块 key）。再把完整外观链（module/carrier/template/6 descriptors）克隆好。
5. 验证：`python core\unit_editor.py check`；再按 lead 的统一测试通道进游戏看（本次没测）。

**B. 只修改本对象的值（不换文件）**：`set g_mesh_high UsefulnessMask 262146` — 但没官方位义，别把它当调 LOD 的旋钮。

**C. 换全新几何**（不是本类单独能办）：`FileName` 指向的新路径要进 mesh_all.spk；按 docs/MODELING_GUIDE.md §12 更新 mesh_all.spk + skeleton_all/skeleton_us + 每层 NDF（ASCII STRG + OBJ Unicode）+ texobject。当前版本先做 T-MESH-10 复核；更稳的是“同名/原路径接管”或把自定义几何写进现有路径。

## 7. 坑

1. **共享叶子**：T-34 的 #87908 被 #70657 high + #70660 wreckedhigh 共用，mid/low 同理；全库 refcount=2 的有 5,014 个、=3 的 359 个、=4 的 130 个。不 clone 就改 `FileName` 会同时改 live 与 wrecked（或 2–4 处）。
2. **10,871 个对象 ↔ 6,025 条 FileName**：一条路径最多 297 个对象（AIM_9_Sidewinder）；468 个对象无引用（439 条路径，都是重复副本）。**不要按 FileName 搜到一个对象就改**（可能改到孤儿，也可能漏掉真正被引用的那个）；要从 descriptor 的 `MeshDescriptor` 走。
3. **FileName 只是路径，不是模型本体**：所有 6,025 条当前路径都在 `mesh_all.spk` 字典里（6,142 条）。指向包外路径 → 历史崩 `0xC8637D`；指向包内有、但原版 NDF 未引用 → 历史崩 `0x146DBE2`。不要以为“路径存在就可渲染”。
4. **大小写按原文匹配**：把 LAV_25 的 NDF FileName 全改小写 → 进战斗崩（ENGINE_LOAD_RE_FINAL §7.1）；包字典里是小写，**不能照抄小写回写 NDF**。保留出厂的混合大小写。
5. **只改编辑器/草稿不改游戏**：网格本体须在 mesh_all.spk 中；新几何要四层（mesh/skeleton/NDF ASCII+OBJ Unicode/texobject）一起动。改坏后的典型症状：不显示或 `TMeshLifeOwner` 空指针崩溃 `0x146DBE2`。
6. **不要用 `UsefulnessMask` 选 LOD**：5,174/5,175 个模板的六档全同 mask；LOD 是 `TDepictionDescriptor.SelectorId` + `TWreckageAndLodSelector` 阈值（T-34 #58999 = 20000/45000；残骸 10000/25000）。
7. **UsefulnessMask 位义无官方文档**：只见过 10 个值（§2.2），社区 docs 只写“网格用途位掩码”。不要发明/归零/把别的组的位混进来；clone 时随 FileName 一起从供体抄；T-34 = 262146。
8. **字段类型别弄混**：`FileName` 是 `TableStringFile`（字符串），`UsefulnessMask` 是 `UInt32`（整数），都不是 ObjectReference；编辑器 `set` 时前者要 `str:`，后者写 262146；不要写 `@id`。
9. **4 条 `.Ase2NDFBin`（大写 NDF）** 全是 CZ Su-25（#80647/#93758/#93759/#108239）；不要为了“统一”而乱改扩展名大小写。
10. **2 条 `CommonData:` 不是普通单位模型**：#18564 `Editor/FxBatiment`（被 #18561 high 引用）、#94137 `Misc/Rien` 空模型（被 #81200 high 引用，光环等共用）。这些对象/模板多为共享，clone 时保持引用或一起 clone。
11. **mask 是对象级**：145 条路径在不同对象上有多个 mask；别按文件名“统一 mask”。
12. **本类没有 `ClassNameForDebug`**，只有 `FileName`/`UsefulnessMask` 两字段；调试要用 id + 父 `MeshDescriptor` 链定位。
13. **同名 `MeshDescriptor` 不只在单位外观上**：`TMissileCarriageConnoisseur`（489）与 `TTurretSkeletonModuleDescriptor`（130）也指本类；共享网格被这两类用到时，改一处会连带影响导弹挂载/炮塔骨架。
14. **新路径的版本反复**：2026-11-19/20 追加/新路径失败 → 2026-12-02 四层配方成功 → 2026-12-09 Epic 更新后同样配方又在 TMeshLifeOwner 崩。**别向用户承诺“改 FileName 就能上新模型”**；现有可用的是出厂路径接管/同名换几何。
15. **wrecked 三档不是独立网格**：它们分别复用 live 的 #87908/#87909/#87910；只改 high 的 FileName（对象本身）而不管 wreckedhigh 会一起变，想只改一份要先 clone 或重接。
16. 唯一的混 mask 模板是 ZTQ-62G `#54237`（high 262146 / mid+low 262145）；不要把它当“mask 选 LOD”的证据，当作填值差异更合理。

## 8. 未决问题

1. **UsefulnessMask 位义**：没有官方/社区权威说明（`field_docs.json` 只写“网格用途位掩码”）；高位分组只是数据相关；低位 1/2 与图标 OTAN/PACT 严格对应，但 3D 网格仅 82.1% 与图标一致（327 反例）。没找到枚举名/反汇编调用点，也不知改动它后果。
2. **145 条同路径多 mask 的成因**（例 Gepard_1A2 `{262145,131074}`、HQ-61 `{131073,262146}`）：是复制/重接留下的旧值，还是按使用方分组？
3. **468 个无引用重复对象**（439 条路径，如 #114947 URSS T-34）从何而来、引擎会不会按 FileName 把同路径的孤儿也载入？T-MESH-08 可测。
4. **ZTQ-62G 模板 #54237** 的 high=262146 / mid+low=262145 是手误还是按 LOD 区分？这是唯一反例。
5. **低两位 327 个反例的规则**（DLC 批次/国别/模型作者？）：为什么 TUIResourceTexture 的 OTAN/PACT 严格，3D 网格不严格。
6. **高位为何这样分**（支援 0x20000、步兵 0x80000、坦克飞机舰船 0x40000、轮式轻装甲 0x200000）：是预载/资源列表分组还是别的用途？未获引擎验证。
7. **4 条 `.Ase2NDFBin`**（CZ Su-25）是笔误吗？引擎是否做了大小写归一（它们目前在用）；“按原文大小写”又为何能把混合大小写匹配到包字典的小写名字（中间有规范化表）。
8. **新路径在当前版本（2026-12-09 Epic 更新后）的准确状态**：12-02 配方与 12-09 TMeshLifeOwner 失败的差别、是否当前版本可用，均未复核；本类 FileName 用全新路径的完整注册需求未穷尽。
9. **FileName 缺省/空字符串**无样本（10,871 全有值）；解析失败后的引擎兜底（回退 Rien？空模型？崩溃？）未测。
10. T-34 三张 mesh 只被 T-34_85M 的 live+wrecked descriptor 引用；POL/NK/URSS/YUG 的 T-34 用各自路径，是否有其它未发现的复用/共享关系，未穷尽。

## 9. 实验规格（全部 `not_run`，lead 统一通道执行；本次未启动游戏）

| ID | 改法 | 预期 / 判断 |
|---|---|---|
| T-MESH-01 | 克隆 #87908（保留 262146），只把克隆 FileName → `…/RDA/T-34_MID/T-34_MID.Ase2NdfBin`，只把 #70657（high）的 MeshDescriptor 接克隆体，#70660 仍指 #87908 | 近景变中模；wreckedhigh 不变 → 验证共享边界。两档都接克隆体则一起变。 |
| T-MESH-02 | 克隆 #87908，FileName → `…/RDA/LODS/T-34_LOW.Ase2NdfBin`，接 high+wreckedhigh | high 档直接显示低模 → 外观链只看 FileName，不看路径里有没有 LOD 字样 |
| T-MESH-03 | 克隆 #87908，FileName 改成全小写；接 high/wreckedhigh | 复核现版本是否仍大小写敏感（2026-11-20 同类实验为进战斗崩） |
| T-MESH-04 | 克隆 #87908，FileName → 包里有、原版 NDF 未引用的路径（例 `…/US/M1_Abrams/M1_Abrams_Dest.Ase2NdfBin`） | 复核是否仍选卡崩 `0x146DBE2`（历史结果） |
| T-MESH-05 | 克隆 #87908，FileName → 不存在的路径（保留 GameData: 前缀） | 预期不显示或崩；历史新路径不在包 → `0xC8637D` |
| T-MESH-06 | 克隆 #87908，只改 UsefulnessMask：262146→262145、→0、→81920 三组，FileName 不变 | 无视觉差异 → mask 可能只影响未知加载集合；模型消失/加载失败 → 参与筛选 |
| T-MESH-07 | 克隆 T-34 high mesh，UsefulnessMask → 2097153（轻型车组） | 与 T-MESH-06 对照；判断高位组是否有加载语义 |
| T-MESH-08 | 把 #114947（URSS T-34 孤儿重复对象，路径/掩码与在用对象相同）接给某单位 high 的 MeshDescriptor | 正常 → 按路径实例化、孤儿可用；崩 → 对象身份/引用图有影响 |
| T-MESH-09 | 克隆 #87908 为 g_mesh，把两个单位（或 high+wreckedhigh）都接 g_mesh，再只改一次 g_mesh.FileName | 两处一起变 → 验证共享/克隆策略，给编辑器提示用 |
| T-MESH-10 | 按 MODELING_GUIDE §12 的 newpath_install 流程（新 mesh 节点 + 新 skeleton 名/sk_idx + NDF ASCII/Unicode + texobject）在当前版本复做 T-80U→T-80X | 确认 2026-12-09 后新路径是否仍 `0x146DBE2`；12-02 曾成功 |
| T-MESH-11 | 不改任何 mesh 对象，把 T-34 high 的 MeshDescriptor 从 #87908 直接指到 #87909（mid） | high 档显示中模；mid 仍指 #87909 → 两个 SelectorId 共用同一 mesh |
| T-MESH-12 | 把 T-34 mid 的 mask 改成 262146（与 high 同）、high 保持 262145，构造 ZTQ-62G 式混合，比较表现 | 验证是否存在按 LOD 的 mask 语义；模板 #54237 是自然对照 |

## 10. 证据与来源

**关键可核查证据（只读重算）**

- 10,871 个实例、恰好 2 属性；`FileName`（TableStringFile）10,871/10,871、`UsefulnessMask`（UInt32）10,871/10,871；无第三属性、无 `ClassNameForDebug`。
- `UsefulnessMask` 只有 10 个值（§2.2：262145 3333、81920 2233、262146 1698、524289 1612、524290 816、2097154 337、2097153 325、131073 300、131074 216、65538 1）；出现位 `{0,1,14,16,17,18,19,21}`。
- `FileName` 去重 6,025 条；`GameData` 10,869 / `CommonData` 2；`.Ase2NdfBin` 10,867 + `.Ase2NDFBin` 4；`Units` 10,856 / `Decors` 13 / `Editor` 1 / `Misc` 1；Units 下 Ammo 2,385、URSS 829、US 607、CHI 409；basename 含 `_MID` 1,805 / `_LOW` 1,807。
- 重名：4,568 条路径 1 个对象；最多 AIM_9_Sidewinder 297、FAB_500 96、AIM_120_Amraam 80、Hellfire 76；145 条路径带多个 mask；468 个无引用对象（439 条路径，全为重复副本）。
- 入引用 16,525：`TDepictionDescriptor.MeshDescriptor` 15,906、`TMissileCarriageConnoisseur.MeshDescriptor` 489、`TTurretSkeletonModuleDescriptor.MeshDescriptor` 130；不同目标 10,403；refcount 1→4900、2→5014、3→359、4→130。
- TDepictionDescriptor 按 SelectorId：high 5143、mid 2648、low 2630、wreckedhigh 1831、wreckedmid 1827、wreckedlow 1827。
- 模板 5,175 个中 5,174 个六档同 mask；唯一例外 #54237（Unit_Type_62G_CHI #20034）：high/wreckedhigh 262146、mid/low 262145。
- T-34 六条 descriptor 的 mesh、mask、refcount 如 §4；RDA 三条路径各只对应一个 mesh 对象；T-34 图标 #28613 = `UnitsIcons/PACT/T34_85M.png`、131074；UnitsIcons/OTAN 1545 条全 131073、PACT 1046 条全 131074；单位 mesh 低两位与图标低两位一致 1,504/1,831（82.1%）。
- 包：`_base_mesh.spk` MD5 与 vfs 的 `mesh_all.spk` 一致；mesh_count 6,142；MultiMaterialMeshes 6,142、SingleMaterialMeshes 9,963、vbuf 7,265、ibuf 5,873；NDF 6,025 条唯一路径归一后 0 缺失；包内 117 条未被本类引用。
- 运行时：NDF #85376 的 `UsefulnessMask=0x200001` 与运行时 `+0x10` 一致；`+0x1C` 名字指针、`+0x20` u16 根 id、`+0x24` 句柄、`+0x28` 已载数据（失败 0）；`TFileName={TString*, u16}`。
- 实测：改 FileName 到已有出厂路径 → 游戏内模型变（M1→LAV-25）；到包内未引用路径 → `0x146DBE2`；到包外新路径 → `0xC8637D`；全小写 → 崩；2026-12-02 newpath_install 四层配方曾成功；2026-12-09 Epic 更新后同配方失败。
- 结构旁证：WRG-Patcher `RenderRules.h`（L361–366、L403–405）把本类当恰有 FileName+UsefulnessMask 的终端；`GraphEquivalence.h`（L449–481）要求 FileName 之外属性一致。

**参考 / 查过的资料**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` 的 `TResourceMultiMaterialMesh` 条目。
- `docs/modules/03-visual.md`（旧浅层底稿；本次修正了“扩展名全是 `.ase2ndfbin`”的小误差，并补全引用/路径/mask 分布）。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7、§4.5；`docs/NDF_DATA_GRAMMAR.md` §5.1；`docs/UNIT_SCHEMA.md`（10871 / 2 属性）；`docs/SCRIPTING.md`（读过，无本类字段级说明）。
- `docs/MODEL_NAMING_GUIDE.md`（LOD/骨骼命名）；`docs/MODEL_FORMAT_REFERENCE.md` §2（MESH/PCPC v7 包）§7（写回）；`docs/MODELING_GUIDE.md` §4、§12（新路径配方与限制）。
- `docs/ENGINE_LOAD_RE_FINAL.md` §2–3、§7.1（大小写）、§8；`docs/NEWPATH_T34_ANALYSIS.md`（2026-12-09 新路径失败）；`docs/AUTO_OBJ_IMPORT_LOG.md`（2026-12-02 新路径成功）；`docs/AUTO_MODEL_LOG.md`。
- `archive/shelved/docs/archive/handover/HANDOVER.md` §9.2.34、§12.14–12.21、§12.38–12.39；`archive/shelved/docs/archive/plans/PLAN_NEWPATH2.md`（含运行时 `+0x10`、TFileName 根 id）、`PLAN_NEWPATH.md`。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §10；`archive/research/rd_mod-src/model.md` §3（Type_85_IIM 三档 LOD 路径例）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（Models and LODs；无字段级位义）、`tutorials/visuals/export-model.md`、`tutorials/visual-author.md`、`parameters/units.md`（Factory=卡组页签）。
- `archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h`、`GraphEquivalence.h`（把本类当 FileName+UsefulnessMask 两字段终端）。
- `archive/shelved/bigmek_data/schema/field_docs.json`（`UsefulnessMask`：『网格用途位掩码』，社区整理，非官方）。
- `data/packs/_base_mesh.spk`（= vfs 的 `mesh_all.spk`）、`data/reports/vfs_index.json`、`data/reports/pack_trees.json`。
- web_search（2026-12-21）：`"UsefulnessMask" Wargame Red Dragon`、`"TResourceMultiMaterialMesh"`、`"TResourceDescriptorWithUsefulnessMask"`、`"UsefulnessMask" NDF`、`Eugen` —— 无字段级权威说明；grep.app 连接超时、GitHub 代码搜索需登录（401）。

> 备注：完整机器可读档案（15 条 pitfalls、20 条 evidence、15 条 sources、12 条 tests、10 条 open_questions）在 `data/modules/deep/TResourceMultiMaterialMesh.json`；本文与之一致。
