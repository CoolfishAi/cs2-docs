# CS2 中文知识库

MkDocs 从 `build/wiki/` 生成静态站。页首支持中文关键词搜索，[语义检索](wiki/semantic.md)结合中文 BGE 向量和字符 bigram TF-IDF，返回原文片段并链接到具体小节或表格行。两种检索都在浏览器内运行。

## 本地预览

使用 Python 3.12。Windows PowerShell 在仓库根目录执行以下命令。macOS 或 Linux 将 `.venv/Scripts/python` 替换为 `.venv/bin/python`，用 `python3.12 -m venv .venv` 创建环境。

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements-wiki.txt
.venv/Scripts/python scripts/build.py
.venv/Scripts/python -m mkdocs build --strict
.venv/Scripts/python -m http.server 8765 --bind 127.0.0.1 --directory site
```

打开 [本地 Wiki](http://127.0.0.1:8765/)。首次构建从 Hugging Face 和 npm 下载固定版本的模型与浏览器运行时并校验哈希，缓存在 `~/.cache/cs2-docs/`。可用环境变量 `CS2_MODEL_CACHE` 指定缓存目录。生成的 `site/` 可直接交给支持目录索引的静态 HTTP 服务器，模型和推理组件随站点提供，访客首次使用语义检索时才加载。

## 数据与复核

| 来源 | 用途 |
| --- | --- |
| [历史输入快照](docs/glm/README.md) | 两份 Word 文档和一份 Excel 原件。结构化资源来自《条目集》和《扩充清单》，《全景梳理》提供历史背景 |
| `data/resources.yaml`、`data/resources.csv` | 126 条去重资源，保留来源及有差异的历史字段 |
| `data/overrides.yaml` | 经复核的修正，含资料出处、核查日期、结论及未决原因 |
| `data/conflicts.md`、`data/link_report.csv` | 历史措辞差异、链接的 HTTP 检测结果 |
| `data/facts.yaml`、`data/updates.yaml` | 分别记录核验日期、来源和版本里程碑 |
| [Valve 补丁快照](data/patch_notes.json) | 最近 20 条已收录官方更新的英文节选、UTC 发布日期、Steam 新闻 GID 和原文链接 |
| `data/weapons.yaml`、`data/maps.yaml` | 游戏装备数值、竞技地图及中英报点 |
| [道具点位](data/lineups.yaml) | 七张地图的站位、瞄点、投法、效果和出处，对应 Wiki 点位参考页与 `lineup` 语料 |
| [武器箱与收藏品索引](data/collections_index.json) | 精选 4 个武器箱和 7 个收藏品，含隐秘级涂装的归属与磨损区间，以及所选箱子的稀有特殊物品。使用 `python scripts/sync_skins_meta.py` 可从固定上游提交重建快照 |
| [控制台指令](data/commands.yaml) | 指令示例、用途、适用范围和版本来源，对应 Wiki 指令参考页与 `command` 语料 |
| `data/vrs.json` | Valve 全球、欧洲、美洲和亚洲各榜前 30 名的积分及阵容，含榜单日期和固定提交来源 |
| [战队档案](data/teams.yaml) | 8 支全球与中国战队的 VRS 快照、别名、登记阵容和赛事履历，对应 Wiki 战队参考页与 `team` 语料 |
| `content/` | 18 篇场景文章及 63 条术语，含[战术与 Demo 复盘](content/gameplay/05-tactics-and-demo-review.md)、[逐图战术](content/gameplay/07-map-tactics.md)、[游戏机制与反作弊](content/gameplay/06-core-mechanics-and-anticheat.md)、[饰品模板与收藏品](content/trading/04-patterns-and-collections.md)和[Major 历史与战队](content/esports/03-major-history-and-teams.md) |

2026-11-30 对原有 13 条待核资源逐项复查，11 条已处置。悠悠有品当前 CS2 出售费率与 R8GAME 活动外费率仍待官方明确。BitSkins 和 WTFSkins 保留为历史记录，CSGO Trader 的两条记录合并并保留双方来源。资源页“复核记录”可查看逐项依据。状态 `verified` 对应记录中的核验范围，`needs_review` 表示仍有待查事项，`conflict` 表示来源存在未解决差异。当前语料还包含 8 支战队档案和 18 篇场景文章。

改动原始资源修正后可重新生成目录。以下命令使用上述虚拟环境中的 Python。

```shell
python -m pip install python-docx openpyxl requests
python scripts/merge_resources.py
python scripts/check_links.py
python scripts/build.py
```

## VRS 更新与 Pages 部署

`python scripts/update_vrs.py` 从 Valve 官方仓库获取最新榜单，四榜使用同一提交和发布日期。重新运行 `scripts/build.py` 后，排名会同步进入 Wiki 和检索语料。完整榜单从排名页各赛区的来源链接访问。[Valve 官方仓库](https://github.com/ValveSoftware/counter-strike_regional_standings)

[同步工作流](.github/workflows/update-vrs.yml)支持手动触发，也会在默认分支每日北京时间 12:23 检查。榜单有变更时提交快照、生成的 Wiki 和语料，并在 `main` 调用发布流程。启用托管时，默认分支使用 `main`，允许同步作业写入该分支，并将仓库 **Settings → Pages → Source** 设为 **GitHub Actions**。[CI 工作流](.github/workflows/ci.yml)在 push 和 PR 时检查数据、资源引用、风险提示、Wiki 锚点、严格构建和 TF-IDF 回归；推送到 `main` 时，验证成功后部署本次受测的 `site/`。[Pages 工作流](.github/workflows/pages.yml)也支持手动发布及 VRS 同步后的同一套验收。若需阻止合并失败的 PR，在仓库规则中将 CI 的 `verify` 设为必需状态检查。

## 补丁同步与资源巡检

`python scripts/fetch_patch_notes.py` 从 Steam News 的 CS2 官方公告源读取带 `patchnotes` 标签的记录，按 GID 去重并保留最近 20 条。快照的 `as_of` 是最新一条补丁的 UTC 发布日期，并按公告文本标记地图、武器、经济、反作弊和交易等复核主题。运行构建后，可从 Wiki 的「Valve 官方补丁日志」或语义检索进入公告原文。[Steam News API](https://partner.steamgames.com/doc/webapi/ISteamNews)

[补丁检查工作流](.github/workflows/check-updates.yml)每天北京时间 11:43 检查，也支持手动触发。运行摘要显示快照是否变化，`cs2-patch-notes` 附件提供完整 JSON。维护者可在本地重新抓取后核对差异，将重要变更编入中文里程碑。

[月度巡检工作流](.github/workflows/link-check.yml)每月 1 日北京时间 10:23 检查资源链接，运行摘要列出状态计数，CSV 附件保留 90 天。本次检查 126 条资源，106 条访问正常、16 条受限、3 条跨域跳转、1 条连接错误。二次核查修正了教学频道旧地址，悠悠有品的 CS2 出售费率与 R8GAME 活动外费率仍待官方公示。[11 月逐项复核记录](data/link_reviews/2026-11.md)

## Wiki 工具与本地 MCP

打开[本地武器参考页](http://127.0.0.1:8765/reference/weapons/)即可选两把游戏武器对比价格、基础伤害、穿甲率、射速和弹匣。关闭 JavaScript 后仍可阅读完整数据表。文章标题下方展示核验日期、置信度、易变性，以及文章已有的风险提示。

MCP 客户端可通过 stdio 调用混合检索、武器、地图报点、VRS 和资源查询。在虚拟环境安装 `requirements-mcp.txt` 后，将 `mcp_config.json` 的 `mcpServers.cs2-kb.command` 设为该环境的 Python 绝对路径，`args` 设为仅包含 `scripts/mcp_server.py` 绝对路径的数组。首次检索需要准备模型，更新语料后重启客户端的服务进程。[可复制的配置与五个工具示例](docs/MCP.md)

## 混合检索与 152 题评测

```shell
python scripts/search.py "队伍连输几局还能领多少钱？" -k 3
python scripts/eval_retrieval.py 3 --backend all
```

命令行和浏览器默认使用倒数排名融合（RRF）。BGE 分支按 512 维归一化向量的余弦相似度排序；TF-IDF 分支按相邻字符匹配。两路等权，每路第 r 名贡献 `1/(10+r)`，无关键词匹配时沿用语义排序。命令行可用 `--backend bge` 或 `--backend tfidf` 单独检索。[模型说明](https://huggingface.co/BAAI/bge-small-zh-v1.5)

[评测集](data/eval/questions.yaml)保留原题，并补充战队档案、逐图战术、eDPI、配置排错和饰品归属问题。当前构建包含 671 段语料，所有题目按题型要求检查证据覆盖。

| 检索器 | 单段 Hit@1 | 单段 Hit@3 | 单段 MRR@3 | 前三段联合覆盖 | 边界题证据召回 |
| --- | ---: | ---: | ---: | ---: | ---: |
| BGE + TF-IDF（RRF） | 121/152 | 149/152 | 0.8816 | 152/152 | 7/7 |
| 中文 BGE | 119/152 | 142/152 | 0.8542 | 145/152 | 7/7 |
| 字符 bigram TF-IDF | 116/152 | 146/152 | 0.8542 | 148/152 | 7/7 |

单段 Hit@3 要求前三条结果中有一段含全部关键词。联合覆盖允许不同片段分别提供答案要点。边界题还要求在指定资料页的单个片段中找到完整证据。按题型评分，混合检索命中普通题 141/141、跨条目题 4/4、边界题 7/7。[逐题报告](build/retrieval_eval.json)

本地验收先在已安装 Wiki 依赖的 Python 3.12 虚拟环境中执行 `python -m pip install -r requirements-mcp.txt pytest python-docx openpyxl`，然后依次执行：

```shell
python scripts/build.py
python -m mkdocs build --strict
python scripts/eval_retrieval.py 3 --backend both
python scripts/eval_retrieval.py 3 --backend all
python -m pytest
```

## 开发清单与协作规范

- [开发清单与提示词手册](docs/DEVELOPMENT_CHECKLIST.md)记录了 4 个阶段共 15 项已完成任务、验收结果与可复用的提示词。
- [发布状态摘要](docs/RELEASE_STATUS.md)集中记录当前快照、未决证据、客户端回归和发布前命令。
- [项目协作规则](AGENTS.md)：单一数据源、环境命令、合规红线与验证要求。
- 工作区 Skills（`.agents/skills/`）：
  - `cs2-kb-article`：场景文章、术语表与时效事实编写规范。
  - `cs2-kb-resource-review`：资源核验、`overrides.yaml` 维护与高风险红线。
  - `cs2-kb-data-sync`：结构化主数据与外部同步脚本规范。
  - `cs2-kb-eval-and-release`：评测集扩充、回归对比与发布前四步验收。
