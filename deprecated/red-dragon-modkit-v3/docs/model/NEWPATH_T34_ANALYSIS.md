# T-34 新路径分析（2026-12-09）

目标：把 T-34 自制模型放到新路径，让 T-34/85 卡面改为调用新路径。

结论：**尚未成功**。数据侧大多数步骤已打通，但游戏在构造
`TMeshLifeOwner` 时崩溃。本文记录三次尝试、弹窗/崩溃数据和下一步。

---

## 1. 弹窗数据

CrashSender 弹窗本身没有文本详情；实际数据在：

```text
%LOCALAPPDATA%\CrashRpt\UnsentCrashReports\WARGAME_131544\
%LOCALAPPDATA%\Temp\CrashRpt_<uuid>\crashdump.dmp
```

最新 dump（2026-12-09 15:00:38）解析：

```text
exception: c0000005 ACCESS_VIOLATION
eip:       0x0146dbe2  (WarGame3.exe + 0x106dbe2)
ecx:       0x00000000
指令:      mov edi, dword ptr [ecx+0x10]
栈:        TMeshLifeOwner / TPoolAllocation<TMeshLifeOwner>
```

即：

```text
引擎把 0 当作某个 life-owner / mesh 资源指针，
读取 [0+0x10] 时访问违规。
```

这不是随机崩溃；是模型路径/资源注册不完整导致的空对象。

对应历史报告中的同一地址：

```text
0x146DBE2 — 网格 life owner 路径
```

---

## 2. 三次尝试

### 2.1 新增节点：T-34 高模 donor

```text
p3_new_path:
  anchor assets\3d\units\rda\t-34
  new leaf t34x.ase2ndfbin
  donor rda\t-34\t-34.ase2ndfbin
```

结果：

- mesh 节点新增成功，invariants 通过；
- T-34 高模是 2 subpart，引擎要求新节点 1 subpart；
- 进游戏/选卡崩溃，地址同上。

### 2.2 新增节点：T-34 mid donor（1 subpart）

```text
donor rda\t-34_mid\t-34_mid.ase2ndfbin
```

结果：

- 1 subpart，节点有效；
- skeleton 的 T-34 leaf 在 RDA/POL/URSS/NK 四处共享，按 leaf 改名会全部改；
- 进卡面仍崩溃。

### 2.3 原地改路径（不新增节点）

把 RDA T-34 高模字典路径直接改成：

```text
assets\3d\units\rda\t-34\t34x.ase2ndfbin
```

保留原记录，只做同长度改名；skeleton 只改 RDA 路径；NDF 同步新路径。

结果：

- 军械库能正常进入；
- 搜索/选中 T-34 时仍崩溃，地址 `0x146dbe2`。

---

## 3. 已同步的四类数据

| 层 | 状态 |
|---|---|
| mesh_all.spk 字典/节点 | 已改 |
| skeleton_all.spk 路径 | 已改 RDA |
| NDF ASCII + UTF-16 wide | 已改，验证 old=0/new=1 |
| texobject RDA | 已改，旧路径替换为新路径 |

texobject 修改后，军械库可以打开；但 T-34 卡面加载仍崩。

---

## 4. texobject 修改细节

RDA 条目：

```text
pc\texturegroup\assets\3d\units\rda\t-34\texobject_.ndfbin
```

路径字符串：

```text
Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin
→ Assets/3D/Units/RDA/T-34/T34X.Ase2NdfBin
```

NDF 容器内部的字符串不是普通 STRG，`patch_string` 找不到；直接在 blob 内做
同长度字节替换，并更新 dat 条目 MD5/字典 checksum。

---

## 5. 已排除

- 子部件数：mid donor 已 1 subpart，仍崩；
- 空 NDF 路径：ASCII/UTF-16 都已验证替换；
- texobject 缺失：已补 RDA texobject；军械库因此不崩；
- 路径长度：新旧 ASCII/leaf 长度一致；
- 崩溃不是弹窗/输入法问题：是加载 T-34 模型资源时 null deref。

---

## 6. 下一步

1. 继续查 `TMeshLifeOwner`：新路径是否还需要 **mesh_all.ppk / textureproxy** 条目，
   或 skeleton 的 **新 block**；
2. 用已知成功的新路径配方（M35 / M1）做对照，比较 T-34 的 NDF 引用；
3. 若 T-34 路径有 LOD 组（high/mid/low）特殊绑定，需要把整组路径一起迁移；
4. 保留生产方案：先只改值/换材质，新路径作为单独实验，不在游戏主环境上长期保留。

---

## 7. 当前状态

```text
游戏文件：pristine
CrashSender：已关闭
临时 UI helpers：已移除
T-34 新路径：未完成
```

所有测试后的原始数据已恢复；下一次实验前先重新 backup。


## 8. T-80X 对照试验（2026-12-09）

为区分“T-34 路径特殊”还是“当前游戏版本的新路径机制坏了”，用历史上验证成功的
T-80U → T-80X 配方重新跑了一遍：

```text
old: GameData:/Assets/3D/Units/URSS/T-80U/T-80U.Ase2NdfBin
new: GameData:/Assets/3D/Units/URSS/T-80U/T-80X.Ase2NdfBin
old leaf: t-80u.ase2ndfbin
new leaf: t-80x.ase2ndfbin
donor: usmc\lav_25\lav_25.ase2ndfbin
```

结果：

```text
build 成功
NDF ASCII+wide 全层验证 OK
军械库可进
选中 T-80U 卡片时仍然 c0000005 @ 0x146dbe2
栈：TMeshLifeOwner
```

历史文档中该配方在 2026-12-02 成功（T-80UK 卡面显示 LAV-25）；
当前 2026-12-09 Epic 更新后的可执行文件上失败。

### 结论

```text
当前游戏版本下，新增/改名模型路径会在 TMeshLifeOwner 处 null deref
不是 T-34 数据独有问题
```

这使“新路径导入”目标被外部版本更新阻塞；继续纯数据修补无法绕过。

### 可选方向

1. 回退到 2026-12-02 的 WarGame3.exe / 游戏数据版本再验证；
2. 退役新路径议题，保留“覆盖既有路径”的模型替换方案；
3. 逆向新版 WarGame3.exe 的 0x146dbe2 附近逻辑（成本高）。


## 9. T-80X + texobject 对照

在 T-80X 对照实验上又补了 T-80U texobject：

```text
pc\texturegroup\assets\3d\units\urss\t-80u\texobject_.ndfbin
Assets/3D/Units/URSS/T-80U/T-80U.Ase2NdfBin
→ .../T-80X.Ase2NdfBin
```

结果：

```text
军械库可进
选卡时仍然 c0000005 @ 0x146dbe2
```

因此 texobject 不是这次崩溃的唯一缺口；当前版本对新增/改名路径的
`TMeshLifeOwner` 注册整体失效。

2026-12-09 起，所有新路径实验都恢复到 pristine，未留在游戏环境。
