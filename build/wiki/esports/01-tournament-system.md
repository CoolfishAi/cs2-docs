# 赛事体系：Major、VRS 与主要赛事方

<dl class="article-metadata" aria-label="文章核验信息"><div><dt>核验日期</dt><dd><time datetime="2026-11-30">2026-11-30</time></dd></div><div><dt>置信度</dt><dd>中</dd></div><div><dt>易变性</dt><dd>高</dd></div></dl>


```mermaid
flowchart LR
    A["赛事入口"] --> B{"想了解什么?"}
    B -->|赛制与晋级| C["Major 赛制"]
    B -->|队伍实力| D["VRS 排名"]
    B -->|观赛日程| E["赛事方与官方公告"]
    C --> F["阶段 → 对阵 → 晋级"]
    D --> G["排名快照与地区榜"]
    E --> H["核对时间、赛果与来源"]
```

## Major 是什么 { #section-1 }
Major 是 **Valve 官方认证**的最高级 CS 赛事，由 Valve 授权第三方赛事公司承办，奖金与声望都在金字塔顶端。

## 近期 Major 时间线 { #section-2 }
| 届次 | 承办 / 地点 | 时间 | 备注 |
|---|---|---|---|
| 上海 Major | 完美世界，上海 | 2024-11 至 2024-12 | 奖金池 125 万美元；CS 赛事首次落地中国内地 |
| 布达佩斯 Major | StarLadder，布达佩斯 | 2025-12-14 总决赛 | Vitality 3–1 击败 FaZe 夺冠 |
| IEM Cologne Major 2026 | ESL，科隆 | 2026-06（总决赛 06-21） | Falcons 3–0 FURIA 夺冠 |
| PGL Major Singapore 2026 | PGL，新加坡 Kallang | 2026-11-24 至 2026-12-13 | 季后赛 12-10 至 12-13 在 Singapore Indoor Stadium；截至 2026-11-30 进行中 |

历届冠军、HLTV MVP 以及 CS2 各届决赛比分见 [Major 历史与战队档案](03-major-history-and-teams.md)。[Valve 布达佩斯冠军公告](https://steamcommunity.com/games/CSGO/announcements/detail/500593045099512826)

## Major 赛制（当前口径） { #section-3 }
- 共 **32 支队伍**，通过 **Valve 区域排名（VRS）** 直接受邀；原有的区域预选（MRQ/RMR）体系已被取代（Liquipedia 口径，需按当届规则复核）。
- 三个**瑞士轮阶段**，每阶段 16 队：
  - Stage 1：排名靠后的 16 队开始，**8 队晋级**。
  - Stage 2：Stage 1 的 8 个晋级队 + 8 支种子队，**8 队晋级**。
  - Stage 3：Stage 2 的 8 个晋级队 + VRS 排名最高的 8 队，**8 队晋级季后赛**。
- 瑞士轮：**3 胜晋级，3 负淘汰**；同战绩对阵用 Buchholz 等规则配对。
- 开局比赛多为 Bo1，晋级/淘汰关键战多为 **Bo3**（以当届规则为准）。
- **季后赛**：8 队单败淘汰，Bo3，**总决赛 Bo5**。

## VRS 是什么 { #section-4 }
VRS（Valve Regional Standings）是 Valve 公布的区域排名，基于比赛成绩，**用来决定 Major 邀请**。与 HLTV 世界排名不同：HLTV 是媒体排名，VRS 是 Valve 的官方依据。Valve 在 GitHub 官方仓库 `ValveSoftware/counter-strike_regional_standings` 公开了排名数据、计算模型说明（考虑奖金、击败的对手、交手结果等因素），覆盖欧洲、美洲、亚洲三个区域。

## 主要赛事方 { #section-5 }
| 赛事方 | 说明 |
|---|---|
| PGL | 老牌赛事商，承办 2026 新加坡 Major |
| ESL / IEM | ESL Pro League、IEM 系列（含 2026 科隆 Major） |
| BLAST | 顶级巡回赛 |
| StarLadder | 2025 布达佩斯 Major 承办方 |
| 电竞世界杯（EWC） | 沙特主办，高奖金 |
| 完美世界电竞 | 国内赛事核心：CAC 亚洲邀请赛（2025 年 10 月 14–19 日，奖金 100 万美元）、全国联赛、高校赛 |

## 国内赛事 { #section-6 }
完美世界电竞与 PGL 就 2024–2026 赛季达成战略合作。CAC 官网信息较分散，请以完美世界电竞公告为准。

## 常见问题 { #section-7 }
**Q：Major 和普通 S 级赛事有什么区别？** Major 由 Valve 授权并定规则，参赛靠 VRS 邀请，含金量与奖金最高。
**Q：瑞士轮怎么看谁晋级？** 看战绩：3-0、3-1、3-2 晋级，0-3、1-3、2-3 淘汰。
**Q：队伍名单、排名在哪看？** HLTV 与 Liquipedia，见 [如何观赛与查数据](02-how-to-follow.md)。

## 相关资源
- [Counter-Strike 官网](https://www.counter-strike.net) — Valve 官方游戏站点与更新公告
- [Liquipedia（Counter-Strike）](https://liquipedia.net/counterstrike) — 电竞维基（CS 板块）
- [HLTV](https://www.hltv.org) — CS 电竞第一门户
- [PGL](https://pgl.ro) — 老牌赛事主办方（2026 新加坡 Major 主办方）
- [ESL](https://pro.eslgaming.com) — ESL Pro Tour（IEM 系列等）官方站
- [StarLadder](https://starladder.com) — 2025 布达佩斯 Major 主办方
