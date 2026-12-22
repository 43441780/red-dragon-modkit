# TStrategicMapEventPopupDescriptor · 战略地图事件弹窗描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-eventpopup` · 状态 **needs_test** · 置信度 **确定**（365 条计数、类型、填充、引用、字典覆盖均为只读重算；**触发机制、按钮 hint 是否在 UI 显示、GUID 键如何绑定只有 RTTI/EXE 字符串与命名推断，未实测**）
>
> 机器可读版：[`data/modules/deep/TStrategicMapEventPopupDescriptor.json`](../../../data/modules/deep/TStrategicMapEventPopupDescriptor.json)
>
> 数据源：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象，只读解析）；`data/reports/schema_reference.json`；只读 `core/game_data.py` 读 `event_popup.dic` 与 542 个战役 `ndfscripting*.ndfbin`；`data/orig/WarGame3.exe.orig` 字符串与 `archive/shelved/reverse_engineering/re_rtti.txt`。**本次未启动游戏、未改 NDF、未改游戏文件。**

## 0. 一句话

**战略地图事件弹窗的“显示模板”**：每条只有 4 样东西——标题 hash、正文 hash、1–2 个按钮的「文案 → 提示」hash、一张配图。365 条全在顶层、**没有任何 ObjectReference 指向它**；996 个文本 token 全在独立的 `event_popup.dic`，配图 154 张 TUI（+2 个 TRAN、1 条无值）。**没有条件/触发/动作字段**——真正的触发与后果在别处（运行期 manager / 脚本，未坐实）。

## 1. 在对象图里的位置

```text
（无入边：全库 0 个 ObjectReference 指向本类；365/365 是 TOPO 顶层对象）
TStrategicMapEventPopupDescriptor #122370 「General strikes in France」
 ├ TitleToken       → LocalisationHash 115260363791618 → event_popup.dic「General strikes in France」
 ├ DescriptionToken → LocalisationHash 115260363791619 →「Strikes and acts of sabotage … What stance should you take?」
 ├ ButtonListToken  → List[2]
 │                     Map{115260363790850 → 7376663282634932}「Send the Military Police」→「Moderate risks of civil unrest.」
 │                     Map{115260363790851 → 7376663282634996}「The appeasement card」→「Delay in deploying French combat groups.」
 └ Texture          → TUIResourceTexture #122371  …/UseStrategic/Events/PCF_2_Greve.PNG  (mask 67125248)

运行期线索（推测，不是 NDF 引用）：
  PostEventPopup_FromGDDescriptor / PostDialogPopup_FromGDDescriptor / PostEventPopup
        ▼
  TStrategicMapEventPopupManager (singleton) → TStrategicMapEventPopupDescriptorData
        └ TProperty<TGUID, TStrategicMapEventPopupDescriptor>   ← 以 GUID 为键的 TProperty 类型（RTTI）
```

- **它引用谁**：`LocalisationHash` → 独立 `event_popup.dic`（不是对象）；`TUIResourceTexture` 154 个（362 条 ObjectReference）；TRAN 名称 2 条；无其它出边。
- **谁引用它**：NDF 内 **0**（全库 126,019 个对象全扫）；542 个 `ndfscripting*.ndfbin` 场景 NDF 内 **0**；26 个 `.xyz` 不含 `Popup`。**365/365 顶层**。
- **不在 T-34 链里**：T-34_85M #19914 的 25 个模块 / 任意可达对象都不引用本类；`/unit` 看不到它，要走表编辑器。

### 1.1 三个容易混淆的相邻概念

| 名字 | 它是什么 | 与本类的关系 |
|---|---|---|
| `TDynamicCampaignEventDescriptor` | 同段 5 个对象 #122359–122363，`ClientType`=1..5：BattleGroupOrder / Capture Pawn / StrategicActionEvent / TacticalBattle / Postponed Card Action | **不是弹窗表**、不引用本类；只是名称/位置相邻 |
| `DynamicCampaignPostEventPopup_WithLocalizedContent` | `.xyz` 里 2 个实例的内联弹窗动作：Title / MainText / SecondaryText / Button1Text / Button1Hint / Button2Text / Button2Hint / Image / TypeModale / Allegiance / Action0 / Action1 | 另一条路；**不引用这 365 条**；它的 `Button1Hint` 命名有助于解释我们的第二 hash |
| `TStrategicMapEventPopupDescriptorData` / `...Manager` | 只在 EXE RTTI/字符串，不在 NDF 类表 | 运行期消费本类的线索（§2.8） |

## 2. 全库数据画像（只读重算）

### 2.1 声明属性（正好 4 个，无继承）

| # | 属性 | NDF 类型 | 填充 | 一句话 |
|---:|---|---|---:|---|
| 1 | `TitleToken` | LocalisationHash (0x1D) | 365/365 | 标题 |
| 2 | `DescriptionToken` | LocalisationHash (0x1D) | 365/365 | 正文 |
| 3 | `ButtonListToken` | List (0x11) of Map (0x22) | 365/365 | 按钮：文案 hash → 提示 hash |
| 4 | `Texture` | ObjectReference (0xBB…) / TransTableReference (0xAA…) 混合 | 362 TUI + 2 TRAN + 1 缺省（364/365） | 配图 |

- 属性声明 id 1982–1985（Title / Description / ButtonList / Texture），class index 364。
- 365 个对象：**364 个写满 4 属性；#122366 只有 3 个**（无 Texture）。没有第五属性，没有 `ClassNameForDebug`/`_ShortDatabaseName`/`GUID`。
- `data/reports/schema_reference.json` L29734–29796 与旧浅层 `class_schema_all.json` L11308–11337、`component_audit.json` L54815–54913 均独立给出 365/4；schema_reference 的 `unknown_tokens` 全空。旧译名“映射事件描述符”是机器翻译，建议叫“战略地图事件弹窗描述符”。

### 2.2 ID 段与类型分布

