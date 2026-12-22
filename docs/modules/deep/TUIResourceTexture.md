# TUIResourceTexture · UI 贴图资源表

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-uiresource` · 状态 **needs_test** · 置信度 **确定**（结构/计数/引用为只读重算；`UsefulnessMask` 位义与 `AsynchronousTextureSourceCarac` 的加载语义仍是数据推断，未实测）
>
> 机器可读版：`data/modules/deep/TUIResourceTexture.json`。数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，只读解析）+ `data/reports/schema_reference.json` + 只读打开游戏 `Data/WarGame/PC/116084/130278/ZZ_4.dat` 与 `48574/ZZ_4.dat` 的贴图包列表。本次未启动游戏、未改 NDF、未改游戏文件。

## 0. 一句话

**所有 2D 界面贴图的共享叶子资源**：只有 `FileName`（.png/.tga 逻辑路径，实际是 PPK 里小写 `.tgv`）、`UsefulnessMask`（按 UI 家族分区的用途位掩码）和可选的 `AsynchronousTextureSourceCarac`（4,681 个全是同一 TRAN 引用）。9 个类 / 13 个字段共 **14,620 条入引用 → 4,797 个不同对象**，覆盖单位卡图、武器图标、标签、运输图标、战略事件图与光标；T-34 的卡图是 **#28613**。

## 1. 在对象图里的位置

```text
TUniteAuSolDescriptor #19914 Unit_T34_85M
 ├ TextureForInterface ─────────────────────────────→ TUIResourceTexture #28613  PACT/T34_85M.png  (131074)
 ├ Modules[WeaponManager] → selector #28612 → Default #41579
 │    ├ Turret[0] #53659 → Mount[0] #70663 → TAmmunition #87905 → InterfaceWeaponTexture → #99323 AP  (147456)
 │    │                    Mount[1] #70664 → TAmmunition #87906 → InterfaceWeaponTexture → #99324 HE  (147456)
 │    └ Turret[1] #53660 → Mount[0] #70665 → TAmmunition #81197 → InterfaceWeaponTexture → #94135 DshK (147456)
 ├ Modules[Transportable] #21209 → TransportedTexture → #34669 transport_armored.png  (8404992)
 └ Modules[CompanyUnit] #28610 → #41577 → CompanyDescriptor #53657 → Modules[Label] #70656 → #87907
      ├ RTSTexture        → #94390 LabelIcons/RTS/NATO_Armored.png        (81920，271 次)
      ├ NATOTexture       → #94391 LabelIcons/NATO/NATO_Armored.png       (81920，271 次)
      ├ UnidentifiedNATO  → #94112 LabelIcons/RTS/NATO_Unidentified.png   (81920，2,194 次)
      └ UnidentifiedRTS   → #94113 LabelIcons/NATO/NATO_Unidentified.png  (81920，2,194 次)

TUIResourceTexture（3 个声明属性，没有任何 ObjectReference 出边，没有 ClassNameForDebug）
 ├ FileName                    TableStringFile     → "GameData:/Assets/2D/Interface/.../xxx.png"  → 贴图包内 .tgv
 ├ UsefulnessMask              UInt32              → 8 个值，按 UI 家族分区（不是 LOD）
 └ AsynchronousTextureSourceCarac  TransTableReference（可选，4,681/5,063）→ TRAN #66
