---
name: cs2-kb-article
description: >-
  Guides authoring and updating CS2 knowledge base articles under content/,
  glossary entries in content/glossary.yaml, and time-sensitive facts in
  data/facts.yaml. Use whenever adding, editing, or refactoring scenario
  guides, glossary definitions, or fact entries.
---

# CS2 知识库文章、术语与事实编写规范

## 1. 场景文章（`content/<scenario>/<NN>-<slug>.md`）

### 必填 YAML Frontmatter
```yaml
---
id: kb-<scenario>-NNN        # 全局唯一，如 kb-gameplay-003
title: 页面标题
scenario: gameplay           # newbie | gameplay | trading | esports | history
tags: [标签1, 标签2]
as_of: 2026-11-30            # YYYY-MM-DD
confidence: medium           # official | high | medium | low
volatility: medium           # low | medium | high
sources: [res-counter-strike-net]
related_resources: [res-counter-strike-net]
disclaimer: 可选；交易/市场类文章建议填写免责声明
---
```

### 硬性约束
1. **资源引用校验**：`related_resources`（以及建议 `sources`）中的每个 `res-*` ID 必须存在于 `data/resources.yaml`；否则 `scripts/build.py` 会在 `build/build_report.md` 写入 `⚠️` 告警。
2. **RAG 切片与锚点规则**：
   - `scripts/build.py` 按二级标题 `## ` 切分语料块，并自动生成 `#section-1`、`#section-2`… 锚点。
   - 正文长度 **小于 30 个字符** 的小节会被跳过，不要写空节或纯过渡句小节。
   - **每个小节必须自包含**：少用「它/上面/后者」等跨节指代；如果是横向对比（例如 `M4A4 vs M4A1-S` 或 `CT 燃烧弹 vs T 燃烧瓶`），尽量在同一 `## ` 小节内同时写明双方关键数字，避免回答对比型问题时只命中半边。
3. **正文结构建议**：
   - 首段给出核验口径与适用范围提示。
   - 主体采用清晰的表格 + 要点列表。
   - 末尾保留 `## 常见问题`（2–4 条高频 Q&A，直接提升检索问答命中率）。
4. **注册导航**：新建文章后必须在根目录 `mkdocs.yml` 的 `nav:` 对应分组下登记路径，否则 `mkdocs build --strict` 会报警告或导致页面无法从侧边栏访问。

## 2. 术语表（`content/glossary.yaml`）
- 格式：`- {term: ..., en: ..., zh: ..., def: ..., scenario: ...}`
- **YAML 避坑**：由于采用单行流式映射 `{...}`，当 `def`（或其他字段）内出现英文逗号（如 `$1,000`）或英文冒号 `: ` 时，**必须用双引号包裹该字段**（例如 `def: "半甲 $650；全甲 $1,000..."`），否则 YAML 解析会截断或报错。
- 避免重复录入已有 `term`，每条定义需包含中英文名称与核心数值/机制，独立成段即可回答「XX 是什么」。

## 3. 时效性事实（`data/facts.yaml`）
- 用于沉淀高频、易变、需要跨文章统一引用的关键结论（如费率、图池轮换、Major 赛果、重大补丁机制）。
- 必填字段：`id`（`fact-<slug>`）、`topic`、`statement`、`sources`、`as_of`、`refresh`（如 `每日`/`每周`/`每月`/`每个赛季`/`随版本`）。

## 4. 验证步骤
依次执行以下命令并确认全部通过：
```powershell
.venv/Scripts/python scripts/build.py
Get-Content build/build_report.md -Encoding utf8   # 确认无任何 ⚠️ 告警
.venv/Scripts/python -m mkdocs build --strict
```