- 实例 id **122364–122882**；这一段 519 个 id 恰是 **365 个本类 + 154 个 TUIResourceTexture**，无第三类：`365 + 154 = 519 = 122882 − 122364 + 1`。
- 154 个 TUI 正是 362 条 ObjectReference 的**全部不同目标**（两集合完全相等）；本段之外没有本类，也没有指向段外 TUI 的引用。说明这批事件图为弹窗而建，且“弹窗 + 图”就地交错。
- 各属性值类型计数：

| 字段 | 值类型 | 次数 |
|---|---|---:|
| TitleToken / DescriptionToken | LocalisationHash 0x1D | 各 365 |
| ButtonListToken | List 0x11 → 416 × Map 0x22 → 每 Map 2 × LocalisationHash | 365 / 416 / 832 |
| Texture | ObjectReference 0xBBBBBBBB | 362 |
| Texture | TransTableReference 0xAAAAAAAA | 2 |
| Texture | 缺省 | 1 |

### 2.3 文本与 `event_popup.dic`

| 量 | 值 |
|---|---:|
| 不同 TitleToken hash（365 次出现） | **360** |
| 不同 DescriptionToken hash | **365** |
| 不同按钮文案 hash（416 次） | **100** |
| 不同非零提示 hash（171 次） | **171**（全都不同） |
| 四者并集（用到的 token） | **996** |
| `event_popup.dic` 实际条目（us） | **1043**（header count=1044，含 1 条 sentinel） |
| 本表未用的条目 | **47**（"Draw"/"Defeat"/"Victory"/"Debriefing"、Aarhus/Oslo 长篇结局、"60 political points earned."、`Lorem ipsum…`、`Title`、法文 "Moscou refuse de négocier" 等） |
| 996 个 token 在该 dic 的可解率 | **996/996**；全库**其它类**使用这 996 个 hash 的次数 = **0** |

- 字典路径：`pc\localisation\<lang>\localisation\event_popup.dic`。`us/fr/ger/ita/jpn/kor/pol/ru/spa/tc/ukr` 11 个语言目录 + `dev` + `deprecated`，共 13 个文件（deprecated 只有 24 B / 1 条）。不是 `unites.dic`，也不是 `interface_*.dic`。
- **标题重复**只有两组：`277673241935930129`「BATTLEGROUP DESTROYED!」×3（#122364–122366），`1012500425964`「Général Luo Dixiang – 3ème Armée」×4（#122859/#122861/#122862/#122863）；其余 358 条各 1 次。365 条正文 hash **全不同**。
- **文本形态**：365 条正文中 229 条含换行（`\n`），12 条含 `#style…{…}`，3 条含 `%1`（#122364–366），1 条（#122365）含 `%2`。标题 0 条含 `%`。标题长度 2–282（均值 22.4）；正文 23–400（均值 156.5）；按钮文案 2–36；提示 16–201（均值 61.3）。
- **异常**：#122491 的 TitleToken 是 **282 字符整段文字**（"Ogarkov comes to power and has seized power in Moscow in yet unexplained circumstances.…"），疑似把正文误填进标题；UI 是否截断未知。
- **us 字典里的法文**：152/996 个已用 token 的 us 文本与 fr 完全相同（含 OK 等公共词）；69/365 条弹窗至少一个字段与 fr 同文（排除 OK/Cancel/yes/no 等）。例：按钮「Déployer」「Accepter」「Refuser」「Attendre & insister」、标题「Menace nucléaire」、整段法文正文、提示「Débloque deux unités nord coréenne…」。后期 HARPOON / Bear vs Dragon 尤多。**原版数据如此**，别当导入错误。

### 2.4 ButtonListToken 结构

- **类型**：`List<Map<LocalisationHash, LocalisationHash>>`。每个 Map 恰好 2 项：第 1 个 = 按钮文案 hash；第 2 个 = 提示/后果文本 hash，**0 = 无提示**。
- 数量：**314 条 1 按钮，51 条 2 按钮**；共 416 个 Map；0 按钮和 3+ 按钮都没有。
- 提示值：**245 个 0，171 个非 0**（非 0 文本 171 个全部互不相同）。
- 4 种签名：

| 按钮数 | 提示情况 | 弹窗数 | 例 |
|---:|---|---:|---|
| 1 | 无提示（0） | 243 | #122364 OK→0；#122489 |
| 1 | 带提示 | 71 | #122394 OK→"Deployment of 6th DBL is delayed until the 12th day." |
| 2 | 两个都带提示 | 50 | #122370、#122397、#122502 |
| 2 | 两个都无提示 | 1 | #122366 OK + Cancel |

- 文案复用：**OK `67791314114133` 310 次**；Next `2055923485363` 3；Déployer `1843372857299` 3；Accepter `241331834352670675` 2；Refuser `241331834352666200` 2；Attendre & insister `1843372852824` 2；Cancel `4338644103304515` 1；其余 93 个各 1 次。
- 解释依据：并行的 `.xyz` 动作 `DynamicCampaignPostEventPopup_WithLocalizedContent` 有 `Button1Text/Button1Hint/Button2Text/Button2Hint`（标题/正文/两按钮同样分“文字/提示”），且提示也是本地化 hash。NDF 里**没有 action/条件字段**，所以第二 hash 最可能是 **UI hint**（悬停/说明）而不是可执行动作——**未实测**。

### 2.5 Texture 与共享

