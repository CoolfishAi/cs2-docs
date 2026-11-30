# CS2 知识库 · 数据层

单一数据源：`data/resources.yaml`（由 3 份原始文档合并而成）。Wiki 与 AI 语料都从它生成。

| 文件 | 说明 |
|---|---|
| `data/resources.yaml` | 主数据：127 条去重资源，含 taxonomy、tags、review 状态、`*_alt`（两源不一致的原值） |
| `data/resources.csv` | 同上的表格版，便于筛选 |
| `data/overrides.yaml` | **人工/联网核验后的修正**，合并脚本最后应用，可复现 |
| `data/facts.yaml` | 带 as_of 与来源的时效性事实（14 条：Major、交易保护、费率、地图轮换、武器调价、机制重做等） |
| `data/weapons.yaml` | 武器（34 种）、投掷物（6 种）、护甲与装备（4 种）结构化数值主数据 |
| `data/maps.yaml` | 现役 7 张竞技地图及中英点位（Callouts）主数据 |
| `data/updates.yaml` | CS2 关键版本与生态里程碑（2023–2026，共 14 条） |
| `data/conflicts.md` | 自动生成的"两源措辞差异"清单（多数只是互补，真正冲突已在 overrides 处理） |
| `data/link_report.csv` | 链接检测结果 |
| `scripts/merge_resources.py` | 合并脚本（读 `docs/glm/`） |
| `scripts/check_links.py` | 批量链接检测 |

review 状态：`ok` 两源一致 / `conflict` 两源有差异待看 / `verified` 已联网核验 / `needs_review` 待复核。

流程：改 `overrides.yaml` → `python scripts/merge_resources.py` → `python scripts/check_links.py`。

## 内容层
- `content/{newbie,trading,esports,gameplay,history}/`：5 个场景共 11 篇文章（YAML frontmatter + Markdown），`content/glossary.yaml` 53 条术语。
- `python scripts/build.py` → `build/wiki/`（Wiki 页面，含资源分类表与 `reference/` 武器/地图/更新史参考页）与 `build/corpus.jsonl`（RAG 语料，342 块：文章按小节、术语、事实、资源、武器、地图、更新均自包含）。
- 文章 frontmatter 的 `confidence`/`volatility` 决定复核频率；`confidence: low` 的内容需官方复核。

## 评测
- `data/eval/questions.yaml`：70 道真实问题（新手/交易/赛事/武器装备/地图点位/版本史）+ 关键词与标准答案要点。
- `python scripts/eval_retrieval.py 3`：纯 Python 的字符 bigram TF-IDF 检索基线，报告 coverable（语料里有没有答案）与 hit@k。改内容或换检索器后重跑对比。