```

- **谁引用它**：9 个类、13 个字段；除 `TStrategicMapEventPopupDescriptor.Texture` 是混合类型（362 个 TUI + 2 个 TRAN）外均为 ObjectReference。合计 14,620 次，指向 4,797 个不同对象（94.75%），没有其它类/字段。完整表见 §2.5。
- **它引用谁**：**没有 ObjectReference 出边**。`FileName` 是 TableStringFile 字符串；`UsefulnessMask` 是 UInt32；`AsynchronousTextureSourceCarac` 是 TRAN 名称引用（不是对象引用）。运行期才由引擎把 FileName 解析到贴图包里的 TGV。
- **它不在 3D 外观链里**：3D 模型是 `ApparenceModel → Depiction → DepictionTemplate → TDepictionDescriptor → TResourceMultiMaterialMesh`（见 `TResourceMultiMaterialMesh.md`）；卡图/武器图标/标签是**另一条** 2D 链，挂在单位的 `TextureForInterface`、弹药的 `InterfaceWeaponTexture`、标签模块的四字段等上面。两者只有 `UsefulnessMask` 同名字段可对照（见 §2.2）。
- **T-34_85M #19914 一共可达 9 个 TUIResourceTexture**，详见 §4。

## 2. 全库数据画像

### 2.1 声明属性（正好 3 个）

| 属性 | 类型 | 填充 | 值域 / 说明 |
|---|---|---:|---|
| `FileName` | TableStringFile（0x1C，4 字节字符串池索引） | 5,063 / 5,063 | 5,063 条**全部唯一**；5,059 `GameData:` + 4 `CommonData:`；`.png` 4,893 + `.PNG` 166 + `.tga` 4 |
| `UsefulnessMask` | UInt32 | 5,063 / 5,063 | **8 个值**（见 2.2），无 0、无空 |
| `AsynchronousTextureSourceCarac` | TransTableReference（4 字节 TRAN 索引） | 4,681 / 5,063（92.5%） | **全部 = TRAN #66** `Typeface3D_Title_CompensatePostProcess`；缺的 382 个 = 381 事件图 + 1 Area 图 |

- 实际对象的属性集只有两种：382 个 `{FileName, UsefulnessMask}`；4,681 个 `{FileName, UsefulnessMask, AsynchronousTextureSourceCarac}`。**没有第四属性，也没有 `ClassNameForDebug`**。
- 与 `data/reports/schema_reference.json` 的条目一致（objects 5063、3 props、填充 5063/5063/4681）。规模在全库排第 8（前 7：TDepictionDescriptor 15,909、TModuleSelector 10,918、TResourceMultiMaterialMesh 10,871、TAcknowUnitDescriptor 6,580、TSoundDescriptor 6,117、TSoundStream 5,938、TDepictionTemplate 5,175；之后是 TMountedWeaponDescriptor 4,986）。
- 数据源 `data/ndf/everything.ndfbin` 是工作区里已解压的主库副本；原始 `NDF_Win.dat` 里的同名成员本次无法直接 zlib 解压（压缩体变体），所以全部计数以工作区主库为准。

### 2.2 `UsefulnessMask` 完整分布（8 个值）

| 值 | 十六进制 | 置位 | 数量 | 数据上对应的贴图家族 |
|---:|---|---|---:|---|
| 147456 | 0x24000 | bit17 + bit14 | 1,931 | `InterfaceWeaponsTexture` 1,924 + 7 个 `CompanyIcon` |
| 131073 | 0x20001 | bit17 + bit0 | 1,546 | `UnitsIcons/OTAN` 1,545 + `CompanyIcon/FOB.png` 1 |
| 131074 | 0x20002 | bit17 + bit1 | 1,047 | `UnitsIcons/PACT` 1,046 + `Filler_Transport.png` 1 |
| 67125248 | 0x4004000 | bit26 + bit14 | 381 | `UseStrategic/Events` 381（全部） |
| 81920 | 0x14000 | bit16 + bit14 | 111 | `LabelIcons` 110 + `UseInGame/Area/com_unit_big.png` 1 |
| 8404992 | 0x804000 | bit23 + bit14 | 32 | `LabelIcons` 22 + `Zone_*` 5 + `CompanyIcon` 5 |
| 4210688 | 0x404000 | bit22 + bit14 | 11 | `TacticalCursors` 11（全部） |
| 540672 | 0x84000 | bit19 + bit14 | 4 | `CommonData …/Interface/F2` 调试按钮 4（全部 `.tga`） |

出现过的位（按实例）：bit0 1,546、bit1 1,047、bit14 2,470、bit16 111、bit17 4,524、bit19 4、bit22 11、bit23 32、bit26 381。

**数据上能说的**：

1. **值按 UI 家族分区，一家一码**：`InterfaceWeaponsTexture` 全 147456；OTAN 单位卡图全 131073；PACT 全 131074；事件全 67125248；光标全 4210688；F2 全 540672；Zone 全 8404992。混合情况只在“一个 mask 兼管的小杂项族”（147456 带 7 个公司图标；81920 带 1 个 Area；8404992 带 22 个标签 + 5 个 Zone + 5 个公司图标；131073 带 FOB.png；131074 带 Filler_Transport）。
2. **只有 131073 / 131074 这两个值带 bit0/bit1**：131073 = 0x20001 对应 OTAN 卡图目录（低两位=1；另包 `CompanyIcon/FOB.png`），131074 = 0x20002 对应 PACT 卡图目录（低两位=2；另包 `Filler_Transport.png`）。其余 6 个值全都是 **0x4000（bit14）| 一个高位**。带 bit14 的实例 2,470 个；不带 bit14 的 2,593 个 = OTAN 卡图 1,545 + PACT 卡图 1,046 + Filler_Transport 1 + FOB.png 1。
3. **与 `TResourceMultiMaterialMesh` 的对照**：同名字段在 mesh 类有 10 个值，TUI 有 8 个值；两者交集只有 `{81920, 131073, 131074}`。但同一个值在两类的对象族完全不同：
   - TUI 的 81920 = 标签图；mesh 的 81920 = 弹药/炸弹/场景道具/空模型（2,233 个 mesh）。
   - TUI 的 131073 / 131074 = OTAN / PACT 卡图；mesh 的 131073 / 131074 主要是支援类 3D 模型（300 / 216 个），且 mesh 上的低两位并非严格阵营（旧档：与图标一致 1,504/1,831 = 82.1%）。
   - 所以：**同名、同值不代表跨类同义**。在 TUI 里把它当“贴图用途组/加载组”的标签用；不要拿 mesh 的位义来改 TUI。
4. **它不是 LOD / 画质 / 尺寸**：TUI 没有 LOD 概念，本类也没有 SelectorId/档次字段；5,063 个对象里一个 FileName 只对应一个 mask，无同路径双 mask 的情况（因为路径全唯一）。

**未确定**：bit 的具体引擎用途（预载分组？异步流式？缓存键？）没有官方或社区枚举名；改动后果未测（T-UI-02）。

### 2.3 `FileName` 分布

| 目录（`GameData:/Assets/2D/Interface/` 下；注明者除外） | 数量 | mask |
|---|---:|---|
| `Common/UnitsIcons/OTAN` | 1,545 | 131073 |
| `Common/UnitsIcons/PACT` | 1,046 | 131074 |
| `Common/UnitsIcons/Filler_Transport.png` | 1 | 131074 |
| `Common/InterfaceWeaponsTexture` | 1,924 | 147456 |
| `UseStrategic/Events` | 381 | 67125248 |
| `UseInGame/LabelIcons` | 132（RTS 56、NATO 54、顶层 22） | 81920 ×110 / 8404992 ×22 |
| `InterfaceWithMipmap/DLC2`（顶层 `Assets/2D/InterfaceWithMipmap/…`） | 5 | 8404992 |
| `UseInGame/Area` | 1（`com_unit_big.png`） | 81920 |
| `Common/CompanyIcon` | 13 | 147456 ×7 / 8404992 ×5 / 131073 ×1 |
| `Common/TacticalCursors` | 11 | 4210688 |
| `CommonData:/Assets/2D/Interface/F2` | 4（全部 `.tga`） | 540672 |

- 前缀：`GameData:` 5,059、`CommonData:` 4（4 个 F2 调试按钮 `StatButtonDebug*.tga`）。顶层：`Assets/2D/Interface` 5,058、`Assets/2D/InterfaceWithMipmap` 5。
- 扩展名按原始大小写：`.png` 4,893、`.PNG` 166（164 张 Events + 2 张 Label BG：`Texture_Label_BG_AdjustedArtilleryShot.PNG`、`Texture_Label_BG_Critic.PNG`）、`.tga` 4。
- **5,063 条路径全部唯一**（`FileName` 去重 = 5,063；小写归一后也无重名）。这跟 3D mesh 类“10,871 对象 ↔ 6,025 路径”形成对比：TUI 没有同路径多对象，**共享只发生在对象层**。

### 2.4 共享、唯一性与无引用

- 4,797 个对象被至少引用 1 次（94.75%），**266 个没有任何入引用**（5.25%）。
- refcount 直方图（小值）：1→4,566、2→83、3→34、4→12、5→5、6→6、7→2、8→4、9→2；>9 的长尾从 14 一直到 2,194。
- **最多共享的贴图**（对象 id / 路径 / 入引用数）：
  - #94112 `LabelIcons/RTS/NATO_Unidentified.png` — 2,194
  - #94113 `LabelIcons/NATO/NATO_Unidentified.png` — 2,194
  - #20885 `UnitsIcons/Filler_Transport.png` — 655
  - #94390 / #94391 `RTS|NATO/NATO_Armored.png` — 各 271
  - #94287 / #94288 `RTS|NATO/NATO_Infantry.png` — 各 137
  - #94378 / #94379 `RTS|NATO/NATO_Recon_Armored.png` — 各 107
  - #100159 / #100160 `RTS|NATO/NATO_Attack_Helico.png` — 各 95
  - #34569 `LabelIcons/Transport_REGINF.png` — 92；#94399 `NATO/NATO_Transport_IFV.png` — 89；#100739/#100740 — 87；#94398 — 86；#94394/#94395 — 85 …
- **266 个无引用对象**的家族分布：Events 227、LabelIcons 16、CompanyIcon 13（全部 13 个都无引用）、F2 4（全部）、TacticalCursors 3、OTAN 2（`Video_Maverick.png`、`Video_Sidewinder.png`）、InterfaceWithMipmap 1（`Zone_NOBODY.png`）。其中 227/381 张事件图（59.6%）没有弹窗引用；381 张里只有 154 张被 `TStrategicMapEventPopupDescriptor.Texture` 使用。
- **T-34 的 9 个 TUI 里**：#28613 / #99323 / #99324 / #94135 是 refcount=1（私有）；#34669 被 3 个运输模块共用；#94390/#94391 各 271 次、#94112/#94113 各 2,194 次（全库通用标签图）。

### 2.5 入引用画像（14,620 次 / 9 类 / 13 字段）

| 引用类 | 字段 | 次数 | 不同目标 | 备注 |
|---|---|---:|---:|---|
| `TUniteAuSolDescriptor` | `TextureForInterface` | 2,204 | 2,204 | 2,204 个地面单位 **100%** 有；一单位一张、无共享 |
| `TUniteAuSolDescriptor` | `TextureTransportForInterface` | 1,017 | 363 | 1,017/2,204 有；#20885 Filler 独占 655 次；其余 362 张各 1 次 |
| `TAmmunition` | `InterfaceWeaponTexture` | 1,925 | 1,924 | 1,925/2,092 有；唯一共享 #95914 `ATO54_flamethrower.png`（2 个弹药） |
| `TWargameLabelModuleDescriptor` | `NATOTexture` | 2,195 | 47 | 2,196 个模块里只有 #114235 缺 |
| `TWargameLabelModuleDescriptor` | `RTSTexture` | 2,195 | 48 | 同上 |
| `TWargameLabelModuleDescriptor` | `UnidentifiedNATO` | 2,194 | 1 | 全部 → #94112（RTS 目录） |
| `TWargameLabelModuleDescriptor` | `UnidentifiedRTS` | 2,194 | 1 | 全部 → #94113（NATO 目录） |
| `TStrategicMapEventPopupDescriptor` | `Texture` | 362 | 154 | 365 个实例：362 个 TUI + 2 个 TRAN + 1 个无值 |
| `TTransportableModuleDescriptor` | `TransportedTexture` | 290 | 15 | 290/290 有；最多 #34569 92 次 |
| `TUniteDescriptor` | `TextureForInterface` | 23 | 23 | 全是 23 个 `Building_FOB_*`；2,641 个里只有 23 个 |
| `TMouseCursorAnimationSoftware` | `TextureList` | 12 | 8 | 8 个实例；#115080 列表里 #115088 重复 5 次 |
| `TTFSCommand_UISymbol` | `Texture` | 5 | 5 | #18622 Area + 4 张 Zone_* |
| `TDebugLabelDescriptor` | `TextureBG` | 4 | 4 | #113483/#113488/#113497/#113501 |
| **合计** | | **14,620** | **4,797** | 无其它类或字段；不同字段的目标有重叠（标签/图标共享） |

## 3. 三个声明属性逐条

### 3.1 `FileName`（TableStringFile，5,063/5,063）

**含义**：2D UI 贴图的逻辑路径。`GameData:/Assets/2D/Interface/...` 或 `CommonData:/Assets/2D/Interface/...`；后缀写 `.png`（少量 `.PNG`、4 个 `.tga`）。它**不是包内真实文件名**：包内对应物是 `/pc/texture/assets/2d/.../xxx.tgv`（全小写）。

**典型值**：见 §2.3。T-34 卡图 #28613：
`GameData:/Assets/2D/Interface/Common/UnitsIcons/PACT/T34_85M.png` → 实际 TGV `pc/texture/assets/2d/interface/common/unitsicons/pact/t34_85m.tgv`（TGV 头：v2、compressed=1、164×84、DXT1、mip_count=1、5,824 B——与 rd_mod 文档说的“164×84 单层 mip DXT1/BC1”一致）。

**怎么改**：

- 先 **clone 本对象**，别直接改共享对象（见 §6-1）。编辑器里 `set <id> FileName "str:GameData:/...png"`（JSON `{"$str": ...}`），不是 `@id`。
- **换现成图**：把克隆体的 FileName 改成同家族另一条已存在路径（卡图例：`PACT/T34_85M1.png`；武器图标例：`Canon_HE_85mm_S53.png`），并保留供体的 mask 与 async 字段。
- **换新图**：得把新的 TGV 写进正确的贴图包（见 §3.4），再在 NDF 里写新路径；只改 NDF 路径包内没有 TGV 是不行的（本次未测兜底，T-UI-03/04）。
- 按原文保留大小写（`.PNG` 166 条）；不要用 FileName 反查对象（5,063 条全唯一，不存在同名对象副本）。

### 3.2 `UsefulnessMask`（UInt32，5,063/5,063）

**含义**：贴图用途/分组位掩码。数据上按 UI 家族整齐分区（§2.2）。**不是 LOD、不是透明度、不是尺寸**；也不是“资源被谁引用”的计数。

**典型值**：8 个值，见 §2.2。T-34 卡图=131074（PACT），武器图标=147456，标签=81920，transport_armored=8404992。`0x4000` 出现在除单位卡图外的全部 6 个非卡图值里；单位卡图的 131073/131074 是 0x20000 加低两位 1/2，恰与 OTAN/PACT 目录对应。

**怎么改**：按家族整套抄供体的 `FileName + UsefulnessMask + AsynchronousTextureSourceCarac`。不要置 0、不要拿 mesh 的 mask 顶替、不要把它当加载开关。改 `131074→131073` 会怎样未测（T-UI-02）——可能只影响未知的资源分组，也可能影响部件/阵营筛选。

### 3.3 `AsynchronousTextureSourceCarac`（TransTableReference，4,681/5,063）

**含义**：字段名直译“异步贴图源特征”；社区 field_docs 写“UI 纹理的异步加载源参数”（sample 是 66）。它是全局 TRAN 名称表的索引，**不是 ObjectReference**。4,681 个有值实例**全部 = TRAN #66 `Typeface3D_Title_CompensatePostProcess`**（TRAN 表 16,219 项；TRAN #66 只被这个字段用）。疑似“用哪套异步贴图源/加载配置”，但具体引擎语义无官方说明。

**典型值**：4,681/5,063 有值，值全部相同。**恰好缺省的 382 个 = 381 张 Events（mask 67125248 全部）+ #18622 `UseInGame/Area/com_unit_big.png`（mask 81920）**。区域图、公司图标、事件图以外的所有贴图族（卡图、武器、标签、Zone、光标、F2）都有它。T-34 的 9 个 TUI 都有。

**怎么改**：原样保留/复制即可。语法 `set <id> AsynchronousTextureSourceCarac "tran:Typeface3D_Title_CompensatePostProcess"`（JSON `{"$tran": ...}`）。事件图与 com_unit_big 本来没有——克隆它们时不要擅自补；卡图也不要贸然删（未测，T-UI-09）。

**与 WSD 源的一处矛盾（重要）**：Toolkit 保存的 `.unit.wsd` 里同字段写的是
`AsynchronousTextureSourceCarac : t09 = $/M3D/Divers/TextureSourceCaracChooser/TextureType_TextureAnimationUnitIcone_Asynchrone`
（见 `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd`）。TRAN 表里确实有 `TextureSourceCaracChooser`（#71）与 `TextureType_TextureAnimationUnitIcone_Asynchrone`（#72），且 `NDF_Win.dat` 里存在 `pc/ndf/nonpatchable/system3d/texturesourcecaracchooser.ndfbin`（6,042 B；原始压缩体本次未能解压）。但编译后的字段值是 TRAN #66（字面像字体材质名）。两者是等价别名、编辑器友好名还是版本差异，未定（见 §7-2）。

### 3.4 路径 → PPK → TGV（只读校验）

- **路径映射**（本库 5,063/5,063 全部命中，0 缺失）：
  - `GameData:/Assets/2D/Interface/.../X.png` → `pc/texture/assets/2d/interface/.../x.tgv`
  - `CommonData:/Assets/2D/Interface/F2/X.tga` → `pc/texture/assets/2d/interface/f2/x.tgv`
  - 即：去掉 `GameData:/` 或 `CommonData:/`，前面加 `pc/texture/`，整条小写，扩展名换成 `.tgv`。
- **实际归属**（按最新层优先）：
  - `commoninterface.ppk`：**4,916** 条（卡图 2,592 含 Filler、武器 1,924、Events 381、TacticalCursors 11、CompanyIcon 8）
  - `vfxbank_gfxeverything.ppk`：**143** 条（LabelIcons 132、CompanyIcon 5、InterfaceWithMipmap 5、Area 1）
  - `debugpack.ppk`：**4** 条（F2 `.tga` 的 TGV）
- **游戏里的包结构（只读观察）**：
  - `Data/WarGame/PC/116084/130278/ZZ_4.dat`（外层 edat）→ 成员 `pc/texture/pack/commoninterface.ppk`：**8,192 字节头 + 内嵌 edat v2**；解出内层后 **5,339 个条目，全部 `.tgv`**；其中 4,916 个被 TUIResourceTexture 引用，423 个未被本类引用。
  - `Data/WarGame/PC/48574/ZZ_4.dat` → `vfxbank_gfxeverything.ppk`（164 条）、`debugpack.ppk`（9 条）。被引用的 143 / 4 个如上。
  - 基础层 48574 也有一个旧 `commoninterface.ppk`（4,913 条），被 116084/130278 层覆盖；同路径在多层出现。
- **TGV 头（T-34 卡图）**：`version 2 / is_compressed 1 / width 164 / height 84 / image 164×84 / mip_count 1 / pixel_format "DXT1"`，文件 5,824 B。格式见 `docs/NDF_FORMAT.md` §5；改写卡图就是把这个 `.tgv`（在 `commoninterface.ppk` 里）替换掉，NFD 的 FileName 不用动。
- rd_mod 已游戏内验证：保持 FileName 不变，替换 commoninterface.ppk 内的 TGV 可换卡图（ZTZ-100、DF-17）；新路径通过 `Edat.add_sibling` 新增 TGV 条目也做过（ZTZ-99A）。本团队只读校验了“路径全部有对应 TGV”，未在本轮游戏内复核。

## 4. T-34 的 9 张 UI 贴图

| # | TUI 对象 | FileName（`GameData:/Assets/2D/Interface/` 开头） | mask | refcount | 谁指向它 / 用途 |
|---:|---|---|---:|---:|---|
| 1 | **#28613** | `Common/UnitsIcons/PACT/T34_85M.png` | 131074 | 1 | #19914 `TextureForInterface` — **军械库卡图** |
| 2 | **#99323** | `Common/InterfaceWeaponsTexture/Canon_AP_85mm_S53.png` | 147456 | 1 | `TAmmunition #87905.InterfaceWeaponTexture` — AP 弹图标（Turret[0] Mount[0]） |
| 3 | **#99324** | `Common/InterfaceWeaponsTexture/Canon_HE_85mm_S53.png` | 147456 | 1 | `TAmmunition #87906.InterfaceWeaponTexture` — HE 弹图标（Mount[1]） |
| 4 | **#94135** | `Common/InterfaceWeaponsTexture/12_7_mm_DshK_heavy_machine_gun.png` | 147456 | 1 | `TAmmunition #81197.InterfaceWeaponTexture` — 机枪图标（Turret[1] Mount[0]） |
| 5 | **#34669** | `UseInGame/LabelIcons/transport_armored.png` | 8404992 | 3 | `Modules[Transportable] #21209.TransportedTexture` — **被运载单位的类别标签** |
| 6 | **#94390** | `UseInGame/LabelIcons/RTS/NATO_Armored.png` | 81920 | 271 | 标签模块 #87907 `RTSTexture` |
| 7 | **#94391** | `UseInGame/LabelIcons/NATO/NATO_Armored.png` | 81920 | 271 | 标签模块 #87907 `NATOTexture` |
| 8 | **#94112** | `UseInGame/LabelIcons/RTS/NATO_Unidentified.png` | 81920 | 2,194 | 标签模块 #87907 `UnidentifiedNATO`（**目录是 RTS**） |
| 9 | **#94113** | `UseInGame/LabelIcons/NATO/NATO_Unidentified.png` | 81920 | 2,194 | 标签模块 #87907 `UnidentifiedRTS`（**目录是 NATO**） |