| 项 | 统计 |
|---|---|
| ObjectReference → TUIResourceTexture | **362** 次 → **154** 个 distinct（全在 122364–122882；全 `UseStrategic/Events`；`UsefulnessMask` 全 = 67125248） |
| TransTableReference | **2**：#122364→TRAN **326** `ShowRoomTexture_IconRankVeteran`；#122365→TRAN **327** `ShowRoomTexture_IconRankVeteranTired` |
| 缺省 | **1**：#122366（OK+Cancel，无图） |
| TUI 引用次数直方图 | 1:35、2:80、3:23、4:12、5:2、20:2（35+160+69+48+10+40=362） |
| 最共享 | `ONU_USSR.PNG` 20、`ONU_OTAN.PNG` 20；`Onu_room.png` 5、`Crimee_Nuke.PNG` 5；4 次 12 张（`Baviere_2eCorpsFR.PNG`、`Meteo_Manche_004.PNG` …） |
| 全库事件图 | 381 张 `UseStrategic/Events` TUI 里 **154 用 / 227 未用**；154 个目标只被本类引用 |
| 单用 TUI | **35** 张（另有 2 个 TRAN 各单用） |

- 154 张事件图与 365 条弹窗**都在同一 id 段**交错排布（例：#122366 popup → #122367 popup → #122368 TUI → #122369 popup …），像是“按需随手新建图片”。
- 2 个 TRAN 是 ShowRoom 等级图标名而不是事件图路径；**不能把 Texture 当纯 TUI 指针**。
- TUI 侧详细数字见 [`TUIResourceTexture.md`](TUIResourceTexture.md) §2.5 / §3（其入引用表：`TStrategicMapEventPopupDescriptor.Texture` 362 次 / 154 个目标）。

### 2.6 365 条的主题分段（人读近似，不是引擎字段）

按 id 连续段 + 标题主题归纳（段内所有 id 都属于本类，故计数相加 = 365）：

| id 段 | 条数 | 主题（标题关键词） |
|---|---:|---|
| 122364–122366 | 3 | 集团军全灭（BATTLEGROUP DESTROYED!；%1/%2、TRAN 图标、缺图） |
| 122367–122399 | 22 | 法国 / FCP 政治危机（反战游行、总罢工、KGB、政变、起义、"Furia francese"） |
| 122400–122422 | 12 | 英国 / IRA（The Troubles、Scotland Yard、U2、Contact、State of emergency） |
| 122423–122448 | 16 | UN / 瑞典（安理会、中国否决、Perez de Cuellar 宪章、Acheson Plan） |
| 122449–122466 | 12 | 宪章 77 / 捷克斯洛伐克 / 波兰（Charter 77、Prague uprising、Solidarnosc、Red Autumn） |
| 122467–122496 | 19 | 克里姆林继承（Romanov 之死、Ogarkov/Grishin/Gorbachev、政变） |
| 122497–122559 | 44 | 天气报告（Weather report；含风暴、事故、ENSO 等） |
| 122560–122724 | 107 | 欧洲大战场（瑞典动员、航母、挪威、汉堡、巴伐利亚、冰岛、海战…） |
| 122725–122756 | 22 | 朝鲜（38 线、首尔、釜山、核打击…） |
| 122757–122788 | 21 | 克里米亚 / 黑海（塞瓦斯托波尔、Operation Thanksgiving、Frunze） |
| 122789–122822 | 34 | 城市易手（Aarhus / Oslo / Copenhagen / Stockholm / Stavanger 的各归属版本） |
| 122823–122858 | 30 | HARPOON / 挪威（法文：ETA、HARPOON、化学武器、波兰增援…） |
| 122859–122882 | 23 | Bear vs Dragon 远东（法文：Général Luo、Vladivostok、日内瓦和谈、Minsk、朝鲜干预） |
| **合计** | **365** | |

### 2.7 引用 / 入边（静态为 0）

- **全库入边 = 0**：对 `data/ndf/everything.ndfbin` 的 126,019 个对象逐属性（递归 List / MapList / Map）找 ObjectReference 目标 id ∈ 365 集合 —— **0 条**。365/365 都在 `top_objects`（共 30,258）。
- **场景层 = 0**：用 `game_data` 逐文件内存解析 542 个 `ndfscripting*.ndfbin`（vfs 里名字含 ndfscripting 的 548 个文件 = 542 .ndfbin + 6 texturepack .ppk；`ndf.Ndf(data, path=...)`，不落盘）—— 无 `TStrategicMapEventPopupDescriptor` 类/字段名，无 ObjectReference 指向 122364–122882；另 raw 扫描 1,402 个 `.kdt` / `.scenario` 与 26 个 `.xyz` 原始字节，不含 `Popup`。
- **运行期**（RTTI/EXE，不是 NDF 引用）：见 §2.8。
- **同段邻类**：`TDynamicCampaignEventDescriptor` ×5（#122359–122363）不引用它。

### 2.8 运行期线索（EXE 字符串 + RTTI，推测）

| 证据 | 说明 |
|---|---|
| `TStrategicMapEventPopupDescriptorData`（re_rtti L9041） | 运行期“弹窗描述符数据”结构 |
| `TStrategicMapEventPopupManager` + `TSingleton<...>`（L9068–9069） | 单例 Manager，可能持有描述符表 |
| `TProperty<TGUID, TStrategicMapEventPopupDescriptor>`（L9070） | 以 **GUID** 为键（指向本类）的属性类型 —— NDF 对象没有 GUID 字段，触发键在别处生成 |
| `TStrategicEventPopupCallback`（L6410）；`TStrategicMapEventCallback` | 回调 |
| `TUIWargameStrategicEventPopup`、`TShowHideButton@StrategicEventPopup`（L13612–13613） | 弹窗 UI |
| EXE 导出字符串 `ExecuteEventPopupAction`（26812928）、`SetEventPopupCallback`（26814736）、`PostDialogPopup_FromGDDescriptor`（26814760）、**`PostEventPopup_FromGDDescriptor`**（26814796）、`PostEventPopup`（26814828） | `FromGDDescriptor` = 从 GameData 描述符发弹窗；脚本/引擎侧入口 |
| `StrategicEventPopUpModaleType`（22653392；RTTI L9017–9018） | 弹窗模式枚举（脚本动作 `TypeModale` 用它；本类无对应字段） |

