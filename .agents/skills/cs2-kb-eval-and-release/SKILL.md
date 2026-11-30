---
name: cs2-kb-eval-and-release
description: >-
  Guides expanding data/eval/questions.yaml, running retrieval benchmarks across
  BGE and TF-IDF backends, diagnosing misses in build/retrieval_eval.json, and
  performing full pre-release verification. Use before finishing any major KB
  update or retrieval change.
---

# CS2 知识库评测与发布验收规范

## 1. 评测集规范（`data/eval/questions.yaml`）
每增补一个知识板块或重大功能，同步追加 8–15 道真实用户问题：
```yaml
- {q: "M4A4 和 M4A1-S 现在多少钱，有什么区别？", must: [M4A4, M4A1-S, "2,900", "20"], truth: "都是$2900；M4A4 30发，M4A1-S消音无弹道但20发"}
```
- `must`：答案所需关键词。普通题要求同一片段包含全部关键词。给真正需要联合查证的问题标注 `kind: multi`，此时允许前 k 个片段共同覆盖。边界题标注 `kind: boundary` 和 `evidence_pages`（语料中相对 Wiki 页路径列表），要求指定页的单个片段提供完整依据。**纯数字或含逗号数字必须加双引号**（如 `"800"`、`"2,900"`）。
- `truth`：标准答案要点，用于人工抽检生成质量。
- 题型应覆盖：事实查询、中英别名（如 `VIP` / `Window`）、横向对比、时效变动（如 2025/2026 更新）。

## 2. 发布前四步验收命令
在仓库根目录依次执行：

```powershell
# 1. 构建 Wiki 与语料，检查无资源引用告警
.venv/Scripts/python scripts/build.py
Get-Content build/build_report.md -Encoding utf8

# 2. 严格构建静态站（确保导航、锚点、assets 完整）
.venv/Scripts/python -m mkdocs build --strict

# 3. 跑双后端检索评测（对比 BGE 与 TF-IDF 基线）
.venv/Scripts/python scripts/eval_retrieval.py 3 --backend both

# 4. 跑全量自动化测试
.venv/Scripts/python -m pytest
```

### 合格门槛（当前基线：2026-11-30）
- `build/build_report.md` 无任何 `⚠️` 告警。
- `mkdocs build --strict` 退出码 `0`。
- `task_coverable == question_count`，即每题按其类型在语料中有足够依据。历史指标 `coverable` 只计单片段，联合查证题可出现单片段缺失。
- 中文 BGE Hit@3 不低于基线（当前 **66/70 = 94.3%**，MRR@3 **0.8667**）；字符 bigram TF-IDF 不低于 **64/70 = 91.4%**。
- `pytest` 全量通过。

## 3. 未命中诊断流程
查看 `build/retrieval_eval.json` 中 `first_hit_rank: null` 的题目，按原因分流处理：
1. **`task_coverable: false`**：按题型检查。先确认边界题的证据页和联合题在 k 条内能覆盖的关键词。对普通题，`coverable: false` 表示没有任何单个切片同时包含所有 `must` 关键词。
   - 若知识确实缺失 → 回到 `cs2-kb-article` 或 `cs2-kb-data-sync` 补齐事实。
   - 若信息分散在两条独立切片（如 A 道具与 B 道具分开存储），则在对应文章的对比小节中显式并列双方数值，保持单一切片可回答对比问题。
2. **`coverable: true` 但未进 Top-3**：
   - 检查文章小节标题与首句是否包含用户常用问法/中文俗称；在 `content/` 对应小节补充自然语言表述，或优化 `scripts/retrieval.py` 的检索/融合策略（如引入混合检索 RRF）。
3. **禁止为了刷高评测分数而删除合理难题或盲目放宽 `must`**，改动评测集必须有明确事实依据。