**找路细节**（从 #19914 出发）：

- 卡图：`#19914.TextureForInterface → #28613`（唯一；T-34 没有 `TextureTransportForInterface`）。
- 武器：`Modules[WeaponManager] → selector #28612 → Default #41579 → TurretDescriptorList[0] #53659 → MountedWeaponDescriptorList[0] #70663 → Ammunition #87905 → #99323`；`[1] #70664 → #87906 → #99324`；`TurretDescriptorList[1] #53660 → Mount[0] #70665 → #81197 → #94135`。
- 标签：`Modules[CompanyUnit] → selector #28610 → Default #41577 (TCompanyUnitModuleDescriptor) → CompanyDescriptor #53657 (TUniteDescriptor) → Modules[Label] → selector #70656 → Default #87907 (TWargameLabelModuleDescriptor) → 四个字段`。
- 运输：`Modules[Transportable] #21209 (TTransportableModuleDescriptor).TransportedTexture → #34669`。

**两个关键观察**：

1. **标签四张全部是全局共享的**：#94112/#94113 各 2,194 次、#94390/#94391 各 271 次——改它们会影响几乎所有带标签的单位。改 T-34 标签必须 clone 标签 TUI 并重接 #87907 的字段。#87907 本身目前只被 #70656.Default 引用（refcount=1，独占 T-34 的公司链），但仍建议 clone。
2. **未识别字段的目录是交叉的（全库 2,194 个模块完全一致）**：`UnidentifiedNATO → LabelIcons/RTS/…`，`UnidentifiedRTS → LabelIcons/NATO/…`；而 `NATOTexture → NATO/…`、`RTSTexture → RTS/…` 是正序。按字段名选/换图会选错，**以 FileName 为准**。

