# 深度档案质量审计（DEEP_QA）

- 日期：2026-12-21 13:35 · 覆盖 375 类中的 **40 份已验收档案**
- 审计脚本：逐份 JSON 对比 `data/reports/schema_reference.json` 的声明属性列表

## 结论：40/40 通过（0 flagged）

- JSON 解析成功；`class` 与文件名一致；14 个必填键齐全（class,title_zh,status,confidence,summary,what_it_does,how_to_use,key_fields,relations,pitfalls,evidence,sources,tests,open_questions）
- **`key_fields` 覆盖 schema 全部声明属性，缺 0、多 0**（40 份合计 280 个字段项）
- `sources` 全部非空（合计 772 条）；`tests` 全部非空（合计 311 条，全部 not_run）；`open_questions` 合计 411 条
- 每份都有对应的 `docs/modules/deep/<类>.md`（合计 13411 行）
- status：{'needs_test': 40}；confidence：{'确定': 37, '推测': 3}

## 说明

- 审计只验证**结构/覆盖**，不验证每条结论是否正确；语义 QA 由 lead 抽查（已解决 1 处 TBlindageProperties vs TArmorDescriptor 冲突并回改档案）。
- `confidence=推测` 的 3 份：THeliApparenceModuleDescriptor、TInflammableModuleDescriptor、TMouvementHandlerHelicopterDescriptor（结构/计数确定、运行时效果未测）。
- 所有 `tests` 均 `not_run`：待统一游戏测试通道。
