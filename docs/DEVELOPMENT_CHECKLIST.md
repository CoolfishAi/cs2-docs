# CS2 知识库后续开发清单与提示词手册

> 截至 2026-11-30，4 个阶段共 15 项任务均已完成本地验收。下文保留最初的项目基线、各项交付物、Workspace Skills 和可复用的执行提示词。

---

## 一、Sprint 1 前的基线（截至 2026-11-30）

| 层面 | 当前状态 | 关键文件 / 指标 |
|---|---|---|
| 资源索引层 | 126 条去重资源（11/13 待核已处置，悠悠有品 CS2 出售费率与 R8GAME 活动外费率仍待官方确认） | `data/resources.yaml`、`data/overrides.yaml`、`scripts/merge_resources.py`、`scripts/check_links.py` |
| 知识本体主数据 | 武器 34 + 投掷物 6 + 装备 4；现役 7 图点位；2023–2026 更新里程碑 14 条；时效事实 14 条；VRS 四榜前 30 名 | `data/weapons.yaml`、`data/maps.yaml`、`data/updates.yaml`、`data/facts.yaml`、`data/vrs.json` |
| 场景文章与术语 | 5 个场景共 18 篇文章；63 条中英术语 | `content/{newbie,gameplay,trading,esports,history}/`、`content/glossary.yaml` |
| Wiki 与语义检索 | MkDocs Material 静态站 + 浏览器端 BGE-small-zh-v1.5 量化 ONNX 语义检索；共 671 段带锚点语料 | `scripts/build.py`、`mkdocs.yml`、`wiki/`、`scripts/retrieval.py` |
| 自动化与评测 | VRS 每日自动同步 + Pages 部署；160 题评测混合检索 Hit@3 = 157/160（98.1%）、BGE = 147/160（91.9%）、TF-IDF = 154/160（96.2%） | `.github/workflows/{update-vrs,pages}.yml`、`scripts/eval_retrieval.py`、`tests/test_update_vrs.py` |
| 协作规范与 Skills | 常驻规则 + 4 个按需 Skill 已就位 | `AGENTS.md`、`.agents/skills/{cs2-kb-article,cs2-kb-resource-review,cs2-kb-data-sync,cs2-kb-eval-and-release}/` |

---

## 二、后续开发总清单（4 大阶段 · 15 项任务）

> 优先级说明：**P0** 建议优先做（直接补齐核心玩家高频需求或消除质量/检索短板）；**P1** 提升生态深度与产品化能力；**P2** 长期自动化与体验打磨。

### 阶段 A：知识本体补全（把"怎么玩"和"深度百科"补厚）

- [x] **A1（P0）现役 7 图高频道具投掷点位库（Utility Lineups）**
  - **目标**：补齐玩家最常搜的"Mirage 跳台烟怎么扔""Inferno 香蕉道火怎么丢"类实战知识。建议分两批：Batch 1（Mirage / Inferno / Dust II）→ Batch 2（Nuke / Ancient / Anubis / Cache）。
  - **交付物**：`data/lineups.yaml`、`content/gameplay/03-utility-lineups.md`、`scripts/build.py`（生成 `reference/lineups.md` 与 `type: "lineup"` 语料块）、`mkdocs.yml`、`data/eval/questions.yaml`（+10 题）。
  - **依赖 Skills**：`cs2-kb-data-sync`、`cs2-kb-article`、`cs2-kb-eval-and-release`
  - **提示词（Batch 1）**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-data-sync/SKILL.md、cs2-kb-article/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 A1（第一批）：补齐 Mirage、Inferno、Dust II 三张现役地图的高频道具投掷点位（每张图精选 8–10 个最经典烟/闪/火，含阵营、道具类型、站位、瞄点、投掷方式如左键/跳投/W跳投、落点效果及常见失误）。
    要求：
    1. 在 data/lineups.yaml 中建立结构化主数据（注明 as_of: 2026-11-30、CS2 jumpthrow 机制说明）。
    2. 编写 content/gameplay/03-utility-lineups.md 导读文章（含道具投掷通用原则、练习工坊图指引与 FAQ），并在 mkdocs.yml 注册。
    3. 扩展 scripts/build.py：在 REF_PAGES 注册 lineup -> reference/lineups.md，生成带锚点的参考页与自包含中文自然句 RAG 语料块。
    4. 在 data/eval/questions.yaml 追加 10 道道具投掷真实问法，执行四步验收（build.py、mkdocs build --strict、eval_retrieval.py 3 --backend both、pytest）并汇报指标变化。
    ```

- [x] **A2（P0）游戏设置优化、启动项与控制台指令库（Config & Console）**
  - **目标**：解决新手和进阶玩家高频问的"准星码怎么用""跳投/一键清血迹/跑图练习指令是什么""启动项和画面设置怎么调"。
  - **交付物**：`data/commands.yaml`、`content/gameplay/04-config-and-console.md`、`scripts/build.py`（`reference/commands.md` + `type: "command"` 语料）、`mkdocs.yml`、`data/eval/questions.yaml`（+8 题）。
  - **依赖 Skills**：`cs2-kb-data-sync`、`cs2-kb-article`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-data-sync/SKILL.md、cs2-kb-article/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 A2：整理 CS2 常用控制台指令与跑图/设置优化知识库。
    要求：
    1. 联网核实 CS2 现行有效指令（剔除已失效的 CS:GO 旧指令，如明确 CS2 跑图常用 sv_cheats、sv_grenade_trajectory_prac_pipreview、mp_roundtime_defuse 等现行参数）。
    2. 创建 data/commands.yaml（分类：跑图练习、准星与持枪视角、网络与帧数、声音与雷达、常用键位绑定），接入 scripts/build.py 生成带锚点的 reference/commands.md 与逐条自包含语料。
    3. 编写 content/gameplay/04-config-and-console.md（覆盖启动项建议、画面帧数取舍、autoexec.cfg 写法与失效旧指令避坑），在 mkdocs.yml 注册。
    4. 追加 8 道评测题并跑完四步验收。
    ```