**同系对照**：`T-34B #19913 → #28608`（`PACT/T34B.png`，131074）；`T-34_85M1 #19915 → #28618`（`PACT/T34_85M1.png`，131074）。三者都是 PACT 卡图、mask 131074。

**卡图本体**：`pc/texture/assets/2d/interface/common/unitsicons/pact/t34_85m.tgv` 在 `commoninterface.ppk` 内；头为 v2 / compressed / 164×84 / DXT1 / 1 mip / 5,824 B。

## 5. 怎么用 / 怎么改

### A. 换一张单位的卡图（最稳，已有现成图）

1. 定位单位对象（T-34_85M = #19914），读 `TextureForInterface` → #28613。
2. 在克隆链/克隆单位里 **clone 本对象**：
   `python core/unit_editor.py clone-module tuiresourcetexture_28613 --id g_card_tui`
3. `python core/unit_editor.py set g_card_tui FileName "str:GameData:/Assets/2D/Interface/Common/UnitsIcons/PACT/T34_85M1.png"`
   保持 `UsefulnessMask 131074`、`tran:Typeface3D_Title_CompensatePostProcess` 不动（与供体一致）。
4. `python core/unit_editor.py set unit:Unit_T34_85M TextureForInterface @g_card_tui`（或在克隆单位上重接）
5. `python core/unit_editor.py check`；真正的游戏验证走 lead 的统一测试通道（T-UI-01）。

