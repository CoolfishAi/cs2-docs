# CS2 中文知识库

MkDocs 从 `build/wiki/` 生成静态站。页首支持中文关键词搜索，[语义检索](wiki/semantic.md)使用中文 BGE 模型，返回原文片段并链接到具体小节或表格行。两种检索都在浏览器内运行。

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
| `docs/glm/` | 两份 Word 文档和一份 Excel 原件。结构化资源来自《条目集》和《扩充清单》，《全景梳理》提供历史背景 |
| `data/resources.yaml`、`data/resources.csv` | 126 条去重资源，保留来源及有差异的历史字段 |
| `data/overrides.yaml` | 经复核的修正，含资料出处、核查日期、结论及未决原因 |
| `data/conflicts.md`、`data/link_report.csv` | 历史措辞差异、链接的 HTTP 检测结果 |
| `data/facts.yaml`、`data/updates.yaml` | 分别记录核验日期、来源和版本里程碑 |
| `data/weapons.yaml`、`data/maps.yaml` | 游戏装备数值、竞技地图及中英报点 |
| `data/vrs.json` | Valve 全球、欧洲、美洲和亚洲各榜前 30 名的积分及阵容，含榜单日期和固定提交来源 |
| `content/` | 11 篇场景文章及 53 条术语 |

2026-11-30 对原有 13 条待核资源逐项复查，12 条已处置，悠悠有品当前 CS2 出售费率仍待官方明确。BitSkins 和 WTFSkins 保留为历史记录，CSGO Trader 的两条记录合并并保留双方来源。资源页“复核记录”可查看逐项依据。状态 `verified` 对应记录中的核验范围，`needs_review` 表示仍有待查事项，`conflict` 表示来源存在未解决差异。

改动原始资源修正后可重新生成目录。以下命令使用上述虚拟环境中的 Python。

```shell
python -m pip install python-docx openpyxl requests
python scripts/merge_resources.py
python scripts/check_links.py
python scripts/build.py
```

## VRS 更新与 Pages 部署

`python scripts/update_vrs.py` 从 Valve 官方仓库获取最新榜单，四榜使用同一提交和发布日期。重新运行 `scripts/build.py` 后，排名会同步进入 Wiki 和检索语料。完整榜单从排名页各赛区的来源链接访问。[Valve 官方仓库](https://github.com/ValveSoftware/counter-strike_regional_standings)

[同步工作流](.github/workflows/update-vrs.yml)支持手动触发，也会在默认分支每日北京时间 12:23 检查。榜单有变更时提交快照、生成的 Wiki 和语料，并在 `main` 调用发布流程。启用托管时，默认分支使用 `main`，允许同步作业写入该分支，并将仓库 **Settings → Pages → Source** 设为 **GitHub Actions**。[Pages 工作流](.github/workflows/pages.yml)支持推送至 `main` 或手动触发，构建并发布 `site/`。

## 向量检索与 70 题评测

```shell
python scripts/search.py "队伍连输几局还能领多少钱？" -k 3
python scripts/eval_retrieval.py 3
```

检索使用固定版本的 BGE-small-zh-v1.5 量化 ONNX 权重，问题和片段使用同一分词器，按归一化 512 维向量的余弦相似度排序。语料变动会触发重建。命令行和网页共用索引。[模型说明](https://huggingface.co/BAAI/bge-small-zh-v1.5)

[70 道题](data/eval/questions.yaml)沿用原有关键词判据。若同一片段包含某题全部必需关键词，该题视为可覆盖；若这样的片段进入前三条，该题计入 Hit@3。2026-11-30 的 461 段语料覆盖 70/70 题。

| 检索器 | Hit@1 | Hit@3 | MRR@3 |
| --- | ---: | ---: | ---: |
| 中文 BGE | 56/70 | 66/70（94.3%） | 0.8667 |
| 字符 bigram TF-IDF 基线 | 49/70 | 64/70（91.4%） | 0.8000 |

[逐题报告](build/retrieval_eval.json)记录两个检索器的前三条结果、首个命中位置、模型版本及语料哈希。BGE 仍有四道未命中，分别涉及竞技胜分、炸弹爆炸获胜奖励、FACEIT 适用人群，以及 CT 和 T 的燃烧道具差异。该指标衡量检索原文中关键词的覆盖情况。