> 这些只是名字：无法证明 365 条都由 `PostEventPopup_FromGDDescriptor` 触发，也无法证明参数是 GUID 还是 object id。见 §8。

## 3. 四个属性逐条

### 3.1 TitleToken（LocalisationHash，365/365）

- **含义**：弹窗标题的本地化 key。`LocalisationHash` 是 u64，不是对象 id。
- **典型值**：360 个不同；复用的 2 组见 §2.3。样本：「Anti-war demonstrations in Paris」(115260363529474)、「General strikes in France」(115260363791618)、「Weather report」(3229718209224844)、「Furia francese」(7376663273168130)、「Général Luo Dixiang – 3ème Armée」(1012500425964)。
- **怎么改**：改 hash 最快（本表用到的 token 全在 event_popup.dic）；可先用现有 360 个 key 做测试。新文案要新 hash + dic 条目。共享的两组别原地改。别假设短标题（#122491 是 282 字符）。也别把 `%` 占位符用在标题上（无先例）。

### 3.2 DescriptionToken（LocalisationHash，365/365）

- **含义**：正文 / 背景叙述。365 个 hash 全部唯一。
- **典型值**：23–400 字符；229 条含换行，12 条 `#style`，3 条 `%1`，1 条 `%2`。例：#122370 "Strikes and acts… What stance should you take?"；#122364 "%1 has been destroyed.\n"；#122365 "%1 has been destroyed.\n\nMORAL POINTS #styleGreen{+%2 PTS}"；#122366 "Battlegroup %1 has just met a tragic end."。
- **怎么改**：同样 LocalisationHash → event_popup.dic；保留 `%1`/`%2`/`#styleGreen{…}`/`\n`/NBSP，别用空格替换。换到别的已有 hash 时注意语义要与按钮上下文一致。

### 3.3 ButtonListToken（List<Map<Hash,Hash>>，365/365）

- **含义与结构**：见 §2.4。每个元素 `{"$map": [[{"$hash": label}, {"$hash": hint}]]}`（编辑器 JSON 形状）；hint 0 = 无提示。
- **典型值**：#122370 两条 —— `{115260363790850: 7376663282634932}`「Send the Military Police」→「Moderate risks of civil unrest.」；`{115260363790851: 7376663282634996}`「The appeasement card」→「Delay in deploying French combat groups.」。#122394 单按钮 OK→7376663416852661「Deployment of 6th DBL is delayed until the 12th day.」。#122366 `{OK:0},{Cancel:0}`。
- **怎么改**：保持 List<Map> 形状和每个 Map 两项；不要改成 `["OK","…"]` 或 List<hash>；无提示写 `hash:0`。保留按钮顺序（推断从左到右 = 列表顺序，未验）。要试提示语义见 TSME-T3。文案 hash 共享（OK ×310），别在 dic 里全局改。

### 3.4 Texture（ObjectReference / TransTableReference，364/365）

- **含义**：配图。TUI 时 → TUIResourceTexture 对象；TRAN 时 → 全局 TRAN 名称（一个下标，不是对象）；缺失时无图。
- **典型值**：362 TUI（154 distinct，35 单用）、2 TRAN（326/327）、1 缺省（#122366）。154 张 TUI 的 FileName 全在 `GameData:/Assets/2D/Interface/UseStrategic/Events/`、mask=67125248。最共享 ONU_USSR / ONU_OTAN 各 20。
- **怎么改**：克隆同目录 TUI 改 FileName（详见 TUIResourceTexture 档案 §3.1 与 §5），或引用已有 TUI。缺图 / TRAN 两种形态编辑器都要接受。不要只把 FileName 写成不存在的图；TUI 可被多处共享，改前 clone。

## 4. 样本全值

（8 条，含特例；→ 后为 us 字典解析文本。）

### 4.1 #122364 — 集团军全灭（TRAN 图）

- TitleToken `277673241935930129` → "BATTLEGROUP DESTROYED!"
- DescriptionToken `277673224756110097` → "%1 has been destroyed.\n"
- ButtonListToken → 1 个：`{67791314114133: 0}` = OK →（无提示）
- Texture → **TRAN 326** `ShowRoomTexture_IconRankVeteran`（不是 TUI）

### 4.2 #122365 — 集团军全灭（带道德分，TRAN 图）

- TitleToken `277673241935930129` → "BATTLEGROUP DESTROYED!"（与 #122364 共享）
- DescriptionToken `277673224756106001` → "%1 has been destroyed.\n\nMORAL POINTS #styleGreen{+%2 PTS}"
- ButtonListToken → `{67791314114133: 0}` OK→0
- Texture → **TRAN 327** `ShowRoomTexture_IconRankVeteranTired`

### 4.3 #122366 — 唯一 OK+Cancel、无图

- TitleToken `277673241935930129` → "BATTLEGROUP DESTROYED!"
- DescriptionToken `277673224756060945` → "Battlegroup %1 has just met a tragic end."
- ButtonListToken → `{67791314114133:0}` OK→0，`{4338644103304515:0}` Cancel→0
- Texture → **缺省**

### 4.4 #122370 — 双按钮带提示（法国总罢工）

- TitleToken `115260363791618` → "General strikes in France"
- DescriptionToken `115260363791619` → "Strikes and acts of sabotage by communist agents are hampering the deployment of the Rapid Action Force.\n\nWhat stance should you take?"
- ButtonListToken →
  - `115260363790850` → `7376663282634932` = "Send the Military Police" → "Moderate risks of civil unrest."
  - `115260363790851` → `7376663282634996` = "The appeasement card" → "Delay in deploying French combat groups."
- Texture → `#122371` TUIResourceTexture `…/UseStrategic/Events/PCF_2_Greve.PNG`

### 4.5 #122394 — 单按钮带提示