> 当前 `data/editor/project.json` 对 T-34 只导入了 5 个 TUI：`tuiresourcetexture_28613 / 99323 / 99324 / 94135 / 34669`。四张标签图不在导入集合里（它们挂在外部 CompanyDescriptor #53657 的 #87907 上）——在 `/unit` 里只改那 5 个节点不会改标签。

### B. 换武器图标

从弹药出发（T-34 的 #87905 / #87906 / #81197）→ `InterfaceWeaponTexture` → 对应的 TUI（#99323/#99324/#94135）。clone 这个 TUI，改 FileName 到同族另一张 `InterfaceWeaponsTexture/*.png`（例如 AP 想显示 HE 图：`Canon_HE_85mm_S53.png`），保持 mask 147456，然后把弹药的 `InterfaceWeaponTexture` 重接（T-UI-06）。**不要改 3D 外观/材质贴图**。

### C. 换成自己的新图

1. 按 rd_mod §7 的配方：原图 RGBA → 中心裁切缩到 **164×84** → BC1/DXT1 → 单 mip TGV v2（`t34_85m.tgv` 就是 164×84 DXT1）。
2. 放进 `pc/texture/assets/2d/interface/common/unitsicons/.../xxx.tgv`：
   - 卡图/武器/事件/光标/多数公司图标 → `commoninterface.ppk`
   - LabelIcons / InterfaceWithMipmap / Area → `vfxbank_gfxeverything.ppk`
   - F2 调试按钮 → `debugpack.ppk`
3. `commoninterface.ppk` 嵌在 `ZZ_4.dat` 里，自身是“8,192 B 头 + 内层 edat v2”，要重建两层容器（rd_mod 的 Edat.add_sibling / 重建 PPK 流程）。已有的 TGV 原位替换替换卡图已被 rd_mod 在其它单位上验证（ZTZ-100/DF-17）。
4. 在 NDF 里写新路径（或在已有路径上替换 TGV 内容）。
5. 只改 NDF 路径、包里没有 TGV：未测，预期空白/默认/失败（T-UI-03/04）。

### D. 换标签图