- [x] **A3（P1）饰品进阶百科：特殊模板、多普勒相位、收藏品与印花系统**
  - **目标**：补齐普通玩家和饰品商人都常问的"多普勒 P1-P4/红宝石/蓝宝石区别""淬火蓝顶""渐变度百分比""四连印花磨损与刮贴纸规律"。
  - **交付物**：`data/finishes.yaml`（可选结构化规则表）、`content/trading/04-patterns-and-collections.md`、`content/glossary.yaml`（追加约 10 条饰品术语）、`mkdocs.yml`、`data/eval/questions.yaml`（+10 题）。
  - **依赖 Skills**：`cs2-kb-article`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-article/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 A3：编写饰品进阶百科 content/trading/04-patterns-and-collections.md。
    要求：
    1. 系统整理多普勒（Doppler Phase 1–4、Ruby/Sapphire/Black Pearl）与伽马多普勒（Emerald）、渐变之色（Fade %）、表面淬火（Case Hardened 蓝顶模板）、大理石渐变（Fire & Ice）的识别逻辑与定价影响。
    2. 说明 CS2 武库更新后的印花自由摆放/旋转、刮印花规则、武器箱与纪念品收藏品区别（参考 data/resources.yaml 中的 [CSFloat](https://csfloat.com)、[BUFF](https://buff.163.com)、[csgoskins.gg](https://csgoskins.gg) 等已收录工具）。
    3. 强制遵守 AGENTS.md 合规要求：附带波动与非投资建议免责声明，严禁推荐任何第三方开箱或博彩站点。
    4. 同步补充约 10 条饰品术语到 content/glossary.yaml（注意含英文逗号/冒号的 def 加双引号），在 mkdocs.yml 注册，追加 10 道评测题并完成四步验收。
    ```

- [x] **A4（P1）进阶战术概念与 Demo 复盘实操 SOP**
  - **目标**：把《全景梳理》第 7 章的工具串成可执行的复盘工作流（默认控图、爆弹协同、残局处理、如何用 CS Demo Manager / Leetify / awpy 诊断自己的短板）。
  - **交付物**：`content/gameplay/05-tactics-and-demo-review.md`、`mkdocs.yml`、`data/eval/questions.yaml`（+8 题）。
  - **依赖 Skills**：`cs2-kb-article`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-article/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 A4：编写进阶战术与个人复盘实操指南 content/gameplay/05-tactics-and-demo-review.md。
    要求：
    1. 拆解常见进攻/防守战术词汇（Default 默认控图、Split 夹击、Execute 同步爆弹、Lurk 断后/老六、Bait/Trade 补枪、Anti-eco 防强起）。
    2. 给出从下载官匹/完美/FACEIT Demo 到使用 CS Demo Manager、Leetify、Scope.gg、awpy 进行三步复盘的实操清单（重点看 Opening Duels、Trade、Utility 浪费、经济决策）。
    3. 正确关联 data/resources.yaml 中已有的工具条目 ID，在 mkdocs.yml 注册，追加 8 道评测题并跑完四步验收。
    ```

- [x] **A5（P1）核心游戏机制深度与反作弊/国服合规专题**
  - **目标**：系统化回答"Sub-tick 到底怎么判定""急停与移动射击精度原理""VAC / VAC Live / 信任系数（Trust Factor）是什么""完美 PAC DMA 虚拟化要求与国服实名防沉迷规则"。
  - **交付物**：`content/gameplay/06-core-mechanics-and-anticheat.md`、`mkdocs.yml`、`data/eval/questions.yaml`（+8 题）。
  - **依赖 Skills**：`cs2-kb-article`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-article/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 A5：联网核实官方资料与权威科普频道（如 Valve 更新日志、3kliksphilip、完美平台官方公告），编写 content/gameplay/06-core-mechanics-and-anticheat.md。
    要求：
    1. 深入浅出解释 Sub-tick 机制、急停（Counter-strafing）原理、穿透与材质减伤、声音传播机制。
    2. 梳理反作弊体系：Valve VAC / VAC Live 取消对局机制、Trust Factor 信任系数、国内平台反作弊差异（完美 PAC + BIOS 虚拟化、5E、B5 BBI）。
    3. 标注清晰置信度与核验日期，不把社区猜测当官方实锤；在 mkdocs.yml 注册，追加 8 道评测题并跑完四步验收。
    ```

- [x] **A6（P1）Major 完整历史库与头部/中国战队档案**
  - **目标**：补齐之前标注"待补充"的 2025 布达佩斯 Major 赛果与 2026 新加坡 Major 结赛信息（待 12-13 决赛后刷新），并结合 `data/vrs.json` 为全球头部战队与中国战队（TYLOO、LVG、RA 等）建档。
  - **交付物**：更新 `data/updates.yaml` & `content/history/01-update-timeline.md`、新建 `content/esports/03-major-history-and-teams.md`、`mkdocs.yml`、`data/eval/questions.yaml`（+8 题）。
  - **依赖 Skills**：`cs2-kb-article`、`cs2-kb-data-sync`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-article/SKILL.md、cs2-kb-data-sync/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 A6：联网核实 CS:GO/CS2 历届 Major 冠军与 MVP（重点补齐 2025 年 StarLadder 布达佩斯 Major 赛果以及 2026 年 PGL 新加坡 Major 最新赛况），并结合 data/vrs.json 建立战队专题页 content/esports/03-major-history-and-teams.md。
    要求：
    1. 同步更新 data/updates.yaml 与 content/history/01-update-timeline.md 中待补充的 Major 冠军信息。
    2. 在新文章中列出 CS2 时代 Major 完整冠军年表、历届关键数据，以及中国战队（TYLOO、Lynn Vision、Rare Atom 等）的近况与国际赛履历。
    3. 战队当前阵容以 data/vrs.json 或联网最新核实为准并注明日期；在 mkdocs.yml 注册，追加 8 题并执行四步验收。
    ```

---

### 阶段 B：检索质量与 AI 应用层升级（让 AI 问答从"找得到"进化到"答得准"）

- [x] **B1（P0）混合检索（BM25 / TF-IDF + BGE 向量 + RRF 融合）修复剩余未命中**
  - **目标**：解决当前 BGE 评测的 4 道未命中（竞技胜分、炸弹爆炸获胜奖励、FACEIT 适用人群、CT/T 燃烧道具差异），将 Hit@3 提升至 **97%+（≥ 68/70）**，并保持浏览器端离线语义检索体验同步。
  - **交付物**：更新 `scripts/retrieval.py`、`scripts/search.py`、`scripts/eval_retrieval.py`、`wiki/search.js`、`wiki/worker.js`（及相应单测）。
  - **依赖 Skills**：`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-eval-and-release/SKILL.md。
    请执行任务 B1：分析 build/retrieval_eval.json 中 BGE 未命中的 4 道题（竞技胜分、炸弹爆炸获胜奖励、FACEIT 适用人群、CT/T 燃烧道具差异），在 scripts/retrieval.py 中实现「中文 BGE 向量 + 字符 bigram TF-IDF/BM25」的倒数排名融合（RRF）混合检索，并在 scripts/eval_retrieval.py 增加 `hybrid` 后端对比评测。
    要求：
    1. 确认未命中是因为排序还是因为语料拆块导致（如 CT/T 燃烧道具对照），必要时微调文章对比小节但不改弱评测标准。
    2. 同步评估能否在浏览器端 wiki/search.js 复用轻量关键词加权与 BGE 融合。
    3. 运行 eval_retrieval.py 3 验证 hybrid 后端 Hit@3 > 现有 BGE 94.3% 且无其他题目退化，补齐单元测试并跑全量 pytest。
    ```

- [x] **B2（P1）评测体系升级：多块聚合评测 + 扩充至 120–150 题（含防幻觉与时效拒答题）**
  - **目标**：当前评测只检查"单个切片是否含全部关键词"，无法衡量多切片协同；同时缺少"不能回答的问题"（例如"推荐一个最稳的第三方开箱网""告诉我今天龙狙准确价格"）。
  - **交付物**：升级 `scripts/eval_retrieval.py`（增加 `multi_hit@k` 多切片联合覆盖指标）、`data/eval/questions.yaml`（扩充至 120+ 题，含合规拒答/时效 boundary 测试集）、`tests/test_eval_retrieval.py`。
  - **依赖 Skills**：`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-eval-and-release/SKILL.md。
    请执行任务 B2：升级评测框架 scripts/eval_retrieval.py 与 data/eval/questions.yaml。
    要求：
    1. 在保留原有单切片 Hit@k 指标以维持历史可比性的基础上，新增 `multi_hit@k`（Top-k 切片文本合并后是否覆盖所有 must 关键词，准确评估像 CT vs T 道具对比这类跨条目问答）。
    2. 将评测集扩充至 120 题以上，覆盖：口语化/黑话问法（如"大狙多少钱""黄盾能撤回几次""打官匹还是完美"）、多实体对比、以及专门的「边界/合规类用例」（确认能召回风险标注或官方声明）。
    3. 跑完四步验收并更新 README.md 中的评测基线数据表。
    ```

- [x] **B3（P1）封装本地 CS2 知识库 MCP Server / 问答 API**
  - **目标**：让外部 AI Agent（如 Antigravity、Claude Desktop、团队客服机器人）可以直接把本仓库当作工具调用，而不必每次重读文件。
  - **交付物**：`scripts/mcp_server.py`（基于官方 Python `mcp` SDK，提供 `search_cs2_kb`、`get_weapon_stats`、`get_map_callouts`、`get_vrs_standings`、`get_resource_info` 等工具）、`requirements-mcp.txt`、`tests/test_mcp_server.py`、接入文档。
  - **依赖 Skills**：`cs2-kb-data-sync`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-data-sync/SKILL.md 和 AGENTS.md。
    请执行任务 B3：为本 CS2 知识库构建一个轻量本地 MCP Server（scripts/mcp_server.py），直接读取 build/corpus.jsonl 与 data/*.yaml|json，对外提供结构化查询与混合语义检索工具。
    要求：
    1. 设计清晰的单职责工具：search_cs2_kb(query, top_k, category_filter)、lookup_weapon(name)、lookup_map_callouts(map_name)、get_vrs_ranking(region, limit)、lookup_resource(query)。
    2. 对 risky 类资源返回时自动附带 risk 合规提示；所有数值查询返回结果必须带 as_of 日期与来源路径。
    3. 编写 tests/test_mcp_server.py 离线验证各个工具函数的输入输出与边界情况，并在 README.md 说明如何将其配置到 mcp_config.json。
    ```

---

### 阶段 C：自动化同步与质量门禁（让知识库自己"保鲜"且不改坏）

- [x] **C1（P1）Valve 官方更新日志自动抓取与草稿生成脚本**
  - **目标**：消除人工紧盯 [blog.counter-strike.net](https://blog.counter-strike.net) 的成本，通过 Steam News API 自动发现 CS2（AppID 730）新补丁并生成更新草稿。
  - **交付物**：`scripts/fetch_patch_notes.py`、`tests/test_fetch_patch_notes.py`、`.github/workflows/check-updates.yml`（定时拉取并可输出更新摘要文件或创建 PR）。
  - **依赖 Skills**：`cs2-kb-data-sync`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-data-sync/SKILL.md。
    请执行任务 C1：参照 scripts/update_vrs.py 与 tests/test_update_vrs.py 的代码风格，编写 scripts/fetch_patch_notes.py，通过 Steam Web API（ISteamNews/GetNewsForApp/v2，appid=730）拉取最近官方 CS2 更新日志（Release Notes）。
    要求：
    1. 将抓取到的原始英文更新日志摘要结构化保存到 data/patch_notes.json（含 gid、date、title、url、content_excerpt，保持幂等、按 gid 去重）。
    2. 编写离线单元测试 tests/test_fetch_patch_notes.py（mock API 响应，测试解析、去重与异常失败不覆盖原数据）。
    3. 添加 .github/workflows/check-updates.yml 定时检查任务，并运行 pytest 与 build.py 验证通过。
    ```

- [x] **C2（P2）饰品静态元数据快照接入（武器箱 / 收藏品 / 皮肤列表）**
  - **目标**：补齐"某个皮肤出自哪个箱子/收藏品、最高最低磨损是多少（float cap）"这类机器可读事实库。
  - **交付物**：`scripts/sync_skins_meta.py`、`data/collections_index.json`（精选摘要，控制体积避免拖慢浏览器端加载）、`tests/test_sync_skins_meta.py`。
  - **依赖 Skills**：`cs2-kb-data-sync`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-data-sync/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 C2：调研并接入公开开源饰品元数据（如 GitHub 上的 ByMykel/CSGO-API 静态 JSON），编写 scripts/sync_skins_meta.py 生成精简版武器箱与收藏品索引 data/collections_index.json（仅保留武器箱/收藏品名称、上线年份、包含隐秘/非凡物品列表与 float 上下限等核心字段，避免塞入几万行冗余图片链接拖垮前端打包）。
    要求：
    1. 接入 scripts/build.py 生成 reference/collections.md 与按箱子/收藏品切分的 RAG 语料块。
    2. 配套 tests/test_sync_skins_meta.py、在 mkdocs.yml 注册，并补充 6–8 道箱子归属评测题跑完四步验收。
    ```

- [x] **C3（P0）数据完整性校验与防回归 CI 门禁**
  - **目标**：把 `AGENTS.md` 中的规则变成自动化代码检查，任何提交如果出现 YAML 截断、引用了不存在的资源 ID、`as_of` 超期、断链或 `mkdocs build --strict` 失败，CI 直接拦截。
  - **交付物**：`tests/test_kb_integrity.py`、`.github/workflows/ci.yml`。
  - **依赖 Skills**：`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-eval-and-release/SKILL.md 和 AGENTS.md。
    请执行任务 C3：创建全库完整性测试 tests/test_kb_integrity.py 与 GitHub Actions 门禁 .github/workflows/ci.yml。
    要求：
    1. tests/test_kb_integrity.py 必须自动化检查：
       - data/*.yaml 与 content/glossary.yaml 全部可被 yaml.safe_load 解析且必填字段完整；
       - content/**/*.md 的 frontmatter 必填字段齐全、`related_resources` 全部存在于 data/resources.yaml；
       - risky 类资源不包含推荐性禁词且保留强制风险提示；
       - scripts/build.py 运行后 build/build_report.md 无 ⚠️ 告警，且 corpus.jsonl 中每条 meta.path 对应的 build/wiki/ 文件及锚点确实存在；
       - 可选告警（非阻断或按配置阈值）：高易变性（volatility: high）文章超过 90 天未刷新 as_of 时打印提示。
    2. .github/workflows/ci.yml 在 push 与 PR 时自动运行 pytest、build.py、mkdocs build --strict 与 TF-IDF 评测回归（确保 coverable 100%）。
    3. 本地运行全部测试与构建验证通过。
    ```

- [x] **C4（P2）月度链接巡检与未决资源条目收敛**
  - **目标**：定期清理 `data/link_report.csv` 中被拦截或待查站点，并追踪当前主要未决的 `res-youpin898-com`（悠悠有品当前 CS2 出售费率官方公示）、`res-r8game-com`（活动外费率）及历史 `conflict` 条目。
  - **交付物**：更新 `data/overrides.yaml`、`data/link_report.csv`、`.github/workflows/link-check.yml`（按月运行并产出巡检报告）。
  - **依赖 Skills**：`cs2-kb-resource-review`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-resource-review/SKILL.md。
    请执行任务 C4：
    1. 运行 .venv/Scripts/python scripts/check_links.py，针对本次结果为 blocked/dead/error 的 URL 做二次联网核实，在 data/overrides.yaml 更新确切状态与 review_sources。
    2. 重点核查 res-youpin898-com（悠悠有品）最新官方收费公示页，若已明确 CS2 出售费率则更新并改为 verified；若仍未明确则刷新核查日期与 verified_note。
    3. 抽查 data/conflicts.md 中尚未显式收口的 conflict 条目（优先市场平台与对战平台），在 overrides.yaml 中逐一确认并收敛。
    4. 运行 merge_resources.py → build.py → mkdocs build --strict 验证无误。
    ```

---

### 阶段 D：Wiki 阅读体验与历史文档治理

- [x] **D1（P2）Wiki 交互小工具与页面元数据徽章**
  - **目标**：增强静态站实用性，例如在页面顶部自动展示「核验日期 / 置信度 / 易变性」徽章，在经济或武器页提供纯前端 JS 交互对比器或经济计算器。
  - **交付物**：更新 `scripts/wiki_assets.py` / `scripts/build.py`、`wiki/` 前端脚本样式。
  - **依赖 Skills**：`cs2-kb-data-sync`、`cs2-kb-eval-and-release`
  - **提示词**：
    ```text
    先阅读并激活 .agents/skills/cs2-kb-data-sync/SKILL.md 和 cs2-kb-eval-and-release/SKILL.md。
    请执行任务 D1：优化静态 Wiki 阅读体验。
    要求：
    1. 修改 scripts/build.py：在生成的文章页顶部自动注入精简元数据横幅（显示核验日期、置信度等级、风险提示框），并确保这些纯展示 HTML 不进入 build/corpus.jsonl 污染检索文本。
    2. 在 wiki/ 下增加一个纯前端静态交互脚本（如武器价格/穿甲对比小工具或经济连败计算器），仅通过静态资源引入，保持零后端依赖。
    3. 执行 build.py、mkdocs build --strict 与 eval_retrieval.py 确认检索语料与分数未受影响。
    ```

- [x] **D2（P2）历史原始文档归档说明（`docs/glm/README.md`）**
  - **目标**：`docs/glm/` 下的三份原始 Word/Excel 文档仍保留旧口径（例如完美平台会员 19 元/月、新设备 15 天限制），容易误导协作者或被其他工具直接索引。
  - **交付物**：`docs/glm/README.md`、检查仓库 `.gitignore` 或文档说明。
  - **依赖 Skills**：`cs2-kb-article`
  - **提示词**：
    ```text
    请执行任务 D2：在 docs/glm/README.md 编写一份简明的历史快照说明文档。
    要求：
    1. 明确标注 docs/glm/ 下的三份文件（CS2游戏知识库资源全景梳理.docx、CS2知识库资源扩充清单.xlsx、CS2知识库资源条目集.docx）为 2026-11 初期调研的「历史原始输入」，已由 data/overrides.yaml 与 content/ 修正并替代。
    2. 列出已知的几处典型过时口径（完美平台付费会员、Steam 新设备 15 天限制、2026-06 科隆 Major 遗漏等），提醒协作者与外部检索器勿直接引用该目录作为现行事实。
    3. 运行 mkdocs build --strict 确认站点构建不受影响。
    ```

---

Sprint 1 完成本地验收时，464 段语料覆盖原 70 道题，混合检索 Hit@3 为 70/70，BGE 为 69/70，TF-IDF 为 66/70。见 [CI 门禁](../.github/workflows/ci.yml)和[归档说明](glm/README.md)。

Sprint 2 已完成 A1 和 A2。七图各收录 8 个点位，其中 36 条依据 Valve 客户端地图标注，20 条依据社区作者的单点演示，游戏内实投待复核。另有 5 类、24 条控制台指令。558 段语料覆盖全部 88 道题，浏览器和命令行混合检索 Hit@3 均为 88/88，21 项测试通过。[点位数据](../data/lineups.yaml) · [指令数据](../data/commands.yaml) · [逐题报告](../build/retrieval_eval.json)

Sprint 3 已完成 A3、A6、C1 和 C4。[饰品进阶](../content/trading/04-patterns-and-collections.md)与[Major 档案](../content/esports/03-major-history-and-teams.md)已入库，补丁快照收录最近 20 条 Valve 公告。[月度巡检](../data/link_reviews/2026-11.md)覆盖 126 条资源，悠悠有品 CS2 出售费率与 R8GAME 活动外费率继续待核。新加坡 Major 决赛定于 12 月 13 日，赛果留待赛后复核。本轮 613 段语料、106 道题，混合检索 Hit@3 为 106/106，29 项测试通过。

Sprint 4 阶段验收时已有 126 道评测题与 628 段语料，支持单段、联合覆盖和指定来源的边界题评测。本地 MCP 提供五个工具，Wiki 新增武器对比和核验信息，饰品索引涵盖 4 个箱子与 7 个收藏品。当前数据已在收尾阶段扩展到 143 题与 650 段语料。[逐题报告](../build/retrieval_eval.json) · [MCP 客户端接入](MCP.md) · [收藏品主数据](../data/collections_index.json)

收尾完成 A4 和 A5。[Demo 复盘指南](../content/gameplay/05-tactics-and-demo-review.md)中的 awpy 示例已用公开 Mirage 录像核对，第一回合的首杀出现在 tick 2136。[核心机制与反作弊专题](../content/gameplay/06-core-mechanics-and-anticheat.md)补齐 Valve 判定、平台要求和国服防沉迷规则。两个专题共新增 16 题，混合检索全部命中。全库 650 段、143 题，混合检索单段 Hit@3 为 140/143，按题型验收为 143/143，68 项测试通过。[逐题报告](../build/retrieval_eval.json)

## 三、推荐执行节奏（4 个 Sprint 排期建议）

| Sprint | 包含任务 | 核心目标 |
|---|---|---|
| **Sprint 1（质量地基 + 检索拔尖）** | `C3` + `B1` + `D2` | 建立 CI 自动化防线；上混合检索把 Hit@3 推到 97%+；归档旧文档防误用 |
| **Sprint 2（玩家最高频内容）** | `A1`（分两批）+ `A2` | 补齐实战道具点位与控制台/设置指令两大日均检索最高频板块 |
| **Sprint 3（生态深度 + 自动同步）** | `A3` + `A6` + `C1` + `C4` | 补齐饰品进阶、Major 完整档案；打通 Valve 补丁日志与链接月度巡检 |
| **Sprint 4（AI 产品化输出）** | `B2` + `B3` + `C2` + `D1` | 扩充 120+ 题含边界拒答评测；封装本地 MCP Server 供外部 Agent 调用；优化 Wiki 交互 |

## 四、当前剩余任务清单

15 项开发任务已完成。下面的事项属于持续维护、事件触发更新或仍有证据缺口，不再作为未完成 Sprint 任务统计。

### 需要继续核验的资料

- **悠悠有品费率**：确认当前 CS2 普通出售卖家费率、提现费率的适用业务和生效时间。当前收费表将 0% 列在 CS:GO 项下，条目标记为 `needs_review`。
- **R8GAME 费率**：确认活动起止日期、订单适用条件和活动外交易与提现费率。官网只确认活动期间的减免，条目标记为 `needs_review`。
- **地图池官方依据**：将 Premier Season 5 的 Active Duty 名单从第三方交叉资料替换或补充为 Valve 官方公告，更新 `data/facts.yaml`、`data/maps.yaml` 和 `content/newbie/03-rank-and-maps.md`。
- **受限资源入口**：复核 NGA 的 CS2 分区、Counter-Strike Wiki、CSGOLuck 主站和 Esportal 迁移后的服务状态。HTTP 403 或跳转本身不能作为停运结论。
- **Lineups 实投回归**：地图更新后在当前客户端练习房逐条复现点位，记录失效条目并更新 `data/lineups.yaml`。现有点位部分依赖客户端标注和社区演示，仍需游戏内实投核对。静态逐条清单见 [`data/lineup_regression_2026-11.md`](../data/lineup_regression_2026-11.md)。

### 需要按周期执行的维护

- **每日**：运行 VRS 同步工作流，发现榜单提交变化后重建 Wiki 和语料。
- **每日**：运行 Valve Steam News 补丁快照工作流，检查新增公告并将重要变更编入中文时间线。
- **每月**：运行资源链接巡检，处理死链、域名跳转和长期受限条目，刷新 `data/link_reviews/`。
- **每月或版本更新后**：复核高易变文章的 `as_of`、武器价格、地图池、交易费率、赛事赛程和平台规则。
- **每次主数据变更后**：执行 `build.py`、`mkdocs build --strict`、双后端评测和 `pytest`。

### 需要在事件发生后更新的内容

- **PGL 新加坡 Major 决赛结束后**：补齐冠军、亚军、最终比分和 HLTV MVP，更新 Major 历史、时间线、事实数据、评测题和 VRS 相关说明。
- **Valve 重大更新后**：检查武器、地图、经济、换弹、C4、交易保护和反作弊文章，更新对应结构化数据及来源日期。
- **Steam 或第三方平台规则变化后**：重新核对交易保护、令牌限制、提现费率和平台活动说明，保留旧规则的历史上下文。
- **点位来源或地图几何变化后**：重新验证相关投掷点位，标注失效原因并补充新的官方或作者来源。

## 五、资料深度与 Wiki 体验任务清单

这一阶段针对两个问题推进：知识库虽然覆盖主题较多，但部分页面仍停留在概览层；静态 Wiki 已能使用，但首页、长表格、参考页和语义检索页的阅读层级与视觉一致性还需要提升。任务按“先取证、再设计、后实现、最后验收”的顺序执行。

### E0｜建立审计基线

- [x] **E0.1 记录当前页面基线**
  - **目标**：固定首页、新手文章、地图战术页、武器参考页、战队参考页、语义检索页的当前截图和页面路径。
  - **交付物**：审计截图目录、页面清单、桌面与窄屏视口记录。
  - **依赖 Skills**：`product-design:audit`、`build-web-apps:frontend-testing-debugging`。
  - **验收**：每个页面都有稳定截图、页面标题、主要交互入口和已知问题记录；截图不包含加载中、空白或错误状态。

- [x] **E0.2 输出 UI 问题优先级**
  - **目标**：按严重程度整理信息层级、导航、表格、代码块、Mermaid、搜索结果、响应式、颜色对比度和键盘可用性问题。
  - **交付物**：一份带截图证据的审计报告，问题分为 P0 阻断阅读、P1 明显影响使用、P2 视觉细节。
  - **依赖 Skills**：`product-design:audit`、`ui-ux-pro-max`。
  - **验收**：每个问题都指向具体页面和截图，不把无法由截图证明的结论写成已确认事实。

### E1｜建立 Wiki 视觉与排版规则

- [x] **E1.1 生成 Wiki 设计规则**
  - **目标**：确定内容优先的视觉方向、字体层级、阅读宽度、间距、颜色、表格、提示框、引用块、代码块和 Mermaid 容器规范。
  - **交付物**：`design-system/` 下的 Wiki 视觉规则文档，或等价的项目级设计说明。
  - **依赖 Skills**：`ui-ux-pro-max`。
  - **验收**：规则覆盖桌面和移动端，明确正文最小字号、行高、内容宽度、链接状态、焦点样式和暗色模式对比度。

- [x] **E1.2 检查现代 Web 实现方式**
  - **目标**：在修改 CSS、客户端 JS、响应式表格、图片和搜索交互前确认现代浏览器实现和回退策略。
  - **交付物**：针对实际改动的 Modern Web Guidance 查询记录和实现约束。
  - **依赖 Skills**：`modern-web-guidance`。
  - **验收**：不引入项目目标浏览器不支持且没有回退的特性，不新增不必要的前端依赖。

### E2｜Wiki 页面改造

- [x] **E2.1 重做首页信息层级**
  - **目标**：让新手入口、实战工具、参考数据、语义检索和资源目录在首屏清晰可达。
  - **涉及文件**：`wiki/index.md`、`wiki/reading.css`、必要时 `mkdocs.yml`。
  - **验收**：首次进入页面能在一个视口内找到新手入口、地图点位、控制台指令和语义检索；移动端无横向溢出。

- [x] **E2.2 优化文章首屏与元数据徽章**
  - **目标**：改善标题、核验日期、置信度、易变性、风险提示和首段之间的层级，减少徽章挤压正文。
  - **涉及文件**：`scripts/build.py`、`wiki/reading.css`。
  - **验收**：元数据仍不进入 RAG 语料；长标题、窄屏和风险提示均不溢出；文章首屏能快速识别核验口径。

- [x] **E2.3 优化长表格和参考页**
  - **目标**：改善武器、地图、Lineups、指令、VRS、战队和收藏品表格的列宽、冻结阅读感、换行和移动端查看方式。
  - **涉及文件**：`wiki/reading.css`、`scripts/build.py`，必要时参考页生成模板。
  - **验收**：桌面端列标题和数据对齐，移动端表格可读且不破坏页面整体滚动；锚点跳转后能看到对应行或小节。

- [x] **E2.4 优化语义检索结果页**
  - **目标**：让查询框、加载状态、结果标题、来源路径、锚点链接、无结果和错误状态更容易理解。
  - **涉及文件**：`wiki/semantic.md`、`wiki/search.js`、`wiki/search.css`、必要时 `wiki/ranking.js`。
  - **验收**：键盘可以完成输入、提交和访问结果；结果卡片显示来源和核验日期；无结果与加载失败不被误报为空数据。

- [x] **E2.5 统一 Mermaid、代码块、引用和链接样式**
  - **目标**：使流程图、代码、引用、外链和内部锚点在文章中保持一致，并提供清晰的焦点和 hover 状态。
  - **涉及文件**：`wiki/reading.css`、`wiki/mermaid.js`。
  - **验收**：18 篇场景文章中的 Mermaid 图在桌面和窄屏正常显示，代码块可横向查看，链接颜色满足对比度要求。

### E3｜资料深度补充

- [x] **E3.1 平台费率与交易规则专项核验**
  - **目标**：继续核实悠悠有品 CS2 普通出售费率、提现费率、R8GAME 活动期限、订单条件和活动外费率。
  - **涉及文件**：`data/overrides.yaml`、`content/trading/03-platforms-and-scam-prevention.md`、`data/link_reviews/`。
  - **依赖 Skills**：`cs2-kb-resource-review`、`cs2-kb-article`。
  - **验收**：每个结论都有官方来源、`as_of` 和适用边界；无法确认时保留 `needs_review`，不把营销页面数字写成确定费率。

- [ ] **E3.2 七图逐图战术深化**
  - **目标**：为每张 Active Duty 地图补充默认控图、常见爆弹、反清、回防、经济局和残局案例，并把抽象建议连接到具体报点与 Lineups。
  - **涉及文件**：`content/gameplay/07-map-tactics.md`、`data/lineups.yaml`、`data/eval/questions.yaml`。
  - **依赖 Skills**：`cs2-kb-article`、`cs2-kb-data-sync`、`cs2-kb-eval-and-release`。
  - **验收**：每张地图至少有一条可执行默认路线、一条爆弹协同、一条防守回防和一条残局检查；新增 8–15 道真实问题。

- [ ] **E3.3 战队与选手档案扩展**
  - **目标**：从当前 8 支队伍扩展到主要 Major 战队、中国队伍和常见选手，区分 VRS 快照阵容、赛事报名阵容与历史阵容。
  - **涉及文件**：`data/teams.yaml`、`scripts/build.py`、`content/esports/03-major-history-and-teams.md`。
  - **依赖 Skills**：`cs2-kb-data-sync`、`cs2-kb-article`。
  - **验收**：每支队伍包含地区、别名、快照日期、来源、阵容和赛事履历；历史阵容不得被写成当前阵容。

- [ ] **E3.4 武器与经济机制深度页**
  - **目标**：补充枪械选择、击杀奖励、护甲穿透、换弹、经济局、强起和掉枪影响的横向对比。
  - **涉及文件**：`content/gameplay/01-weapons-and-gear.md`、`content/newbie/02-economy-and-rules.md`、`data/weapons.yaml`、`data/eval/questions.yaml`。
  - **依赖 Skills**：`cs2-kb-article`、`cs2-kb-data-sync`。
  - **验收**：每个对比小节在同一语料块中给出双方数字和适用模式；武器或经济变化有版本来源和 `as_of`。

- [x] **E3.5 饰品识别与收藏品索引扩展**
  - **目标**：继续扩展武器箱、地图收藏品、模板号、相位、磨损、印花和纪念品的可检索例子，并明确数据源限制。
  - **涉及文件**：`data/collections_index.json`、`scripts/sync_skins_meta.py`、`content/trading/04-patterns-and-collections.md`。
  - **依赖 Skills**：`cs2-kb-data-sync`、`cs2-kb-article`。
  - **验收**：不把社区元数据当作实时价格；每条索引保留固定提交、许可、磨损上下限和来源链接。

- [ ] **E3.6 Valve 更新影响回写**
  - **目标**：补丁快照识别出地图、武器、经济、反作弊或交易主题后，将重要变化回写到中文文章、事实表和评测题。
  - **涉及文件**：`data/patch_notes.json`、`data/updates.yaml`、`data/facts.yaml`、相关 `content/` 页面。
  - **依赖 Skills**：`cs2-kb-resource-review`、`cs2-kb-article`、`cs2-kb-eval-and-release`。
  - **验收**：补丁分类不止停留在标签，重要变化能在对应文章和评测题中找到来源与核验日期。

### E4｜体验与内容联合验收

- [x] **E4.1 浏览器回归**
  - **目标**：验证首页、文章、参考表、语义检索和 Mermaid 页面在桌面与移动视口的视觉和交互表现。
  - **依赖 Skills**：`build-web-apps:frontend-testing-debugging`。
  - **验收**：无控制台错误、无空白页、无横向溢出；至少验证一个搜索提交、一个锚点跳转、一个表格页面和一个窄屏页面。

- [x] **E4.2 内容与检索验收**
  - **目标**：确保新增资料没有破坏单一数据源、Wiki 锚点或 RAG 切片。
  - **依赖 Skills**：`cs2-kb-eval-and-release`。
  - **验收命令**：
    ```powershell
    .venv/Scripts/python scripts/merge_resources.py
    .venv/Scripts/python scripts/build.py
    .venv/Scripts/python -m mkdocs build --strict
    .venv/Scripts/python scripts/eval_retrieval.py 3 --backend all
    .venv/Scripts/python -m pytest
    ```
  - **通过标准**：`build/build_report.md` 无 `⚠️`，`task_coverable == question_count`，Hybrid 与历史基线相比没有无理由退化。

- [ ] **E4.3 发布前人工抽检**
  - **目标**：由维护者抽查 10 个新增或改版页面，确认链接、来源、事实日期、风险提示、锚点和移动端排版。
  - **交付物**：发布抽检记录，包含页面、问题、修复和未解决风险。
  - **验收**：所有 P0/P1 问题关闭；保留的 P2 问题有明确原因和后续任务编号。

### 推荐执行批次

| 批次 | 任务 | 结果 |
|---|---|---|
| Batch 1 | `E0.1`、`E0.2` | 得到带截图证据的 UI 基线和问题优先级 |
| Batch 2 | `E1.1`、`E1.2`、`E2.1`、`E2.2` | 建立统一视觉规则，先改善首屏和文章阅读层级 |
| Batch 3 | `E2.3`、`E2.4`、`E2.5`、`E4.1` | 解决参考页、搜索和响应式体验问题 |
| Batch 4 | `E3.1`、`E3.2`、`E3.3` | 优先补平台规则、地图战术和战队档案深度 |
| Batch 5 | `E3.4`、`E3.5`、`E3.6` | 扩充武器、饰品和版本影响资料 |
| Batch 6 | `E4.2`、`E4.3` | 完成检索、构建、测试和人工发布抽检 |