- TitleToken `115260365888770` → "Communist insurrection in France"
- DescriptionToken `115260365888771` → "The FCP is calling for an armed struggle in the country. The government and its allies are mobilizing troops from the European theater to deal with the situation"
- ButtonListToken → `{67791314114133: 7376663416852661}` = OK → "Deployment of 6th DBL is delayed until the 12th day."
- Texture → `#122395` `…/UseStrategic/Events/PCF_Insurrection.PNG`

### 4.6 #122524 — 天气：单按钮带提示

- TitleToken `3229718209225035` → "Weather report"
- DescriptionToken `3229717940789579` → "Incident in the English Channel.\n\nWe have lost a unit that went out despite the bad weather."
- ButtonListToken → `{67791314114133: 206701980911264075}` = OK → "Air raid, aerial cover or minelayer lost."
- Texture → `#122525` `…/UseStrategic/Events/Meteo_Accident3.PNG`

### 4.7 #122876 — 法文 [WIP] 双按钮（未英化 / 未完成）

- TitleToken `5455679394831682` → "Intervention nord-coréenne"
- DescriptionToken `5455679394831683` → "Pyong-Yang soutien notre combat légitime.\n\nNos alliés peuvent nous envoyez des troupes blindées et amphibies... ou plus discrètement des commandos qui vont immobiliser les renforts ennemis.\n\nFaites votre choix."
- ButtonListToken →
  - `5455679394830850` → `5455679394831170` = "Renforts d'infanterie" → "Débloque deux unités nord coréenne spécialisées dans la lutte antichar"
  - `5455679394830851` → `5455679394831171` = "Renforts de commandos [WIP]" → "[SANS EFFET\xa0: fonctionnalités pas encore opérationnelles]"
- Texture → `#122743` `…/UseStrategic/Events/Coree_Victoire.PNG`（**与编号更早的韩国事件共享**）

> 那条 [WIP] 提示明说“无效果：功能尚未实作”——说明本表的提示文本确实是给玩家看的“后果/待办”说明；也暗示存在未完成的弹窗数据。

### 4.8 #122491 — 异常长标题

- TitleToken `1809878506818` → 282 字符整段："Ogarkov comes to power and has seized power in Moscow in yet unexplained circumstances.\n\nHowever, the main issue lies elsewhere: we must expect an escalation of the Pact's operations; even the use of non-conventional weapons.\n\nFor our part, we must be prepared for that eventuality."
- DescriptionToken `1809878506819` → "Marshal Nikolai Ogarkov is the new powerhouse in the socialist camp.…"
- ButtonListToken → `{67791314114133: 115832224403637}` = OK → "1 mode nuclear strike and 2 more chemical weapons available, but 30 political points lost."
- Texture → `#122492` `…/Events/Kremlin_Faucon.PNG`

## 5. 怎么用 / 怎么改

### 5.1 在哪里编辑

本类是**顶层数据表**，不是单位模块：`/unit` 的模块表/面包屑不会出现它。走表编辑器 / 全表浏览按类（class index 364，365 条）或按 id 122364–122882 打开。当前 `/unit` + project 编辑器核心是单位模块；要让此表进 UI，需要表编辑器支持顶层类（本轮只分析，不改代码）。

### 5.2 编辑顺序（最小改动）

1. **先备份整个对象 / 用独立 mod 草稿**；不要直接改 `data/ndf/everything.ndfbin`。
2. **选模板**：通知（1 按钮）看 #122394 / #122524；二选一看 #122370 / #122397；二按钮无提示唯一 #122366；无图样本就是 #122366。
3. **克隆 descriptor**（或至少在草稿里保留原对象）。字段为共享 hash/共享 TUI 时，原地改会波及多条弹窗。
4. **文字**：把 `TitleToken`/`DescriptionToken` 改成**已有的** `event_popup.dic` hash，先做结构验证；要新文案时再新增字典条目（u64 hash + UTF-16LE 文本；注意 1043 条 + header sentinel）。
5. **按钮**：保持每个 Map `[文案hash, 提示hash]`；无提示写 `{"$hash": 0}`。要测提示作用见 TSME-T3，不要先改全局 OK。
6. **配图**：优先指到现有 `UseStrategic/Events` 的 TUIResourceTexture；要新图则 clone 一张同目录 TUI 再改 `FileName`（详见 TUIResourceTexture 档案 §3.1 / §5；TGV 须存在包里）。
7. **触发**：此对象里没有入口。要么找脚本侧 `PostEventPopup_FromGDDescriptor` / `PostEventPopup` 的调用约定，要么在现有可触发事件上做对照实验；**不要把本表的增删当作已生效**。

### 5.3 值与 JSON 形状（项目 unit_model 惯例）

| 字段 | 编辑器形状 |
|---|---|
| `TitleToken`（LocalisationHash） | `{"$hash": 115260363791618}`（CLI：`hash:115260363791618`） |
| `DescriptionToken` | `{"$hash": 115260363791619}` |
| `ButtonListToken`（List<Map>，2 按钮带提示） | `[{"$map": [[{"$hash": 115260363790850}, {"$hash": 7376663282634932}]]}, {"$map": [[{"$hash": 115260363790851}, {"$hash": 7376663282634996}]]}]` |
| `Texture` → TUIResourceTexture | `{"$ref": "tuiresourcetexture_122371"}`（若有该草稿 id） |
| `Texture` → TRAN | `{"$tran": "ShowRoomTexture_IconRankVeteran"}`（CLI：`tran:ShowRoomTexture_IconRankVeteran`） |
| `Texture` 缺省 | 删掉这个属性（#122366 的形态）；不要写 null |

注意：`{"$map": …}` 是项目 `core/unit_model.py`（L20、L211–217）对 NDF Map 的通用 JSON 形状；`List` 直接是 JSON 数组，**Map 元素要包一层 `{"$map": [[k, v]]}`**，别写成 `[[k, v]]`。

### 5.4 想把“文字”换掉的两种做法

