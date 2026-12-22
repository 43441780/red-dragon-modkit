# TDepictionMissileSelector · 外观导弹选择器

> **深度档案（DEEP_PLAN §2）** · 2026-12-21 · 作者 `deep-missileselector` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 取值 / 引用 / 共享）· 引擎阈值语义见 §11
>
> 机器可读版：[TDepictionMissileSelector.json](../../../data/modules/deep/TDepictionMissileSelector.json)
> 数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量重算）+ `data/reports/schema_reference.json` + `%TEMP%` 统计脚本。本轮未启动游戏；11 条实验全部 `not_run`（§10）。
> Timeline：tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375`

## 0. 一句话

**`TDepictionTemplate.Selector` 的五类选择器之一：只有 5 个声明字段、55 个实例**。它没有 `Key`、没有 `Choices`、没有 `SelectorId`：两个 Float32 上限（`HighLimit`、`HighLimitFar`）、一个物理状态名字符串（`PhysicalProperty`）和两个 TRAN 引用（`Camera`、`CameraMoverManagerModernWarfare`）。

- **54 个导弹 selector**：`PhysicalProperty = tourelle{W}_missile_{M}`、`HighLimit=20000`、`HighLimitFar=60000`，被 **1,824 个**逐枚弹体 `TDepictionTemplate` 引用；这些模板各由 1 个 `TMissileCarriageSubDepictionMissileInfo.Depiction` 指向，`(W,M)` 与 `PhysicalProperty` 1824/1824 精确对应。
- **1 个起落架 selector #100743**：`PhysicalProperty=InShowRoom`、`HighLimit=1000000`、`HighLimitFar=1000001`，被 **279 个**固定翼起落架模板引用（`TSubDepiction.IdName='Landing Gear'`）。
- **55/55 被引用、0 未用**；全部引用只来自 `TDepictionTemplate.Selector`（2,103 条）；**本类没有任何 ObjectReference 出边**。
- 引用它的 2,103 个模板**全部**是 2 个属性（`DepictionAlternatives` + `Selector`），两档 **`[high, none]`**；`none` 全是共享 `TDepictionDescriptor #100742`，`high` 是 2,103 个互异 descriptor。
- **T-34 #19914 无本类链**（主模板 #53658 用 `TWreckageAndLodSelector #58999`，且没有 MissileCarriage）。用 A-10A #20557 / AH-64 #20315 / Kub #18634 / HAWK #19465。

## 1. 在对象图里的位置

```text
TUniteAuSolDescriptor Unit_A10_Thunderbolt_II #20557
  Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #32299
    .Depiction → TTimelyReceiverFactoryCarrier #45196
      .DepictionTemplate → TDepictionTemplate #56838
        ├ .SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator #77138
        │   .Missiles[0] → TMissileCarriageSubDepictionMissileInfo #91307 { WeaponIndex=2, MissileIndex=1 }
        │     .Depiction → TDepictionTemplate #100744
        │       ├ .DepictionAlternatives[0] → TDepictionDescriptor (SelectorId="high")
        │       │     → MeshDescriptor → GameData:/Assets/3D/Units/Ammo/Missiles/AGM_65_Maverick.Ase2NdfBin
        │       ├ .DepictionAlternatives[1] → TDepictionDescriptor #100742 (SelectorId="none"，全库共享)
        │       └ .Selector → TDepictionMissileSelector #105065
        │             HighLimit = 20000.0
        │             HighLimitFar = 60000.0
        │             PhysicalProperty = "tourelle2_missile_1"
        │             Camera = TRAN[3] DefaultWorld
        │             CameraMoverManagerModernWarfare = TRAN[93] CommonTexture_MotherCountryFlag_RFA
        └ .SubDepictions[0] → TSubDepiction #77137 { IdName="Landing Gear" }
            .Depiction → TDepictionTemplate #91306
              ├ .DepictionAlternatives → high (#100741 → A10_Thunderbolt_II_train) / none (#100742)
              └ .Selector → TDepictionMissileSelector #100743
                    HighLimit = 1000000.0 ; HighLimitFar = 1000001.0 ; PhysicalProperty = "InShowRoom"
```

- 调用方向：`单位主模板 → generator → MissileInfo → 逐枚模板 → Selector`，或 `单位主模板 → SubDepiction → 起落架模板 → Selector`。
- **本类自己不再向下引用任何对象**（出边 0）；mesh 与 descriptor 在它的上游模板里。它不直连武器、炮塔、弹药或 `TMissileCarriageWeaponInfo`。
- 55 个对象 id 范围 **100743–108209**；`class_id=223`；`TAbstractDepictionSelector` 是 RTTI 里的父类名（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6167–6169）。

## 2. 声明属性（全部 5 个，55/55 全填）

