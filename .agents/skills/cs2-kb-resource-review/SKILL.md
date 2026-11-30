---
name: cs2-kb-resource-review
description: >-
  Guides adding, deduplicating, verifying, and correcting third-party CS2
  websites, marketplaces, tools, and APIs via data/overrides.yaml and
  scripts/merge_resources.py. Use whenever reviewing needs_review/conflict
  entries, updating platform fees, or checking link status.
---

# CS2 知识库资源核验与 Overrides 维护规范

## 核心禁令
- **严禁直接手改 `data/resources.yaml` 或 `data/resources.csv`**。这两份文件由 `scripts/merge_resources.py` 从 `docs/glm/` 合并并叠加 `data/overrides.yaml` 生成。
- 一切人工或联网修正必须写入 `data/overrides.yaml`。

## 1. `data/overrides.yaml` 写法
支持三个顶层键：`patch`（按资源 `id` 局部分段覆盖）、`add`（新增完整资源字典列表）、`remove`（按 `id` 删除重复/废弃条目）。

```yaml
patch:
  res-example-com:
    review: verified          # verified | needs_review | conflict
    as_of: '2026-11-30'
    link_status: 已核验·官网可访问
    key_params: "写明可量化口径、生效时间与边界，不写入无根据的营销自称"
    verified_note: "写明核验范围、结论；若保留 needs_review 需写清未决原因"
    review_sources:
      - https://example.com/official-faq
```

### 字段与分类约定
- **10 大 `taxonomy` 枚举**：`official`、`esports`、`market`、`pricing`、`risky`、`match`、`learn`、`analytics`、`dev`、`community`。
- **一资源只归一个主 `taxonomy`**：按主要用途归类，补充属性放 `tags`（列表）；同一站点多个别名合并至 `aliases` 并通过 `remove` 去重。
- **复核证据链**：只要更改 `review` 状态或核心费率/规则，必须同步填写 `as_of`、`verified_note` 与 `review_sources`（一手官方 URL）。`scripts/build.py` 会自动将有 `review_sources` 的条目渲染到资源页底部的「复核记录」中。

## 2. 高风险类别（`risky`）强制红线
涵盖开箱类、第三方充值类、商人自动化工具：
1. **禁止推荐**：只写客观产品形态与事实，禁止出现「推荐/划算/首选/靠谱」等引导词或引流跳转。
2. **开箱类强制标注**：风险字段必须包含「监管灰色地带、未成年人不可参与；非 Valve 官方玩法，饰品价值与退款无官方保障；不构成使用推荐」。
3. **上号型代开/代购**：必须额外注明「需提供 Steam 账号密码与令牌，账号风险极高」。
4. **未证实业务口径**：第三方评测或站点自称的用户量、库存量、好评率不得当作客观事实写入，需标明口径来源或删去。

## 3. 链接巡检注意
- 运行 `.venv/Scripts/python scripts/check_links.py` 生成 `data/link_report.csv`。
- 状态为 `blocked`（HTTP 401/403/429/503）通常为 Cloudflare 或站点反爬拦截，**不等同于死链**，需在浏览器或搜索结果中二次确认后再写 `link_status`。
- 历史关闭或停运的站点（如确认已下线）若仍具百科/防骗参考价值，可保留为历史记录并在 `tagline`/`verified_note` 中明确注明「历史记录/已停止服务」。

## 4. 验证流程
```powershell
.venv/Scripts/python scripts/merge_resources.py
.venv/Scripts/python scripts/check_links.py
.venv/Scripts/python scripts/build.py
.venv/Scripts/python -m mkdocs build --strict
```
检查 `build/wiki/resources/*.md` 的表格与「复核记录」渲染正常，且 `mkdocs build --strict` 零错误。