- **只换引用（推荐，小步）**：把对象上的 token 换成另一条已有 hash。例如把 #122370 的 TitleToken 从 115260363791618 换成 7376663273168130（"Furia francese"），description 不动 → 看标题是否变（TSME-T2）。
- **改字典条目**：改 us `event_popup.dic` 里 key 的文本（不改 key）。全局影响：改 `67791314114133` 会同时改 310 个 OK 按钮（TSME-T5）。该 `.dic` 是 TRAD 格式（u64 hash, u32 offset, u32 length, UTF-16LE）；编辑器目前无写 `.dic` 的链路。

## 6. 坑（务必看）

1. **不要在 `/unit` 里找它** —— 入度 0、365/365 顶层；T-34 链没有本类。
2. **它没有条件 / 触发 / 动作字段** —— 只是显示模板。别把 ButtonListToken 第二项 hash 当可执行 action；触发/效果在别处。
3. **ButtonListToken 是 `List<Map<Hash,Hash>>`**（不是 List<Hash>/List<String>）；每个 Map 严格 2 项；无提示用 hash 0。JSON 要包 `{"$map":[[…]]}`。
4. **Texture 混合类型且可缺省**：362 TUI + 2 TRAN + 1 无值；强假设 TUI 会漏 #122364–366。TUI 目标是对象引用不是 FileName 字符串，TRAN 是下标。
5. **先克隆再改**：标题「BATTLEGROUP DESTROYED!」×3、「Général Luo…」×4；OK 按钮 ×310；154 张事件图里只有 35 张单用（其余 2–20 次），另有 2 个 TRAN。改共享对象/字典文本会波及多处。
6. **文字在独立 `event_popup.dic`**（不是 unites.dic / interface_*.dic）：996 个 token 全由它供，47 条未用。TRAD 头部 count=1044 含 1 条 sentinel，实际 1043 条；按 count 直接读会多出一条假 hash 9223372036854775808（本机复现）。
7. **us 字典不全是英文**：69/365 条弹窗至少一个字段与 fr 同文（不计 OK/Cancel 等）；152/996 个已用 token 的 us 文本与 fr 完全相同。法文按钮/标题/提示是原版数据，不是导入错。
8. **文本格式**：229 条正文含换行；12 条含 `#style…{…}`；3 条用 `%1`、1 条用 `%2`；#122364–366 是带占位的集团军死亡文案。不要改写占位符/样式；NBSP（`\xa0`）也存在，如 "They have to hold\xa0!"。
9. **标题不总是短标题**：#122491 的 TitleToken 是 282 字符整段文字（疑似数据错误）；标题均值 22.4 字符。别按短文本截断。
10. **不要假设“二按钮必有提示 / 单按钮必无提示”**：71 条单按钮带提示；1 条二按钮（#122366 OK+Cancel）无提示；全表只有 1/2 个按钮。
11. **不要拿旧中文名“映射事件描述符”当显示名**：显示的是 TitleToken 文本；旧 zh_labels 是机器翻译。数据无 ClassNameForDebug / _ShortDatabaseName / GUID，只能用 object id 或文字定位（重建后 id 可能变）。
12. **相似但不同**：`TDynamicCampaignEventDescriptor`（5 个，ClientType，不是弹窗表）；`DynamicCampaignPostEventPopup_WithLocalizedContent`（`.xyz` 2 个内联弹窗动作，不引用本表）。别合并/互改。
13. **可触发性未知**：365 条全无静态引用；event_popup.dic 47 条、Events 227 张图未用；不排除部分为遗留/未用。别因为表里有就认为当前游戏会弹。
14. **“新弹窗”只做 NDF 侧还不够**：触发/回调/条件不在这个对象里；必须找运行期/脚本入口（`PostEventPopup_FromGDDescriptor` 是线索）。拿到调用证据前别声称加一行数据就能生效。

## 7. 证据 / 复算方法

- **主库**：`core.ndf_explore.Model()`（`core/ndf.py` 解析 data/ndf/everything.ndfbin）→ `class index = n.classes.index("TStrategicMapEventPopupDescriptor") = 364`；按 `o.class_id == cid` 得 365 对象，ids min 122364 / max 122882。声明属性按 `p.class_id == cid` → 4 条（1982–1985）。
- **填充**：`Counter(tuple(prop names))` → 364×4 属性、1×3（#122366 无 Texture）。`Counter(type codes)` → 见 §2.2。`top_objects` 包含 365/365。全库递归 ObjectReference 扫描 → 0 入边。
- **ID 段**：122364–122882 的所有对象 → 365 本类 + 154 TUIResourceTexture（无第三类）；362 ObjectReference 的不同 targets 与这 154 个 TUI 集合相等。
- **按钮**：遍历 ButtonListToken.items（416）→ 每项 `it.items` = 2 个 LocalisationHash；长度 Counter {1:314, 2:51}；value==0 计数 245；非 0 distinct 171；签名 4 种：1 按钮且提示=0 → 243；1 按钮且提示≠0 → 71；2 按钮且两条提示都≠0 → 50；2 按钮且两条提示都=0 → 1。
- **字典**：用 `game_data.GameData()` 只读 `pc\localisation\us\localisation\event_popup.dic`；`struct.unpack_from("<I", blob, 4)` = 1044（含 sentinel）；重算实际条目 = 1043；`schema_audit.read_dic` 会多读 sentinel（得到 1044 条，含 9223372036854775808 假条目）。996 个用到的 hash 全部可解，47 条未用；跨全库 LocalisationHash 交叉检查：其它类 0 次使用这 996 个 token。
- **场景**：`vfs_index.json`：31,263 文件 / 542 个 `ndfscripting*.ndfbin`（另有 6 个 ndfscripting .ppk；名字含 ndfscripting 共 548）/ 1,402 个 `.kdt`/`.scenario` / 26 个 `.xyz`；`g.read` + `ndf.Ndf(data, path=k)` 逐文件（542 个 ndfbin）；检查 class 名、prop 名、全部 ObjectReference，以及 raw bytes 的 `Popup`（1,402 + 26 个）。全部 0。
- **RTTI / EXE**：`archive/shelved/reverse_engineering/re_rtti.txt` L9041、L9067–9070、L9017–9018、L6410、L13612–13613；`data/orig/WarGame3.exe.orig` 字符串偏移 26812928 / 26814736 / 26814760 / 26814796 / 26814828 / 22653392 / 26813412。`archive/research/WRG-Patcher-src/src/ndf/classification/NativeResourceRules.h` L140–172 把 `event_popup.dic` 列为本地化原生资源；其 Dic 解析使用 `entries-1`（印证 sentinel）。
- **旧浅层一致**：`class_schema_all.json` L11308–11337、`component_audit.json` L54815–54913（365/4；Texture 只列 TUIResourceTexture，samples 326/327）。
- **文本统计**：标题 360 distinct（重复 3 与 4），正文 365 distinct；长度 min/mean/max 22.4/2/282；正文 156.5/23/400；换行 229、`#style` 12、`%1` 3、`%2` 1；us==fr 计数 152/996、69/365。
- **配图统计**：154 distinct TUI、hist 1:35 / 2:80 / 3:23 / 4:12 / 5:2 / 20:2；154 全 Events + mask 67125248；154/381 使用，227 未用（与 TUIResourceTexture 档案一致）。
- **未验证的部分**：没有启动游戏；没有反编译 `PostEventPopup_FromGDDescriptor` 的参数；没有触发任何弹窗。所以 §2.8 的“运行期消费”只是**类名/字符串证据 + 推断**。

