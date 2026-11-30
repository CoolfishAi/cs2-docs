# CS2 知识库项目协作规则

本仓库同时服务于 **MkDocs 静态 Wiki** 与 **浏览器端 / 命令行 RAG 检索语料库**，所有变更必须保持单一数据源与双端同步。

## 1. 单一数据源原则
- 禁止手工修改 `build/`、`site/`（均为构建产物）以及自动生成的 `data/resources.yaml`、`data/resources.csv`、`data/conflicts.md`。
- 一切对第三方资源站点的增删、纠错、费率更新、状态复核，必须写入 `data/overrides.yaml` 后运行 `merge_resources.py`。
- 原始文档 `docs/glm/` 仅作历史输入快照保留，不得作为最新事实依据。

## 2. 环境与标准命令（Windows PowerShell）
- 统一使用 Python 3.12 虚拟环境 `.venv/Scripts/python`（macOS/Linux 为 `.venv/bin/python`）。
- 修改任何 `content/` 或 `data/` 后，必须依次执行：
  1. `.venv/Scripts/python scripts/build.py`（检查 `build/build_report.md` 无 `⚠️` 告警）
  2. `.venv/Scripts/python -m mkdocs build --strict`（确保零断链与零配置报错）
- 涉及 `scripts/`、检索或同步脚本的改动，还需运行 `.venv/Scripts/python -m pytest` 与 `.venv/Scripts/python scripts/eval_retrieval.py 3 --backend both`。

## 3. 合规与事实底线
- **高风险类别（`risky`：开箱类、第三方充值、商人工具）**：只做客观生态记录，严禁推荐性表述或引流跳转；开箱类必须保留「监管灰色地带、未成年人不可参与、不构成使用推荐」，上号型需标明账号密码与令牌高风险。
- **时效性数据**：费率、交易保护规则、Major 赛程、地图池、武器价格等必须标注 `as_of`（`YYYY-MM-DD`）与 `sources` / `review_sources`，严禁将自称营销数字或未核实内容写成确定事实。
- **信源优先级**：发生冲突时，以 Valve 官方（`counter-strike.net`、`blog.counter-strike.net`、`help.steampowered.com`、VRS 官方 GitHub）与完美世界官方公告为最高基准。

## 4. 工作区 Skills（按场景按需激活）
- `cs2-kb-article`（`.agents/skills/cs2-kb-article/SKILL.md`）：新增或修订 `content/` 场景文章、`content/glossary.yaml` 术语及 `data/facts.yaml` 时效事实。
- `cs2-kb-resource-review`（`.agents/skills/cs2-kb-resource-review/SKILL.md`）：新增、去重、纠错、联网复核资源条目并维护 `data/overrides.yaml`。
- `cs2-kb-data-sync`（`.agents/skills/cs2-kb-data-sync/SKILL.md`）：维护或新增 `data/*.yaml` / `data/vrs.json` 结构化数据集并接入 `scripts/build.py` 或同步脚本。
- `cs2-kb-eval-and-release`（`.agents/skills/cs2-kb-eval-and-release/SKILL.md`）：扩充 `data/eval/questions.yaml`、运行双后端评测、排查未命中及发布前全量验收。
