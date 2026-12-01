# CS2 知识库发布状态

核验日期：2026-11-30

## 当前快照

| 项目 | 状态 |
|---|---|
| 资源条目 | 126 条，11/13 条历史待核已处置，悠悠有品和 R8GAME 仍需补充费率证据 |
| 场景文章 | 18 篇，术语 63 条 |
| 语料 | 672 段，包含文章、资源、武器、地图、点位、指令、补丁、VRS、战队档案和亚洲 VRS 对比 |
| 评测集 | 160 题，单段可覆盖 158 题，按题型要求可覆盖 160 题 |
| 混合检索 | Hit@3 157/160，联合覆盖 160/160 |
| 静态 Wiki | MkDocs 严格构建通过，18 篇场景文章含 Mermaid 图示；首页、交易页、收藏品页和语义检索页完成桌面与移动端回归 |
| 自动化 | VRS 同步、Valve 补丁快照、Pages 发布和月度链接巡检工作流已配置 |
| 测试 | 72 项测试和 5 个检索子测试通过 |

## 仍需外部证据

- 悠悠有品当前 CS2 普通出售卖家费率、提现费率适用业务和生效时间。
- R8GAME 活动起止日期、订单适用条件、活动外交易费率和提现费率。
- NGA CS2 分区、Counter-Strike Wiki、CSGOLuck 主站的受限入口状态。
- Esportal 跳转到 Fragnet Arena 后，旧账号、天梯、反作弊与权益是否延续。

## 仍需客户端验证

- `data/lineup_regression_2026-11.md` 列出的 56 条投掷点位需要在当前 CS2 练习房逐条复现。
- 当前工作环境没有 Steam/CS2 客户端，因此点位状态保留为“待客户端复现”。

## 发布前命令

```powershell
.venv/Scripts/python scripts/merge_resources.py
.venv/Scripts/python scripts/build.py
.venv/Scripts/python -m mkdocs build --strict
.venv/Scripts/python scripts/eval_retrieval.py 3 --backend both
.venv/Scripts/python -m pytest
```

对应的逐项维护说明见[开发清单](DEVELOPMENT_CHECKLIST.md)，逐条资源证据见[data/link_reviews/2026-11.md](../data/link_reviews/2026-11.md)。