必须动标签链：**公司描述符 #53657 的 Modules[Label] → selector #70656 → Default #87907** 的四个字段（#94390/#94391/#94112/#94113 是全局通用，不能直接改）。要么 clone #87907（连带 clone TUI）把字段改向克隆的 TUI，要么改了公司链里的标签模块。编辑器现成的 T-34 导入不含这四张（见上）。

### E. 战略事件图 / 光标 / 其他

- 事件弹窗：`TStrategicMapEventPopupDescriptor.Texture`（365 个里 362 个 TUI、2 个 TRAN、1 个缺）。事件图 mask 67125248、**没有** AsynchronousTextureSourceCarac；381 张里只有 154 张被用到。
- 光标：`TMouseCursorAnimationSoftware.TextureList`（8 个对象、12 次、8 个目标）；`TextureList` 里可以重复同一个引用（#115080 引用 #115088 ×5）。
- UI 命令符号：`TTFSCommand_UISymbol.Texture`（5 个：Area + 4 Zone）。调试标签底图：`TDebugLabelDescriptor.TextureBG`（4 个）。

## 6. 坑

1. **共享对象远比“路径重复”危险**：5,063 对象 ↔ 5,063 条唯一 FileName，但 #94112/#94113 各被 2,194 个字段用、#20885 655 次、#94390/#94391 271 次。改前 clone 本对象再重接；不要改共享叶子。T-34 的 #28613/#99323/#99324/#94135 是私有，但 #34669 有 3 次引用、四张标签图是全局通用。
2. **别按 FileName 找“另一个副本”**：5,063 条全唯一（大小写归一后也无重名）。同名贴图看起来重复是多个字段指同一个对象。要从上游字段找对象 id。
3. **FileName 不是包内物理名**：包内全是 `.tgv` 小写；NDF 里是 `.png/.PNG/.tga` 混合大小写。不要拿 `.png` 去游戏文件里找，也不要未验证就把 TGV 的路径大小写当 NDF 字符串用。
4. **新图要进对 PPK**：4,916 commoninterface / 143 vfxbank_gfxeverything / 4 debugpack；commoninterface 藏在 ZZ_4.dat 的两层 EDAT 里。只改 NDF 路径没用。
5. **UsefulnessMask 不是 LOD/质量开关**：按 UI 家族原样抄供体；不要置 0 或把 3D mesh 的 mask 搬来用（两类的同值含义不同）。改动后果未测（T-UI-02）。
6. **AsynchronousTextureSourceCarac 不是 ObjectReference**：写 `@id` 会错；值只有 TRAN #66（`Typeface3D_Title_CompensatePostProcess`）；缺省 382 个 = 381 事件 + 1 Area。别给事件图补、别给卡图删。
7. **大小写**：166 条 `.PNG`（164 事件 + 2 Label BG）+ 4 条 `.tga`；不要全局小写化（3D mesh 有“全小写进战斗崩”的先例，TUI 未测，T-UI-11）。
8. **卡图 ≠ 3D 外观**：`TUniteAuSolDescriptor.TextureForInterface`（不是 `ApparenceModel/Depiction`）；武器图标 = `TAmmunition.InterfaceWeaponTexture`（不是材质贴图）。
9. **两个 transport 字段不一样**：`TextureTransportForInterface`（1,017 个单位的运输卡背/被运载卡图；T-34 没有）≠ `TTransportableModuleDescriptor.TransportedTexture`（290 个模块的运输类别标签；T-34 #21209→#34669）。接错字段会显示错图或没图。
10. **未识别标签字段目录是交叉的**：`UnidentifiedNATO→RTS/…`、`UnidentifiedRTS→NATO/…`（全库一致）；`NATOTexture→NATO/…`、`RTSTexture→RTS/…`。以 FileName 为准，别按字段名选图。
11. **T-34 的 4 张标签图不在 project.json 的 5 个 TUI 里**：它们在外部公司链 #53657→#87907 上。在 `/unit` 只改那 5 个 TUI 不会改标签。
12. **266 个无引用对象不是模板**：Events 227、LabelIcons 16、CompanyIcon 13（全部）、F2 4（全部）、TacticalCursors 3、OTAN 2（Video_*）、Zone_NOBODY 1。它们可能被别处 NDF/动态引用；不要删、不要改；换卡图请从单位字段出发。
13. **Event popup `Texture` 是混合类型**：362 TUI + 2 TRAN（ShowRoomTexture_IconRankVeteran / …Tired）+ 1 个无值；不要假设全是 TUI。
14. **计数陷阱**：TAmmunition.InterfaceWeaponTexture 1,925 次但只有 1,924 个目标（#95914 被 2 个弹药共享）；Unidentified 两字段各 2,194 次其实各只有 1 个目标；#115080 的 TextureList 把 #115088 重复 5 次（12 次→8 个目标）。按对象 id 去重。
15. **别改 TextureMotherCountryForInterface**：它是 TUniteAuSolDescriptor 上的另一个 TransTableReference（国旗/材质名：Typeface3D_TitleMono_CompensatePostProcess、Zoom123、MaterialInterface2D_Blend 等），不是 TUIResourceTexture。社区中文教程（2014）明确说改它会搞崩军械库。
16. **字段缺失是合法现状**：167/2,092 个 TAmmunition 没有 InterfaceWeaponTexture；TWargameLabelModuleDescriptor 2,196 个里 #114235 缺 NATOTexture/RTSTexture，#94085、#114235 缺两个 Unidentified；不要硬补。
17. **尺寸不要乱改**：T-34 卡图 TGV 是 164×84 DXT1 单 mip；rd_mod 的配方是 656×336 RGBA → 缩到 164×84 → BC1。尺寸不对可能变形/越界（未测）。
18. **编辑器只是草稿**：改 `data/editor/project.json` 不会自动写回 NDF/PPK；当前还做不到导出 NDF、写 .dic、换图、打包（`UNIT_AUTHORING_GUIDE.md` §4.8）。真正生效须走 rd_mod/Toolkit 的写回或后续导出器。

## 7. 未决问题