## 8. 未知项与实验规格

### 8.1 未解问题

- **触发/绑定**：365 条静态零引用；`PostEventPopup_FromGDDescriptor` 的参数是 object id / GUID / 名称？`TProperty<TGUID,TStrategicMapEventPopupDescriptor>` 的 GUID 是事件 id 还是别的？需要反编译器/运行期调试。
- `TStrategicMapEventPopupDescriptorData` 存什么（描述符 + 已读/次数状态？）；Manager 的查表键是什么？
- **ButtonListToken 第二 hash 是否真的是 UI hint**（悬停/按钮下/点击后）？并行脚本动作叫 `Button1Hint`，但 NDF 路径是否同样显示未证实；实际后果逻辑在哪里实现（脚本？代码？）未知。
- 2 按钮弹窗点击后实际差别、是否真可选择；#122366 的 Cancel 做什么？50 条有提示的 2 按钮弹窗的后果是不是只写在提示里？
- 365 条是否全部在现版可触发/在用？47 条 dic 未用、227 张事件图未用、全表 0 入边，有遗留嫌疑。
- #122491 的 282 字符 TitleToken 是有意（标题即长文）还是复制错误？UI 是否截断/换行？
- us 字典里大量法文（69/365 条弹窗字段与 fr 同文）是原版未本地化/回退，还是加载语言问题？
- Texture 缺省（#122366）与 TRAN 形态（#122364/365）在 UI 上怎么表现？替代事件图是否必须 67125248 mask 的 TUI？图片宽高/格式限制未知。
- 标题/正文 token 是否也被脚本/其它系统按 hash 直接引用（不经过本表）？本次全库 NDF 未发现；`.xyz` 未做 hash 统计。
- 365 条与哪个/哪些战役一一对应？ID 段 + 主题的 13 组只是人读 heuristic；实际触发链/归属未知。

### 8.2 实验规格（全部 `not_run`；由 lead 统一测试通道执行，子 Agent 不启动游戏）

| id | 状态 | 做什么 | 预期 / 判读 |
|---|---|---|---|
| **TSME-T1** | not_run | 进 Army General 战役走一次可复现弹窗（集团军全灭或天气）；记录实际是 #122364/#122365/#122366 中哪条，核对 Title/Description/按钮/图；看 TRAN rank icon 与 #122366 无图的样子 | 弹出候选之一且字段一致；三条集团军全灭的触发差异（%2、OK/Cancel）未定 |
| **TSME-T2** | not_run | 把已确认会触发的弹窗（如 #122370）的 TitleToken 由 115260363791618 换成已有 7376663273168130（Furia francese），Description 不动；复现该事件 | 标题变而正文/按钮/图不变 → hash 直连字典；不变 → 另有缓存/键 |
| **TSME-T3** | not_run | 对可触发的单按钮带提示弹窗（如 #122394，OK→7376663416852661）把提示改成 #122370 的 7376663282634932，另一组改 0；再试给 #122366 加提示 | 若第二 hash 是 hint：提示随换值/置 0 变化；不看提示则另解。也可判断提示是否只作告知 |
| **TSME-T4** | not_run | 把会触发的弹窗 Texture 换成另一张 Events 图（如 #122426 ONU_Conseil.PNG 的 TUI），或克隆原 TUI 换 FileName；另把 #122364 的 TRAN 换成 TUI | 图变；不变则受宽高/格式/mask 约束或有别处图来源；TRAN→TUI 若正常则两形态通用 |
| **TSME-T5** | not_run | 在 us `event_popup.dic` 把 hash 67791314114133（OK，310 次）的文本改 "Continue"；另把 Déployer（1843372857299）的 us 文本改英文 | 所有 OK 都变 Continue（共享字典键的全局影响）；法文按钮只在该弹窗变英文（验证 11 语言各自 dict） |
| **TSME-T6** | not_run | 调试器观察 Manager 的加载表；或在可调用 `PostEventPopup_FromGDDescriptor` 的脚本环境传 object id / TGUID，看哪个参数能打开目标弹窗；记录 `TProperty<TGUID,…>` 的 GUID 来源 | 确定触发键/调用约定：按 id 可直接调试，按 GUID 则 GUID 在别处生成 |
| **TSME-T7** | not_run | 记录各战役实际弹过的标题与 365 条全集对照；看 47 条未用字典、227 张未用图是否对应已废弃弹窗/备用图 | 并非 365 条都能触发，可能有一批旧战役文案遗留 |