| 属性（PROP id） | 类型 | 填充 /55 | 取值分布 | 含义 / 改法 |
|---|---|---:|---|---|
| **`HighLimit`** (1366) | Float32 | 55 | `20000.0`×54；`1000000.0`×1 (#100743) | 第一距离上限（「高限制」）。与 TWreckage/TLod 的 `HighMidLimit=20000` 同量级，**推断**为距离阈值；单位/比较对象/边界未实测。共享对象先 clone 再改（`#105065` 253 个模板、`#100743` 279 个）。 |
| **`HighLimitFar`** (1367) | Float32 | 55 | `60000.0`×54；`1000001.0`×1 (#100743) | 远限（「高限制远」）。55/55 严格 `> HighLimit`。可能是同一距离量的远端阈值，但只有 high/none 两档、没有 far 档，真实分工未知。与 HighLimit 成对改。 |
| **`PhysicalProperty`** (1368) | TableString | 55 | 55 个互异值：54 个 `tourelle{W}_missile_{M}` + `InShowRoom` | 物理状态名（不是对象引用）。全库 `tourelle*_missile_*` 只出现在本类；`InShowRoom` 另见 `TMouvementHandlerAirplaneDescriptor.LandingGearOutPhysicalPropertyName` 279/279。推断为显示闸门（rd_mod：InShowRoom=军械库显示、实战隐藏）。改 PP 要 clone selector 并确保模型有同名状态。 |
| **`Camera`** (1369) | TransTableReference | 55 | `TRAN[3] DefaultWorld`×55 | 相机引用（TRAN 索引，不是 NDF 对象引用）。四类带相机的 selector 全用同值，像默认配置。照抄。 |
| **`CameraMoverManagerModernWarfare`** (1370) | TransTableReference | 55 | `TRAN[93] CommonTexture_MotherCountryFlag_RFA`×55 | 镜头移动管理器引用（TRAN 索引）。名字像贴图但就是该 TRAN 项；所有 selector 族同值。照抄，不单独改。 |

- **属性顺序、类型 55/55 完全一致**：`HighLimit:Float32 → HighLimitFar:Float32 → PhysicalProperty:TableString → Camera:TRAN → CameraMover…:TRAN`。没有第 6 个属性，也没有 `DescriptorId` / `ClassNameForDebug` / `_ShortDatabaseName`。
- **⚠️ `Choices [high,none]` 不是本类字段**：全库 `properties` 里没有名为 `Choices` 的声明属性；本类也没有 `SelectorId`、`HighKey`/`NoneKey`。`[high, none]` 是**引用它的 `TDepictionTemplate.DepictionAlternatives`** 里两个 `TDepictionDescriptor.SelectorId`（2,103/2,103 都是这个顺序）。2,103 个模板的属性集合都恰好只有 `DepictionAlternatives` + `Selector`。
- `Camera` / `CameraMoverManagerModernWarfare` 的 TRAN 值：`TRAN[3]` 表字符串 `DefaultWorld`，`TRAN[93]` 为 `CommonTexture_MotherCountryFlag_RFA`。`TDepictionPylonSelector #102871`、`TWreckageAndLodSelector #58999`、`TLodSelector #94256` 也是同一对值（全族共 59 个 selector 对象）。

## 3. 55 个实例全量画像

### 3.1 两种取值配置

| 配置 | 对象数 | HighLimit | HighLimitFar | PhysicalProperty | Camera / CMMW | 上游 | 模板数 | 可达单位 |
|---|---:|---:|---:|---|---|---|---:|---:|
| 导弹逐枚 | 54 | 20000.0 | 60000.0 | `tourelle{W}_missile_{M}`（54 个不同值） | TRAN[3] / TRAN[93] | `TMissileCarriageSubDepictionMissileInfo.Depiction`（1824） | 1824 | 353 |
| 起落架 InShowRoom | 1 (#100743) | 1000000.0 | 1000001.0 | `InShowRoom` | TRAN[3] / TRAN[93] | `TSubDepiction.Depiction`（279） | 279 | 279 |

- 全库 55 个对象都只有上述 5 个属性且全部填写（`schema_reference.json` 的 used/total=55/55）。
- 导弹配置的 54 个 PP → 54 个 selector **双射**；`W` 只出现 1/2/3（`WeaponIndex` 对齐炮塔 `TagIndex` 的口径），`M` 最大 8/30/16。

### 3.2 54 个导弹 selector（按 W 分组；模板数 = MissileInfo 数）

**W1 — 8 个 selector / 198 个模板 / 219 个单位**（单位比模板多 21，见 HAWK）

| M | selector | PhysicalProperty | 模板=MissileInfo | 可达单位 |
|---:|---:|---|---:|---:|
| 1 | #102858 | `tourelle1_missile_1` | 49 | 56 |
| 2 | #102860 | `tourelle1_missile_2` | 49 | 56 |
| 3 | #102862 | `tourelle1_missile_3` | 40 | 47 |
| 4 | #103172 | `tourelle1_missile_4` | 24 | 24 |
| 5 | #103466 | `tourelle1_missile_5` | 11 | 11 |
| 6 | #103468 | `tourelle1_missile_6` | 11 | 11 |
| 7 | #105471 | `tourelle1_missile_7` | 7 | 7 |
| 8 | #105473 | `tourelle1_missile_8` | 7 | 7 |

**W2 — 30 个 selector / 1,002 个模板 / 1,002 个单位**

| M | selector | PhysicalProperty | 模板=MissileInfo | 可达单位 |
|---:|---:|---|---:|---:|
| 1 | #105065 | `tourelle2_missile_1` | 253 | 253 |
| 2 | #105067 | `tourelle2_missile_2` | 246 | 246 |
| 3 | #105069 | `tourelle2_missile_3` | 137 | 137 |
| 4 | #105071 | `tourelle2_missile_4` | 135 | 135 |
| 5 | #105073 | `tourelle2_missile_5` | 47 | 47 |
| 6 | #105075 | `tourelle2_missile_6` | 43 | 43 |
| 7 | #105077 | `tourelle2_missile_7` | 25 | 25 |
| 8 | #105079 | `tourelle2_missile_8` | 25 | 25 |
| 9 | #106300 | `tourelle2_missile_9` | 12 | 12 |
| 10 | #106302 | `tourelle2_missile_10` | 12 | 12 |
| 11 | #106304 | `tourelle2_missile_11` | 11 | 11 |
| 12 | #106306 | `tourelle2_missile_12` | 11 | 11 |
| 13 | #106308 | `tourelle2_missile_13` | 6 | 6 |
| 14 | #106310 | `tourelle2_missile_14` | 6 | 6 |
| 15 | #106312 | `tourelle2_missile_15` | 5 | 5 |
| 16 | #106314 | `tourelle2_missile_16` | 5 | 5 |
| 17 | #107249 | `tourelle2_missile_17` | 2 | 2 |
| 18 | #107251 | `tourelle2_missile_18` | 2 | 2 |
| 19 | #107253 | `tourelle2_missile_19` | 2 | 2 |
| 20 | #107255 | `tourelle2_missile_20` | 2 | 2 |
| 21 | #107257 | `tourelle2_missile_21` | 2 | 2 |
| 22 | #107259 | `tourelle2_missile_22` | 2 | 2 |
| 23 | #107261 | `tourelle2_missile_23` | 2 | 2 |
| 24 | #107263 | `tourelle2_missile_24` | 2 | 2 |
| 25 | #107265 | `tourelle2_missile_25` | 2 | 2 |
| 26 | #108201 | `tourelle2_missile_26` | 1 | 1 |
| 27 | #108203 | `tourelle2_missile_27` | 1 | 1 |
| 28 | #108205 | `tourelle2_missile_28` | 1 | 1 |
| 29 | #108207 | `tourelle2_missile_29` | 1 | 1 |
| 30 | #108209 | `tourelle2_missile_30` | 1 | 1 |

**W3 — 16 个 selector / 624 个模板 / 624 个单位**

| M | selector | PhysicalProperty | 模板=MissileInfo | 可达单位 |
|---:|---:|---|---:|---:|
| 1 | #103499 | `tourelle3_missile_1` | 195 | 195 |
| 2 | #103501 | `tourelle3_missile_2` | 193 | 193 |
| 3 | #103503 | `tourelle3_missile_3` | 96 | 96 |
| 4 | #103505 | `tourelle3_missile_4` | 94 | 94 |
| 5 | #106245 | `tourelle3_missile_5` | 13 | 13 |
| 6 | #106247 | `tourelle3_missile_6` | 13 | 13 |
| 7 | #106249 | `tourelle3_missile_7` | 6 | 6 |
| 8 | #106251 | `tourelle3_missile_8` | 6 | 6 |
| 9 | #106275 | `tourelle3_missile_9` | 1 | 1 |
| 10 | #106277 | `tourelle3_missile_10` | 1 | 1 |
| 11 | #106279 | `tourelle3_missile_11` | 1 | 1 |
| 12 | #106281 | `tourelle3_missile_12` | 1 | 1 |
| 13 | #106283 | `tourelle3_missile_13` | 1 | 1 |
| 14 | #106285 | `tourelle3_missile_14` | 1 | 1 |
| 15 | #106287 | `tourelle3_missile_15` | 1 | 1 |
| 16 | #106289 | `tourelle3_missile_16` | 1 | 1 |

**合计**：54 个 selector、1,824 条模板引用/1,824 个 MissileInfo、346 个 generator、353 个不同单位。`1,824 = 198 + 1002 + 624`。

### 3.3 第 55 个：起落架 #100743

| selector | PhysicalProperty | HighLimit | HighLimitFar | 模板 | TSubDepiction | 可达单位 | TOPO |
|---:|---|---:|---:|---:|---:|---:|---|
| **#100743** | `InShowRoom` | 1000000.0 | 1000001.0 | **279** | 279 | 279（全为固定翼） | **True** |

- 每个模板各被 1 个 `TSubDepiction` 引用，`TSubDepiction.IdName='Landing Gear'`、**无 Anchor**（279/279）；`TDepictionTemplate.DepictionAlternatives` 都是 high(真实 mesh) / none(#100742)。
- 279 个起落架模板全部是独立模板；#100743 只是**共享的 selector 配置**。
- `TMouvementHandlerAirplaneDescriptor.LandingGearOutPhysicalPropertyName='InShowRoom'` 也是 279/279（单位集合与起落架子外观完全相等，见 [TSubDepiction.md](TSubDepiction.md) §4.5）。
- rd_mod 实践记录：起落架军械库显示、实战飞行隐藏，保留 `InShowRoom`（[AGENTS.md](../../../archive/research/rd_mod-src/AGENTS.md) L7、model.md L12、AWACS.md L39）。

### 3.4 使用数 / 共享

- **使用数 Top**：#100743 **279**、#105065 **253**、#105067 **246**、#103499 **195**、#103501 **193**、#105069 **137**、#105071 **135**、#103503 **96**、#103505 **94**、#102858 **49**、#102860 **49**、#105073 **47**、#105075 **43**、#102862 **40**、#105077/#105079 各 25…
- **使用频次直方图**（模板数→selector 个数，仅 54 个导弹）：`1→13、2→9、5→2、6→4、7→2、11→4、12→2、13→2、24→1、25→2、40→1、43→1、47→1、49→2、94→1、96→1、135→1、137→1、193→1、195→1、246→1、253→1`。
- **41/54 个导弹 selector 被 ≥2 个模板共用；13 个只被 1 个模板用**（W3 M9–16 共 8 个 + W2 M26–30 共 5 个）。#100743 被 279 个模板共用。54 个导弹 selector 按 (W,M) **全库共享**，不是每单位一份。
- 同一个 selector 也可能跨武器类型共享：`#102858/#102860/#102862` 同时给 Kub #18634（3 条 MissileInfo）和 8 家 HAWK（共享 generator #63625）。
- 可达单位口径：`单位.Modules["ApparenceModel"] → module.Depiction → carrier.DepictionTemplate → 主模板 → SubDepictionGenerators → generator → Missiles → MissileInfo → 模板 → Selector`（起落架走 `SubDepictions → TSubDepiction → 模板`）。**模板数 ≠ 单位数**：HAWK 8 家共享 generator #63625，使 `#102858/#102860/#102862` 的 49/49/40 个模板达到 **56/56/47** 个单位（各 +7）；W1 合计 198 模板/219 单位。54 个导弹 selector 并集 **353 单位 / 346 generator**；与 279 个起落架单位交集 255 → 全类并集 **377 单位**（导弹独有 98、起落架独有 24）。

### 3.5 TOPO

- 55 个里**仅 #100743 `top=True`**；**54 个导弹 selector 全部 top=False**。`TDepictionPylonSelector #102871` 也 top=True。
- J-20 / KJ2000 的 WSD 与数据同构：起落架 selector 写 `TDepictionMissileSelector toplevel`（J-20 L358），4 个导弹 selector 不写 `toplevel`（L690/L713/L736/L759）。TOPO 含义未验证，克隆时照抄原对象状态（§10 MS-T08）。

## 4. 引用关系（全库扫描，唯一来源）

| 方向 | 结果 |
|---|---|
| **入边（唯一）** | `TDepictionTemplate.Selector`：**2,103 条**，2,103 个不同模板，每个模板 1 次；55/55 个 selector 全部被引用，**0 未用**。全库没有第二类/字段指向本类。 |
| **入边的上游拆分** | 54 个导弹 selector ← 1,824 个模板（每个模板 ← 1 个 `TMissileCarriageSubDepictionMissileInfo.Depiction`，1,824 个不同 MissileInfo）；#100743 ← 279 个模板（每个 ← 1 个 `TSubDepiction.Depiction`，279 个 `IdName='Landing Gear'` 无 Anchor）；交集 0。 |
| **出边** | 0 条 ObjectReference。只有 2 个 Float32、1 个 TableString、2 个 TRAN 索引。 |
| **字符串可定位性** | 全库 `tourelle*_missile_*`（54 个不同值）只在 `TDepictionMissileSelector.PhysicalProperty` 出现；`InShowRoom` 只在 selector（1 次）与 `TMouvementHandlerAirplaneDescriptor.LandingGearOutPhysicalPropertyName`（279 次）出现。**没有同名 NDF 对象或属性表**。 |
| **模板契约（2,103 个）** | 全部只声明 `DepictionAlternatives` + `Selector`；alternatives 长度全 2、顺序全 `[high, none]`；`none` 全是共享 `TDepictionDescriptor #100742`（2,103 次）；`high` 是 2,103 个互异 `TDepictionDescriptor`。无 Actions / Operators / SubDepictions / 其它 Constants。 |
| **数据校验** | 1,824/1,824 个导弹模板的 selector.PhysicalProperty == `tourelle{WeaponIndex}_missile_{MissileIndex}`（读对应 MissileInfo）；279/279 起落架子外观 IdName='Landing Gear' 且无 Anchor。0 个模板同时接两类上游。 |

## 5. 典型样本（全值，本轮数据直读）

### 5.1 A-10A THUNDERBOLT II #20557（6 个导弹 selector + 起落架 #100743）

链：`#20557 → module #32299 → carrier #45196 → 主模板 #56838 → generator #77138`；主模板 `.SubDepictions[0]` = `#77137`（Landing Gear）。

| M | MissileInfo | 逐枚模板 | selector | PhysicalProperty | HighLimit / Far | 模板的 high → mesh FileName |
|---:|---:|---:|---:|---|---|---|
| 1 | #91307 | #100744 | **#105065** | `tourelle2_missile_1` | 20000 / 60000 | #106655 → AGM_65_Maverick |
| 2 | #91308 | #100745 | **#105067** | `tourelle2_missile_2` | 20000 / 60000 | #106656 → AGM_65_Maverick |
| 3 | #91309 | #100746 | **#105069** | `tourelle2_missile_3` | 20000 / 60000 | #106657 → AGM_65_Maverick |
| 4 | #91310 | #100747 | **#105071** | `tourelle2_missile_4` | 20000 / 60000 | #106658 → AGM_65_Maverick |
| 5 | #91311 | #100748 | **#105073** | `tourelle2_missile_5` | 20000 / 60000 | #106659 → AGM_65_Maverick |
| 6 | #91312 | #100749 | **#105075** | `tourelle2_missile_6` | 20000 / 60000 | #106660 → AGM_65_Maverick |

- 起落架：`TSubDepiction #77137 { IdName="Landing Gear" } → 模板 #91306 → Selector #100743 { InShowRoom; 1000000 / 1000001 }`；high #100741 → mesh #106654 → `.../US/Avions/A10_Thunderbolt_II/A10_Thunderbolt_II_train.Ase2NdfBin`。
- 6 个 selector 两阈值/相机全同，只 PP 不同；6 个 PP 恰是 `tourelle2_missile_1..6`。

### 5.2 AH-64 Apache #20315（8 个导弹 selector，无起落架）

`#20315 → module #30953 → carrier #43852 → 主模板 #55739 → generator #74768`；MissileInfo `#89955–#89962`，模板 `#100232–#100239`；无 SubDepictions（0 个起落架 selector）。

| M | W | MissileInfo | 逐枚模板 | selector | PhysicalProperty |
|---:|---:|---:|---:|---:|---|
| 1 | 3 | #89955 | #100232 | #103499 | `tourelle3_missile_1` |
| 2 | 3 | #89956 | #100233 | #103501 | `tourelle3_missile_2` |
| 3 | 3 | #89957 | #100234 | #103503 | `tourelle3_missile_3` |
| 4 | 3 | #89958 | #100235 | #103505 | `tourelle3_missile_4` |
| 5 | 3 | #89959 | #100236 | #106245 | `tourelle3_missile_5` |
| 6 | 3 | #89960 | #100237 | #106247 | `tourelle3_missile_6` |
| 7 | 3 | #89961 | #100238 | #106249 | `tourelle3_missile_7` |
| 8 | 3 | #89962 | #100239 | #106251 | `tourelle3_missile_8` |

> AH-64 的 W2 `#74775` 是 Count=38 的 MountingType=1 火箭巢，不生成 MissileInfo，因此**没有** W2 selector 条目（0 个）。

### 5.3 共享样本：2K12 Kub #18634 与 M727 I-Hawk #19465

| | Kub #18634 | HAWK #19465（8 家共用） |
|---|---|---|
| module / carrier / 主模板 | #20890 / #34439 / #47363 | #25966 / #39184 / #51434 |
| generator | #59044 | **#63625**（8 家共享） |
| MissileInfo | #81216–#81218 | #84004–#84006 |
| 逐枚模板 | #94143–#94145 | #96554–#96556 |
| selector（M1/M2/M3） | **#102858 / #102860 / #102862** | **#102858 / #102860 / #102862**（同一批对象） |
| PP | `tourelle1_missile_1..3` | 同左 |

> HAWK 8 家共享 generator → 3 条 MissileInfo → 3 张模板 → 3 个 selector。要只改自己一家，必须 clone generator + MissileInfo + 模板（及 selector，如果要改阈值/PP）。

### 5.4 J-20 / KJ2000 WSD 的写法

`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd`：

- L358–364：`Selector : t09 = @object_57 TDepictionMissileSelector toplevel ( HighLimit 1000000.0 / HighLimitFar 1000001.0 / PhysicalProperty 'InShowRoom' / Camera $/M3D/Scene/CameraPrincipale / CameraMoverManagerModernWarfare $/Camera/CameraMoverManager )` — 起落架 selector 写了 `toplevel`（对象 #100743 也是全类唯一 top=True）。
- L690–696 / L713–719 / L736–742 / L759–765：4 个导弹 selector **均不写 toplevel**，值 `20000.0 / 60000.0 / tourelle{2,3}_missile_{1,2}`，**每个导弹槽单独克隆一个 selector**。
- 字段顺序/类型可照抄；这 4 个导弹 selector 的写法与数据一致。`XJU9_KJ2000_CHI.unit.wsd` 同构（L358 / L616 / L639 / L662 / L685）。

## 6. 与相邻类的关系（点名回答）

- **`TDepictionTemplate`**：唯一引用者（`Selector` 字段）；2,103 个模板。模板还有 `DepictionAlternatives[2]`、`Selector`；导弹/起落架模板均无 Actions/Operators/SubDepictions。选择器只负责「当前状态取哪档」，不能单独提供 mesh。见 [TDepictionTemplate.md](TDepictionTemplate.md) §2.2/§3.2。
- **`TDepictionDescriptor`**：`high` 档指向具体 mesh；`none` 档是全库共享 `#100742`（仅 `SelectorId="none"`，2,103 个模板共用）。改模型/共享见该深档；**不要编辑 #100742**。
- **`TMissileCarriageSubDepictionMissileInfo`**：1,824 条逐枚记录（`WeaponIndex`、`MissileIndex`、`Depiction`）；其 `Depiction` 指向的模板再引 54 个 selector。selector 本身没有 WeaponIndex/MissileIndex 字段；两者只是 PP 字符串对齐。见同名深档 §4.2。
- **`TSubDepiction`**：279 个 `IdName='Landing Gear'` 的 `Depiction` 指向 279 个模板 → `#100743`。`TSubDepiction` 自身没有 Selector 字段；`InShowRoom` 在目标模板的 selector 上。`TMouvementHandlerAirplaneDescriptor.LandingGearOutPhysicalPropertyName` 279/279 也是 `InShowRoom`。
- **`TDepictionPylonSelector #102871`**：唯一同族兄弟，只被 `TDepictionPylonSet.Pylons` 的 22 个挂架模板用。它只有 4 个字段（HighLimit 20000 / HighLimitFar 60000 / Camera / CameraMover，**没有 PhysicalProperty**），也 top=True。它是「挂架显隐」，不是逐枚弹。
- **`TWreckageAndLodSelector #58999` / `TLodSelector #94256`**：带 `*Key` 与多档阈值（1,832 / 828 个模板），不是本类；Camera 对同值。不要跨族换 Selector。
- **`TDepictionMissileSelector` vs `TDepictionPylonSelector` 的差异**：PP 的有无；同为 high/none 两档。可推断 PP 是本类专属的显示闸门，但未实测。

## 7. 共享 / 修改前必须克隆的清单

| 对象 / 数量 | 被引用 | 备注 |
|---|---:|---|
| **TDepictionMissileSelector #100743** | 279 模板 / 279 单位 | `InShowRoom` 起落架 selector；不要原地改 |
| **TDepictionMissileSelector #105065 / #105067** | 253 / 246 模板 | `tourelle2_missile_1/2`；全库共享 |
| **#103499 / #103501** | 195 / 193 | `tourelle3_missile_1/2` |
| **#105069 / #105071** | 137 / 135 | W2 M3/M4 |
| **#103503 / #103505 / #102858 / #102860** | 96 / 94 / 49 / 49 | #102858/#102860 还跨 Kub/HAWK |
| **#105073 / #105075 / #102862** | 47 / 43 / 40 | `#102862` 49 模板 / 47 单位（HAWK 只占部分） |
| 其余 41 个导弹 selector | 1–25 个模板 | 41/54 导弹 selector 共享 ≥2 模板；13 个只 1 模板。**查表后再决定是否克隆** |
| `TDepictionDescriptor #100742`（none） | 2,103 模板 | 与本类 2,103 个模板一一对应，全共享；永不原地改 |
| `TDepictionDescriptor` high / `TResourceMultiMaterialMesh` | 2,103 个各互异（high 侧） | 模板独享；但 mesh FileName 只有 86 种，改资源文件会波及多个对象 |
| `TMissileCarriageSubDepictionGenerator #63625` | 8 家 HAWK 共用 | 连 3 条 MissileInfo + 3 个模板 + 3 个 selector（102858/60/62） |
| 起落架模板 #91306 等 279 个 | 每个 1 个起落架 `TSubDepiction` | selector #100743 共享；模板本身独享 |

- 克隆范围：要改 selector 的任意字段，**至少 clone selector + 把目标 `TDepictionTemplate.Selector` 指过去**；如果目标模板还被多个单位共享（HAWK、起落架模板等），连模板也要 clone。如果改的是 PP 名字对应的模型状态，还要确认模型侧有该状态（同一批对象的骨架/physical property）。
- 仅换 mesh：不必动 selector；克隆 `TDepictionTemplate`（含 high descriptor + mesh）后改 `FileName`，保留 `Selector` 指针即可。
- 终止检查：全库 55 个对象 55/55 被引用；不要删除或把某个对象拿去当「未用垃圾」。

## 8. 怎么用 / 怎么改

1. **定位**：
   - 导弹：`单位 → Modules["ApparenceModel"] → TApparenceModelModuleDescriptor → Depiction → TTimelyReceiverFactoryCarrier → DepictionTemplate → SubDepictionGenerators[] → generator → Missiles[] → MissileInfo.Depiction → TDepictionTemplate → Selector`（A-10：`#20557 → #32299 → #45196 → #56838 → #77138 → #91307 → #100744 → #105065`）。
   - 起落架：同主模板 `SubDepictions[]` 中 `IdName="Landing Gear"` → `TSubDepiction.Depiction` → 模板 → `Selector #100743`（A-10：`#77137 → #91306 → #100743`）。
   - 不要从单位 `Modules` 直接找本类；不要在 T-34 上找（不存在）。
2. **只换模型**：不动 selector。克隆 `TDepictionTemplate` + high `TDepictionDescriptor` + `TResourceMultiMaterialMesh`，把 `MeshDescriptor.FileName` 改成目标 `.Ase2NdfBin`；把 MissileInfo.Depiction 指向新模板。保留 selector 指针、`none=#100742`、两档 `[high,none]`。
3. **改阈值/行为**：按 §3.2/§3.3 找到 selector → clone → 改 `HighLimit` / `HighLimitFar` → 把目标模板 `Selector` 指到 clone。不要原地改（54 个共享对象、#100743 279 个模板）。
4. **改 PP / 自定义骨骼**：clone selector → 把 `PhysicalProperty` 改成模型实际存在的物理状态名 → 重接模板；确认模型有同名状态。`tourelle{W}_missile_{M}` 的 W 对齐 MissileInfo.WeaponIndex（=炮塔 TagIndex），M 对齐 MissileIndex（1 基）；改 MissileInfo.(W,M) 必须同改 PP。
5. **新加一枚/一组可见弹**：克隆一个同 W 的 selector（或新 PP 的 clone），PP 写 `tourelle{W}_missile_{M}`，HighLimit=20000、HighLimitFar=60000，Camera/CMMW 照抄；新建逐枚模板（`DepictionAlternatives` 为 high+none，Selector 指新 selector），按 MissileInfo.(W,M) 规则正确对齐；同步 `TMissileCarriageWeaponInfo.Count` 与 generator 列表。**W4+ 无样本**，先做实验。
6. **起落架**：照抄 `#77137 → #91306 → #100743`；`TSubDepiction.IdName='Landing Gear'`、不写 Anchor；保留 `InShowRoom / 1000000 / 1000001`。只改一架飞机时 clone `#100743` 并把该机模板的 Selector 指到 clone（不用改其他 278 架）；同时注意 `TMouvementHandlerAirplaneDescriptor.LandingGearOutPhysicalPropertyName` / `LandingGearSubDepictionName` 的配套。
7. **验证清单**：5/5 字段；PP 与 (W,M) 对应；目标模板恰有 2 档 high/none；`none` 仍指 #100742；没改共享对象；入边计数重启后复核（55/55 被引用；#100743 279；#105065 253）；TOPO 状态照抄原对象。

## 9. 坑（按踩中概率）

1. **`Choices` 不是本类字段**：全库 0 个名为 `Choices` 的声明属性；本类没有 `SelectorId`/`HighKey`/`NoneKey`。`[high,none]` 在引用它的模板 `DepictionAlternatives` 上。不要往 selector 上硬加字段。
2. **把 03-visual 的 `2,103` 当对象数**：那是引用数（2,103 个模板 × Selector），实际仅 **55 个对象**。
3. **误信旧说法「#100743 未用」**：它在用且是使用最多的一个——279 个起落架模板 / 279 个固定翼单位。55/55 全部被引用；旧 `TMissileCarriageModuleDescriptor` 的这句话已过时。
4. **原地改共享 selector**：同一 (W,M) 全库共享一个对象（`#105065` 253 模板、`#100743` 279、`#105067` 246、`#103499` 195…）。只有 13 个导弹 selector 恰被 1 个模板用；不要默认「肯定没人用」。
5. **PP 不是对象引用 / 不查模型**：`tourelle{W}_missile_{M}` 只在 selector 字符串里出现（全库仅此 54 个值），没有同名 NDF 对象或属性表；`InShowRoom` 另见 handler。改 PP 前要确认模型实际存在该物理状态（J-20 的 `AA_1_*` 如何对应未解）。
6. **改 MissileInfo 的 (W,M) 而不同步 PP**：原版 1824/1824 精确对齐 `tourelle{WeaponIndex}_missile_{MissileIndex}`；不同步会挂错/不显示。W 来自炮塔 TagIndex，不是 0 基列表下标。
7. **把 HighLimit/Far 当已验证的米或确信算法**：只有数值/命名旁证。55/55 都是 `HighLimitFar > HighLimit`；#100743 的 `1000000 / 1000001`（只差 1）很可能是「几乎无限」哨兵，不能按 74.2857 之类换算单位（那是武器射程，不是本字段的已证换算）。
8. **只改一个阈值**：语义未知，单改可能无效/异常；用 MS-T02 做对照，先 clone。
9. **把 Camera/CMMW 当对象引用**：它们是 TRAN 索引（`TRAN[3]` / `TRAN[93]`），55/55 相同且四类带相机 selector 全同值；不要填对象 id，也不要以为改它就能换相机。
10. **以为本类只用于导弹**：279 个起落架模板用 `#100743`。反过来，不要因为起落架可用就随便给别的部件套 `InShowRoom`（机理未验证）。
11. **换了 selector 却没检查模板**：2,103 个模板全部只含 `DepictionAlternatives` + `Selector`；alternatives 必须保留 `high`/`none` 两个 SelectorId（none 为空描述符）。换档/缺档行为未知（MS-T10）。
12. **单位数 ≠ 模板数**：HAWK 8 家共享 generator #63625 → `#102858/#102860/#102862` 49/49/40 个模板达到 56/56/47 个单位；W1 合计 198 模板 / 219 单位。改 HAWK 要连 generator + MissileInfo + 模板 + selector 一起 clone。
13. **W4–7 无原版样本**：PP 只覆盖 W1 M1–8、W2 M1–30、W3 M1–16；W4–7 的 19 条 WeaponInfo 全在无 generator 宿主。`tourelle4_missile_1` 是否有效未验证。
14. **TOPO**：仅 #100743 top=True（pylon #102871 也 top）；54 个导弹 selector 全 top=False；J-20/KJ2000 WSD 同构。不要批量补 TOPO；克隆时照抄原对象状态。
15. **把 schema_reference 的 TableString samples 当真实值**：`PhysicalProperty.samples` 里的 14928/27848/27849 是字符串表索引；真实值是 `tourelle...` / `InShowRoom`。
16. **去 T-34 找本类**：T-34 #19914 没有 MissileCarriage，主模板 #53658 用 `TWreckageAndLodSelector #58999`。用 A-10 / AH-64 / Kub / HAWK。
17. **把 `TDepictionPylonSelector #102871` 当逐枚导弹 selector**：它没有 `PhysicalProperty`，用于 22 个挂架模板；虽然阈值/相机同值，别混。
18. **以为 WRG-Patcher RenderRules 覆盖本类**：它只把 `TDepictionTemplate.Selector` 的路由目标写成 `TDepictionPylonSelector`，只校验 4 字段的 Pylon selector（`RenderRules.h` L226、L367–382、L406）；grep 全仓库无 `TDepictionMissileSelector` 规则。
19. **在 TDepictionTemplate 上换族**：本类两档 high/none、无 Key；换 TWreckage/TLod 要同时改 alternatives 的 SelectorId 集合（6/4 档），不能只换 Selector 指针。

## 10. 实验规格（全部 `not_run`；由 lead 统一通道执行，本轮不启动游戏）

| id | 变量 / 做法 | 预期 / 判读 |
|---|---|---|
| **MS-T01** | A-10 M1 模板 #100744 + selector #105065 克隆；克隆 selector 的 PP 改 `NoSuchPhysicalProperty_MS`（A）/ 改 `InShowRoom`（B），接回 A-10 M1。 | A 第 1 枚不显示 → PP 必须是可解析的状态名；B 变化 → PP 可替换。 |
| **MS-T02** | 克隆 #105065：A 组 HighLimit 20000→5000 且 HighLimitFar 60000→10000；B 组只改 HighLimit；接 A-10 M1 #100744，不同镜头距离看第 1 枚何时消失。 | 可见距离随阈值变且 B 不同 → 两字段是距离阈值；否则另义。 |
| **MS-T03** | 克隆 #105065：A 交换 High=60000/Far=20000；B 两者=20000；C 两者=0；接 A-10 M1。 | 判 Far 是否必须 > High、边界含等号与 0 行为（异常/回退/报错）。 |
| **MS-T04** | 克隆 #105065，PP 改 `tourelle2_missile_6` 接到 M1 模板 #100744（M6 的 #105075 不动）；另一组 PP 改 `tourelle2_missile_2`。A-10 六枚都在。 | M1 与 M6 同显同隐 → PP 决定槽位身份；独立 → 还看 MissileIndex/模板身份。 |
| **MS-T05** | 克隆 A-10 M1 selector/模板，PP 改 `tourelle2_missile_7`（A-10 只有 6 枚）或 `tourelle4_missile_1`（W4 无原版样本）；阈值 20000/60000。 | 第 1 枚永不出现/报错 → 需要真实存在的状态；正常显示 → PP 更接近标签。 |
| **MS-T06** | 克隆起落架模板 #91306 + selector #100743：A PP `InShowRoom`→`InFlightTest`（阈值不变）；B PP→`tourelle1_missile_1`；C 只把 High/Far 改 20000/60000（PP 不变）。军械库 + 实战各看。 | A 起落架消失/常显 → InShowRoom 是闸门；B 随导弹状态 → PP 泛用；C 说明大阈值的作用。 |
| **MS-T07** | #100743 克隆：A High=0/Far=0；B High=1000000/Far=0；PP=InShowRoom；接 #91306。 | A 全不显示、B 仍显示 → HighLimit 硬上限且 Far 独立；都照常 → 该路径不看距离。 |
| **MS-T08** | 克隆 #100743 不加入 TOPO（A）/ 按原样加入 TOPO（B）；克隆 #105065 后加入 TOPO（C）；分别接回 A-10 模板。 | A 失效 B 正常 → 起落架 selector 的 toplevel 有意义；C 异常 → 导弹 selector 不应进 TOPO；无差异 → TOPO 只是导出登记。 |
| **MS-T09** | Kub #18634 的 M1 模板 #94143 克隆 + 克隆 selector 接回；另一组原地改 #102858.HighLimit→1 不克隆；看 Kub/HAWK。 | 克隆组只影响 Kub；原地改组波及 49 模板/56 单位（含 HAWK）→ 证明必须先 clone。 |
| **MS-T10** | 克隆 #105065 的模板 #100744：A 删 none(#100742)；B 把 none.SelectorId 改 `nope`；C 删 high；PP 不变。 | 测缺档回退/报错/残影；同时确认引擎对 SelectorId 的匹配行为。 |
| **MS-T11** | 克隆 #105065：A Camera 换另一个 TRAN 相机；B CameraMoverManagerModernWarfare 换另一个 TRAN；接 A-10 M1。 | 渲染/距离变 → 相机字段有用；不变 → 样板默认值。 |

## 11. 未决问题（open_questions，见 JSON 全 14 条）

1. **PP + 两阈值 → high/none 的精确算法**：PP 为假是否一定 none？HighLimit/HighLimitFar 比较相机距离还是别的量？单位、边界含等号、两阈值如何分工（没有 far 档）？未反汇编、未实测。
2. **物理状态的写入者/时机**：`tourelle{W}_missile_{M}` 与 `InShowRoom` 由谁置位/清除（骨架、WeaponManager/Salves、脚本、渲染）？发射后何时消失（单发/齐射/部分挂载）？
3. **#100743 的 1000000 / 1000001 何意**：近无限哨兵压掉距离判断？为何差 1 而不是相同？未测。
4. **TOPO 含义**：仅 #100743 top=True（pylon 也 top），54 个导弹 selector 与 J-20 WSD 的导弹 selector 都不 top。是导出/序列化登记还是渲染必需？克隆 #100743 不进 TOPO 会失效吗？
5. **PP 如何与模型绑定**：NDF 只有字符串；模型如何声明同名物理状态？J-20 的 `AA_1_*` 是改 PP 还是改模型节点？名字不存在时是永不显示/常显/报错/回退 high？
6. **high/none 是否硬编码**：本类没有 HighKey/NoneKey；若模板用别的 SelectorId、缺 high/none，结果如何？
7. **为何起落架使用 TDepictionMissileSelector**：它是通用的「物理状态 + 距离 → high/none」选择器，还是引擎特判 InShowRoom？能控制其它部件吗？
8. **阈值边界**：是否有引擎上下限、是否必须 Far>High、是否必须正数；1000000 是否触顶；交换/相等/归零的后果。
9. **扩展性**：W1–3 之外（W4–7、M>30）的 PP 名字是否被接受？为什么 W4–7 的 19 条 WeaponInfo 全在无 generator 宿主？
10. **共享 selector 的运行期安全性**：按 (W,M) 跨 49–253 模板、跨 Kub/HAWK 共享；selector 是否保存逐实例状态（发射计数）？若是，共享为什么不出错？
11. **Camera/CMMW 语义**：全族同值，且 `TRAN[93]` 名为 `CommonTexture_MotherCountryFlag_RFA`（像贴图）；是基类默认/占位，还是实际参与距离计算？
12. **旧归档 units_using=400**（本轮并集 377）从何而来？口径未追。
13. **同 PP 多 selector 的解析**：原版 55 个 PP 互异、1:1；若克隆出重复 PP 挂到不同模板，是都生效还是后加载覆盖？
14. **改 selector 是否影响玩法**：静态看它纯外观（无 gameplay 引用）；若 PP 由 WeaponManager 写、selector 只读，则不应影响伤害/发射，但未实测。

## 12. 证据与来源

**本轮只读重算**（`data/ndf/everything.ndfbin`，126,019 对象 / 375 类；`core/ndf_explore.Model`；`%TEMP%` 脚本 `ms_table.json` / `ms_units.json` / `ms_inbound.json`）：

- 55 实例、class 223、5 个声明属性（1366–1370）55/55 填写、属性顺序/类型 55/55 一致；id 100743–108209。
- 取值：HighLimit 20000×54 / 1000000×1；HighLimitFar 60000×54 / 1000001×1；PP 55 互异（54 `tourelle` + InShowRoom）；Camera 55×TRAN[3] DefaultWorld；CMMW 55×TRAN[93] CommonTexture_MotherCountryFlag_RFA。
- 入边 2,103 条全来自 `TDepictionTemplate.Selector`，2,103 个模板、55/55 被引用；分成 1,824 个 TMissileCarriageSubDepictionMissileInfo 模板（54 selector）与 279 个 TSubDepiction 模板（#100743），交集 0；出边 0。
- 1,824/1,824 PP 与 MissileInfo (W,M) 对齐；W1 8 / W2 30 / W3 16 个 selector，模板 198/1002/624；M 最大 8/30/16；54 PP↔selector 双射。
- 可达单位：54 组 353 单位 / 346 generator；#100743 279；并集 377（交集 255）；HAWK 共享使 W1 M1–3 各 +7 单位。
- 2,103 个模板全部只含 `DepictionAlternatives`+`Selector`；alternatives 长度 2、顺序 [high,none]；none 全 #100742；high 2,103 个互异。
- TOPO：仅 #100743 true（54 导弹 false）；pylon #102871 true。
- 字符串扫描：`tourelle*_missile_*` 54 值只在 selector.PP；`InShowRoom` 只在 selector.PP（1）与 MouvementHandler（279）。
- 旧 03-visual 的 2,103 是引用数；旧 TMissileCarriageModuleDescriptor 的「#100743 未用」错误；schema_reference 的 PP samples 是字符串表索引。

**社区 / 仓库**：

- 深档：[TDepictionTemplate.md](TDepictionTemplate.md)（§2.2 Selector 族、§3.2、§9）、[TMissileCarriageSubDepictionMissileInfo.md](TMissileCarriageSubDepictionMissileInfo.md)（§0、§3、§4.2、§6.2）、[TSubDepiction.md](TSubDepiction.md)（§2.1、§4.2、§7）、[TDepictionDescriptor.md](TDepictionDescriptor.md)、[TMissileCarriageModuleDescriptor.md](TMissileCarriageModuleDescriptor.md)、[TMissileCarriageSubDepictionGenerator.md](TMissileCarriageSubDepictionGenerator.md)。
- 文档：`docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` TDepictionMissileSelector；`docs/modules/03-visual.md` L100（2,103 是引用数）；`docs/modules/01-weapons.md` L212；`docs/UNIT_SCHEMA.md` L342/L548；`docs/NDF_DATA_GRAMMAR.md` §5.1；`docs/UNIT_AUTHORING_GUIDE.md`。
- rd_mod：`archive/research/rd_mod-src/AGENTS.md` L7、`model.md` L12、`development/docs/AWACS.md` L39、`AIRBORNE_EW.md` L21、`FIREFIGHTER.md` L6（InShowRoom 起落架军械库显示/实战隐藏）；`development/logs/2026-12-08-model-refinement.md` L31/L65/L106（逐枚链、tourelleN_missile_M）；J-20 WSD L343–367 与 L675–768；KJ2000 WSD 同构。
- WRG-Patcher：`archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h` L226、L367–382、L406（只覆盖 Pylon selector，未覆盖本类）。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L6167–6169（`TAbstractDepictionSelector@Eugen` / `TDepictionMissileSelector@Eugen` / `TDepictionPylonSelector@Eugen`）。
- 旧 schema：`archive/shelved/bigmek_data/schema/class_schema_all.json`（55 objects / 5 props）、`property_classification.json`（units_using=400 旧值）、`archive/shelved/projects/editor/zh_labels.json`（中文名「外观导弹选择器」）。
- 社区：Steam『help for modding』讨论 <https://steamcommunity.com/app/251060/discussions/0/558752450924292432/> — 逐枚 Missile 对象引用决定飞机上显示哪些弹体模型、MissileIndex 对应发射顺序、重复引用可能发射后模型不消失（本轮 web_search 摘要；direct fetch 超时）。
- Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`、`missiles.md` 已 grep/读：**没有** `TDepictionMissileSelector` / `HighLimitFar` / `tourelle...missile` 字段级内容（只覆盖一般模型/导弹飞行，不覆盖本层）。web_search 关键词 TDepictionMissileSelector / DepictionMissileSelector / HighLimitFar / tourelle2_missile_1 / InShowRoom 未找到其它字段级资料；grep.app 429。

> **完整数字与 55 行 selector_table、样本链、11 条 tests、14 条 open_questions 见 [JSON](../../../data/modules/deep/TDepictionMissileSelector.json)。**