1. **UsefulnessMask 的位义**没有官方/社区权威说明；数据只能证明“按 UI 家族分区”。0x4000 几乎在全部非卡图 TUI 里；单位卡图的 131073/131074 是 0x20000 + 低两位（OTAN/PACT）。高位 bit16/17/19/22/23/26 各对一族。位名、引擎用途、改动后果都未知（T-UI-02）。
2. **AsynchronousTextureSourceCarac 的真实语义与“正确值”**：二进制 4,681 个全是 TRAN #66（`Typeface3D_Title_CompensatePostProcess`，名字像字体材质）；Toolkit WSD 源写 `$/M3D/Divers/TextureSourceCaracChooser/TextureType_TextureAnimationUnitIcone_Asynchrone`；TRAN 表里 #71 是 `TextureSourceCaracChooser`、#72 是那个叶名；`NDF_Win.dat` 里还有 `texturesourcecaracchooser.ndfbin`（6,042 B，压缩体未能解压读取）。两者是等价别名、编辑器友好名还是版本差异？哪个才是引擎真正加载的？
3. 为什么**恰好** 382 个没有 Asynchronous：381 张 Events + 1 张 Area。是这些贴图不走异步加载（省略 = 默认不同步），还是只是省略了默认值？补/删的后果未知。
4. **Unidentified 字段目录交叉**全库一致：`UnidentifiedNATO→RTS/…`、`UnidentifiedRTS→NATO/…`。是引擎按反义读取、字段名写反，还是我们误解了 NATO/RTS 目录语义？未进游戏确认（T-UI-08）。
5. **FileName 缺失/空/包外/包内未引用 TGV** 的引擎兜底未知：空白、默认图还是崩溃？T-UI-03/04 待统一测试通道。
6. **路径→TGV 的解析规则**只在数据上 100% 吻合（小写化 + 换扩展名 + 去前缀 + `pc/texture/`）；引擎是否真按这个规则、是否大小写敏感、多层同名谁覆盖，未从代码证实。T-UI-05/11。
7. **266 个无引用对象**（227 Events、16 LabelIcons、13 CompanyIcon、4 F2、3 TacticalCursors、2 OTAN Video_*、1 Zone_NOBODY）是遗留/动态引用/被别的 NDF 用？本次只扫 `everything.ndfbin`，其它 NDF 未扫。不要据此删除。
8. **everything.ndfbin 之外**：本次只解析 gfx/everything.ndfbin（375 类/126,019 对象）。其它 NDF 文件里可能还有 TUIResourceTexture 的实例或引用；texturesourcecaracchooser.ndfbin 的存在说明系统 3D 侧有独立的贴图源参数配置。
9. **同值 mask 跨类语义**：TUI 与 TResourceMultiMaterialMesh 共有 81920/131073/131074，但对象族完全不同（TUI 81920=标签图、mesh 81920=弹药/炸弹/场景）。是共享引擎枚举、按资源类解释，还是数值巧合？
10. **实测空白**：T-UI-01/06 等“换现成图”本轮未测；rd_mod 的卡图替换/TGV 原位替换已在他单位游戏内验证，但本次只读分析没有启动游戏。

## 8. 实验规格（全部 `not_run`，lead 统一测试通道执行；本次未启动游戏）

| ID | 改法 | 预期 / 判定 |
|---|---|---|
| T-UI-01 | 克隆 #28613，FileName → `PACT/T34_85M1.png`（#28618 现成路径，同族同 mask），只把 #19914.TextureForInterface 指向克隆体 | 军械库卡图变成 T-34/85M1；验证 2D 链直通 |
| T-UI-02 | 克隆 #28613，只把 UsefulnessMask 131074 → 131073（另组 →147456） | 卡面仍正常 → mask 只影响未知加载分组；空白/错图/报错 → 参与资源解析 |
| T-UI-03 | 克隆 #28613，FileName → 新路径 `…/UnitsIcons/PACT/ZZ_TestCard.png`，往 commoninterface.ppk 新条目加 164×84 DXT1 TGV（两层 EDAT），接回 | 新图显示 → 新 UI 路径路线可行；否则记录崩溃/空白 |
| T-UI-04 | 克隆 #28613，FileName → 不存在的 `…/UnitsIcons/PACT/NO_SUCH.png` | 记录兜底：空白卡 / 默认图 / 崩溃；勿用正式存档 |
| T-UI-05 | 克隆 #28613，FileName → 别包里的 `LabelIcons/NATO/NATO_Armored.png` 且 mask→81920 | 若显示 → 跨包全局查找、mask 非硬校验；空白 → 包域/mask 有筛选 |
| T-UI-06 | 克隆 #99323，FileName → `Canon_HE_85mm_S53.png`，#87905.InterfaceWeaponTexture → 克隆体 | AP 弹的武器行图标变 HE 图；验证武器图标独立由本类决定 |
| T-UI-07 | 不克隆，临时改共享 #94112 的 FileName → `NATO/NATO_Armored.png`，看多种单位标签后恢复 | 大量（至多 2,194 个）未识别图标一起变 → 共享边界确认 |
| T-UI-08 | 克隆标签模块 #87907，对调 UnidentifiedNATO/UnidentifiedRTS 引用（#94112↔#94113），看未识别敌军标签 | 判断交叉目录是引擎有意还是数据笔误 |
| T-UI-09 | 克隆 #28613：删 AsynchronousTextureSourceCarac；另一组加回 TRAN #66；也可给 #18622 克隆加 | 判断字段可选性与缺省回退；观察卡图/加载 |
| T-UI-10 | 不改 NDF，原位替换 commoninterface.ppk 内 `t34_85m.tgv` 为另一张 164×84 DXT1 TGV（备份可恢复） | 卡图变新图 → 证实像素来源就是该 TGV；rd_mod 已验过其它单位 |
| T-UI-11 | 克隆 #28613，FileName 的 Assets 之后路径全改小写 | 仍显示 → 路径不区分大小写；空白/崩溃 → 须保留原文大小写 |
| T-UI-12 | 克隆 #28613，FileName → `UseInGame/Area/com_unit_big.png`、mask→81920、不写 Asynchronous 字段 | 显示 Area 图 → 缺 Asynchronous 不影响显示；异常 → 字段/mask 有影响 |

## 9. 证据与来源

**可复核的数据证据（只读重算 `data/ndf/everything.ndfbin`）**

