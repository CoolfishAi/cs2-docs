---
name: cs2-kb-data-sync
description: >-
  Guides maintaining structured datasets under data/ (weapons.yaml, maps.yaml,
  updates.yaml, vrs.json, or new datasets) and wiring them into scripts/build.py
  and automated sync scripts. Use when adding structured reference tables,
  creating data sync pipelines, or updating VRS rankings.
---

# CS2 结构化主数据与自动同步规范

## 1. 双输出架构要求
本项目的每份结构化数据（`data/*.yaml` 或 `data/*.json`）都服务于两种输出，接入 `scripts/build.py` 时缺一不可：

1. **Wiki 参考页（`build/wiki/reference/<name>.md`）**
   - 用清晰 Markdown 表格或分节展示全量数据，顶部注明 `as_of` 与数据口径说明。
   - **必须加 HTML 锚点或标题锚点**：表格行第一列使用 `<span id='{anchor_id(id)}'>...</span>`，或二级标题使用 `{ #anchor }`，并在 `scripts/build.py` 顶部的 `REF_PAGES` 字典中注册 `ctype -> "reference/<name>.md"`，使语义检索命中后能直接跳转到网页精确位置。
   - 新增参考页后必须在 `mkdocs.yml` 的 `nav:` 中注册。

2. **RAG 语料块（`build/corpus.jsonl`）**
   - **禁止直接把大块纯 Markdown 表格整张扔进 RAG**：必须拆成单条自包含的中文自然句片段（例如每把武器 1 条、每张地图 1 条、每条更新里程碑 1 条、每支队伍 1 条）。
   - 每条语料通过 `add(cid, ctype, title, text, meta)` 写入，文本内需自带前缀主题（如 `【武器数据 / ...】`）与 `as_of` 日期，`meta` 保留结构化过滤字段。

## 2. 外部数据源同步脚本规范（以 `scripts/update_vrs.py` 为标杆）
- **固定来源与可审计**：记录精确的官方源提交或接口 URL、发布日期 `as_of`，不要静默覆盖历史失败状态。
- **幂等性**：多次运行无上游变化时不应产生无意义 diff，便于 GitHub Actions 自动提交。
- **HTML/文本转义**：写入 Markdown 表格前使用 `esc()` 与 `html.escape()` 处理 `|`、换行和尖括号（如战队名/选手 ID 中的特殊字符）。
- **强制配套单元测试**：在 `tests/test_<script>.py` 编写离线解析与边界情况测试（可使用 mock 或固定样本），不依赖实时外网即可通过 CI。

## 3. VRS 榜单日常同步步骤
```powershell
.venv/Scripts/python scripts/update_vrs.py
.venv/Scripts/python -m pytest tests/test_update_vrs.py
.venv/Scripts/python scripts/build.py
.venv/Scripts/python -m mkdocs build --strict
```

## 4. 校验清单
- 新建的 YAML 文件中所有含逗号、冒号的字符串值已正确加引号（运行 `yaml.safe_load` 检查）。
- `build/corpus.jsonl` 中新增 `type` 计数符合预期，且每条 `meta.path` 均指向真实存在的 Wiki 页面与锚点。
- `mkdocs build --strict` 退出码为 `0`。