## 9. 来源（查过什么 / 找到什么）

**仓库内文档（已读）**

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2（深度档案格式）
- [`data/reports/schema_reference.json`](../../../data/reports/schema_reference.json) L29734–29796（本类条目：365 / 4 属性 / 填充 / samples）
- [`docs/UNIT_SCHEMA.md`](../UNIT_SCHEMA.md) L306（365 / 4 属性）；[`docs/modules/00-overview.md`](00-overview.md)（对象总览；全 375 类深度的目标）
- [`docs/NDF_DATA_GRAMMAR.md`](../NDF_DATA_GRAMMAR.md) §1.2–1.4（L39–84：类型码、LocalisationHash、顶层对象；L556：顶层对象 30,258）
- [`docs/UNIT_AUTHORING_GUIDE.md`](../UNIT_AUTHORING_GUIDE.md) §1.2–1.4（L47–92：对象图、稀疏实例、五种标识）
- [`docs/SCRIPT_DSL.md`](../SCRIPT_DSL.md) §`DynamicCampaignPostEventPopup_WithLocalizedContent`（L466–481；Button1Hint/Button2Hint 命名）
- [`docs/SCRIPTING.md`](../SCRIPTING.md) L129–138（.xyz 的 2 个弹窗动作实例）
- [`docs/modules/03-visual.md`](../03-visual.md) L152（TUIResourceTexture 入引用里列了本类 362 次）
- [`docs/modules/deep/TUIResourceTexture.md`](TUIResourceTexture.md) §2.5 / L112–126 / L252（154/381 事件图、362 引用、2 TRAN + 1 缺；本轮复核一致）

**旧浅层 / 逆向工件（只读）**

- `archive/shelved/bigmek_data/schema/class_schema_all.json` L11308–11337（365 / 4）
- `archive/shelved/bigmek_data/schema/component_audit.json` L54815–54913（365 / 4；Texture refs 仅 TUIResourceTexture；zh_class「映射事件描述符」）
- `archive/shelved/reverse_engineering/re_rtti.txt` L9041（…DescriptorData）、L9067–9070（Descriptor、Manager、Singleton、TProperty<TGUID,…>）、L9017–9018（StrategicEventPopUpModaleType traits）、L6410（TStrategicEventPopupCallback）、L13612–13613（UI 类）
- `data/orig/WarGame3.exe.orig` 字符串偏移 26812928（ExecuteEventPopupAction）、26814736（SetEventPopupCallback）、26814760（PostDialogPopup_FromGDDescriptor）、26814796（PostEventPopup_FromGDDescriptor）、26814828（PostEventPopup）、22653392（StrategicEventPopUpModaleType）、26813412（TStrategicMapEventCallback）
- `archive/research/WRG-Patcher-src/src/ndf/classification/NativeResourceRules.h` L140–172（`event_popup.dic` 属本地化原生资源；TRAD count 含 sentinel）
- `archive/research/rd_mod-src/development/versioning/v1.0.0/local-artifacts.csv` L42597 等（13 个 event_popup.dic 文件：11 语言 + dev + deprecated）
- `data/reports/vfs_index.json`（31,263 文件；13 个 event_popup.dic / 26 个 .xyz / 542 个 ndfscripting .ndfbin；另 1,402 个 .kdt/.scenario）

**本机只读重算（不入库，%TEMP%）**

- `%TEMP%\popup_analysis1.py`（声明属性/填充/类型/Title/Description/Button/Texture 分布）
- `%TEMP%\popup_analysis2.py`（ButtonList 结构、对象全值、入边扫描、相邻 Event 类）
- `%TEMP%\popup_analysis3.py`（文案/提示 token、跨类 token 重合、TDynamicCampaignEventDescriptor）
- `%TEMP%\popup_analysis4.py`（event_popup.dic 覆盖、Texture 路径、主题）
- `%TEMP%\popup_analysis5.py`（id 段构成、按钮签名、特例）
- `%TEMP%\popup_textstats.py`（文本长度/标记/法英同文统计）
- `%TEMP%\popup_scan_scenario.py`（542 个场景 ndfbin + 1,402 个 .kdt/.scenario 原始字节 + 26 个 .xyz）
- `%TEMP%\exe_popup_probe.py`、`exe_ctx_dump.py`（EXE 字符串与上下文）

**社区 / 外部（查过，无本类专条）**

- WGRD-Mod-Toolkit `Mod-SDK-Public/src/content/docs/parameters/*.md`：grep `EventPopup`、`StrategicMap`、`TitleToken`、`ButtonListToken` = **0 命中**。
- rd_mod `development/docs`：grep `popup`、`StrategicMap` = **0 命中**（只有 local-artifacts.csv 的文件清单）。
- Web 搜索（2026-12-21）：`"TStrategicMapEventPopupDescriptor"`、`"StrategicMapEventPopup"`、`"event_popup.dic"`、`"PostEventPopup_FromGDDescriptor"`、`DynamicCampaignPostEventPopup` —— **无专门页面/源码**。
- 查到的最接近的社区页：[TK3600's cheat sheets · Wargame-Red-Dragon-modding-wiki](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（GitHub Wiki 镜像）—— 只在 “campaign stuff / files” 里说 `510117427\NDF_Win.dat` 用于 campaign editing、`ndfscripting` 用于战役初始化/战斗群，**没有本类或 event_popup 的字段说明**；只能当“战役数据在哪个 NDF 层”的背景。
- 旧中文攻略/翻译项目等页面与本类字段无关，未采信。

---

*机器可读版（含 4 个 key_fields、18 条 evidence、21 条 sources、7 条 not_run tests、10 个 open_questions）：
[`data/modules/deep/TStrategicMapEventPopupDescriptor.json`](../../../data/modules/deep/TStrategicMapEventPopupDescriptor.json)。*