- 5,063 个实例（class_id 78）；属性集只有 `{FileName, UsefulnessMask}` ×382 与 `{FileName, UsefulnessMask, AsynchronousTextureSourceCarac}` ×4,681；无 `ClassNameForDebug`、无第四属性。
- 填充：FileName 5,063、UsefulnessMask 5,063、Asynchronous 4,681。类型：TableStringFile / UInt32 / TransTableReference。
- FileName：5,063 条唯一；GameData 5,059 / CommonData 4；`.png` 4,893 / `.PNG` 166 / `.tga` 4；目录族见 §2.3（OTAN 1,545、PACT 1,046、Filler 1、武器 1,924、Events 381、Label 132、Zone 5、Area 1、CompanyIcon 13、TacticalCursors 11、F2 4）。
- Mask 8 值：147456 1,931、131073 1,546、131074 1,047、67125248 381、81920 111、8404992 32、4210688 11、540672 4。位频：bit0 1546、bit1 1047、bit14 2470、bit16 111、bit17 4524、bit19 4、bit22 11、bit23 32、bit26 381。
- Asynchronous：4,681 个全 = TRAN #66 `Typeface3D_Title_CompensatePostProcess`；缺的 382 = 381 Events + #18622 Area。TRAN 表 16,219 项，TRAN#66 仅此字段用。
- 入引用 14,620 = 9 类 13 字段（见 §2.5 表）；不同目标 4,797（94.75%）；266 个无引用（Events 227、LabelIcons 16、CompanyIcon 13、F2 4、TacticalCursors 3、OTAN 2、InterfaceWithMipmap 1）。
- refcount：1→4,566；2→83；3→34；4→12；5→5；6→6；7→2；8→4；9→2；最长尾到 2,194。Top：#94112/#94113 2194；#20885 655；#94390/#94391 271；#94287/#94288 137；#94378/#94379 107；#100159/#100160 95；#34569 92。
- TWargameLabelModuleDescriptor 2,196 个；NATOTexture/RTSTexture 2,195（缺 #114235），UnidentifiedNATO/RTS 2,194（缺 #94085、#114235）。字段→目录：NATOTexture→NATO 2195、RTSTexture→RTS 2195、UnidentifiedNATO→RTS 2194、UnidentifiedRTS→NATO 2194（反向交叉）。
- T-34 九条 TUI 与链见 §4；#28613 的 TGV 头：v2、compressed=1、164×84、DXT1、mip=1、5,824 B。
- 包：commoninterface.ppk 5,339 个 TGV（4,916 被 TUI 用）、vfxbank_gfxeverything.ppk 164 条（143 用：Label 132 + CompanyIcon 5 + Zone 5 + Area 1）、debugpack.ppk 9 条（4 用）；5,063 条 FileName 全部按规则命中，0 缺失。
- `data/editor/project.json`：T-34 导入的 TUI 仅 5 个（28613/99323/99324/94135/34669），不含四张标签图。
- `TResourceMultiMaterialMesh` 对照：10 个 mask 值，与 TUI 交集 {81920, 131073, 131074}，但家族对应相反/不同。

**查过的资料**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` 的 `TUIResourceTexture` 条目。
- `docs/modules/03-visual.md`（旧浅层稿 `## TUIResourceTexture`）；`docs/modules/00-overview.md` §1/§2。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7（L391）、§4.7（L521-529）、§4.8；`docs/NDF_DATA_GRAMMAR.md` §4.1（L222）；`docs/UNIT_SCHEMA.md`（L48/64/162/221/279）。
- `docs/NDF_FORMAT.md` §5（TGV 结构）；`docs/GAME_FILE_STRUCTURE.md`、`docs/PACKAGE_STRUCTURE.md`；`docs/COMMUNITY_TOOLS.md` L77-79。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/visuals/unit-icon.md`、`replace-texture.md`、`parameters/interface.md`、`parameters/visuals.md`、`parameters/values-and-ownership.md`（toolkit 文档有 Showroom 换图和界面控件，但**没有** TUIResourceTexture 字段级说明）。
- `archive/research/rd_mod-src/development/README.md` §7（立绘＝TUIResourceTexture.FileName → commoninterface.ppk 内 TGV；两层 EDAT；164×84 DXT1）；`archive/research/rd_mod-src/tank_model_creation.md` §6（656×336→164×84 BC1/TGV；`Edat.add_sibling` 新路径）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L33-37（WSD 的 Asynchronous 写法；见 §3.3/§7-2）。
- `archive/shelved/bigmek_data/schema/field_docs.json`（FileName / UsefulnessMask / AsynchronousTextureSourceCarac 的社区 gloss；Asynchronous sample 66）。
- `data/editor/project.json`；`data/reports/pack_trees.json`、`data/reports/vfs_index.json`（`texturesourcecaracchooser.ndfbin` 存在）。
- 只读解包校验：`D:/Program Files/Epic Games/WargameRedDragon/Data/WarGame/PC/116084/130278/ZZ_4.dat` 与 `…/48574/ZZ_4.dat`。
- 社区网页：Eugen 的 [Steel Division Modding Manual](https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf)（搜索摘要：TUIResourceTexture_InGame / _Outgame 加 Modded 后缀；原 PDF 链接 2026-12-21 取全文 404）；[WARNO v210942 changelog](https://steamcommunity.com/app/1611600/discussions/1/564799145566665437/)（移除 `TUIResourceTexture_Common` 模板）；[Steam 评论里的 TUIResourceTexture_CommonModded 用法](https://steamcommunity.com/sharedfiles/filedetails/comments/2548816166?l=polish)；[CSDN 红龙修改手册](https://blog.csdn.net/fengmao31/article/details/109278075)（别改 TextureMotherCountryForInterface）；[jb51 红龙单位国籍修改](https://www.jb51.net/gonglue/159036.html)（2014 的 TUIResourceTexture 行例）。
- web_search（2026-12-21）：`"TUIResourceTexture"`、`"UsefulnessMask" Wargame Red Dragon`、`"AsynchronousTextureSourceCarac"`、`"TextureSourceCaracChooser"`、`"TUIResourceTexture_InGame"` 等——没有 WGRD 字段级权威资料；只有同引擎后续作品模板用法及一个数据探索 notebook 出现 TextureSourceCaracChooser 字样。

> 备注：完整机器可读档案（18 条 pitfalls、22 条 evidence、26 条 sources、12 条 tests、10 条 open_questions）在 `data/modules/deep/TUIResourceTexture.json`；本文与之一致。
