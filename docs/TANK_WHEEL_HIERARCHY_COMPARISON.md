# 坦克负重轮/悬挂骨骼跨车型对比

> 数据源：`unit_parts_inventory.json` 高模路径 + `tools/bigmek_assets.skeleton_info`。
> 只读解析，验证日期 2026-12-02。

## 核心规律

所有抽样坦克的 `roue_elev_*` 都分成两类：

1. **固定端轮**：父级是 `chassis`
2. **悬挂负重轮**：父级是 `root`（-1）
3. 每根 elevation 骨下面再挂一根 `roue_*`，负责轮子自转

因此引擎不需要固定“每侧 5/6/7 个轮子”的常量；
它按名称表找存在的 `Roue_Elev_D/G1..9`，存在就处理，缺失就跳过。
是固定还是悬挂，由骨架父子关系决定。

## 抽样结果

| 车型/模型 | 每侧 elevation 骨 | 固定（chassis 子级） | 悬挂 root |
|---|---:|---|---|
| T-34/85 | 7 | d1, d7 | d2–d6 |
| T-55 | 7 | d1, d7 | d2–d6 |
| T-62 | 7 | d1, d7 | d2–d6 |
| AMX-30B | 7 | d1, d7 | d2–d6 |
| T-64A | 8 | d1, d8 | d2–d7 |
| T-72 | 8 | d1, d8 | d2–d7 |
| T-80U | 8 | d1, d8 | d2–d7 |
| Chieftain Mk10 | 8 | d1, d8 | d2–d7 |
| Centurion Mk5 | 8 | d1, d8 | d2–d7 |
| M60A1 | 8 | d1, d8 | d2–d7 |
| M1 Abrams | 9 | d1, d9 | d2–d8 |
| Leopard 1A1 | 9 | d1, d9 | d2–d8 |
| M48A5 | 9 | d1, d8, d9 | d2–d7 |

说明：表里的数量是“elevation 骨骼”的数量，通常等于
**负重轮数 + 2 个端轮（诱导轮/主动轮）**；M48A5 多一个固定轮，
但依然遵循“chassis 子级固定、root 悬挂”的规则。

## 和引擎名称表的关系

`WarGame3.exe` 中有：

```text
Roue_Elev_D1 .. D9
Roue_Elev_G1 .. G9
Roue_D1 .. D17
Roue_G1 .. G17
```

这解释了两件事：

- 上表最多到 9 个 elevation 骨，和引擎上限一致；
- 不同车型可以在 1..9 之间自由减少/增加骨骼，因为引擎只是按名称查表，
  不是写死每侧 5/6/7 个。

## 结论

“其他单位轮子数量不同”并不推翻这个机制：

```text
模型骨架：决定有哪些 roue_elev_dN 骨骼、谁是 chassis 子级、谁是 root
引擎：按 Roue_Elev_D/G1..9 名称表逐个查找
      chassis 子级 → 固定端轮
      root → 独立悬挂
```

所以 T-34 的 d1/d7 固定、d2–d6 悬挂只是这套通用规则的一个实例。
