# 如何观赛、查赛程与数据

<dl class="article-metadata" aria-label="文章核验信息"><div><dt>核验日期</dt><dd><time datetime="2026-11-30">2026-11-30</time></dd></div><div><dt>置信度</dt><dd>中</dd></div><div><dt>易变性</dt><dd>中</dd></div></dl>


```mermaid
flowchart TD
    A["找到比赛"] --> B["核对赛程与时区"]
    B --> C["查看对阵和地图"]
    C --> D["看回合数据与选手表现"]
    D --> E["回看关键回合"]
    E --> F["用官方公告或赛事页确认结果"]
```

## 看比赛去哪 { #section-1 }
| 渠道 | 说明 |
|---|---|
| Twitch | 海外官方赛事主频道（ESL / BLAST / PGL 等） |
| YouTube | 官方赛事频道与完整录像 |
| B 站直播 | 国内中文转播主力（历届 Major 常见中文解说） |
| 虎牙 / 斗鱼 | 赛事与主播频道 |
| 完美电竞 APP | 国内赛事直播与赛程预约 |
| 官方 Major 页面 | [counter-strike.net](https://www.counter-strike.net) 的 Major Hub，含 Pick'Em 入口 |

Major 期间请以官方公布的转播渠道为准，二路与切片作补充。

## 查赛程、赛果、排名 { #section-2 }
| 想查什么 | 去哪里 |
|---|---|
| 新闻、实时比分、选手/战队统计 | HLTV（[hltv.org](https://hltv.org)） |
| 赛事赛制、阵容变动、历史赛果、奖金 | Liquipedia（[liquipedia.net/counterstrike](https://liquipedia.net/counterstrike)） |
| 地图池统计、比分 | [bo3.gg](https://bo3.gg) |
| 观赛人数统计 | Esports Charts（[escharts.com](https://escharts.com)） |
| 世界排名 | HLTV 世界排名（每周更新） |
| Major 邀请依据 | [Valve 官方 VRS 排名快照](../reference/vrs.md)（另见[赛事体系](01-tournament-system.md)） |

互补用法：**HLTV 看新闻与统计，Liquipedia 查事实与历史**。

## 战队与选手 { #section-3 }
- 以 HLTV 战队页、选手页为基础，Liquipedia 看历史沿革。
- 国际顶级队排名变化快，请**直接看 HLTV 当周排名**，不要引用旧文章的名单。
- 中国战队（如 TYLOO、LVG、RA）长期出现在国际赛场，具体近况以赛事页为准。

## 看懂常见数据 { #section-4 }
| 指标 | 含义 |
|---|---|
| Rating（HLTV 2.1） | 多维加权后的综合贡献值，约 1.00 为平均水平 |
| KAST | 每回合做出击杀、助攻、存活或被补枪之一的回合占比 |
| ADR | 每回合平均伤害 |
| Opening duel | 首杀对枪（回合前期的主动/被动信息交换） |
| Trade | 补枪（队友被杀后立刻补回） |
| Leetify Rating | 以对胜利的实际影响为权重修正传统数据 |

**不要只看击杀数**：同样 20 杀，可能是开局首杀带起回合，也可能是已经输了的残局刷分。结合回合转化率和经济环境看。

## 看比赛的小技巧 { #section-5 }
1. 先看**地图禁选（BP）**，能看出队伍的强图与弱图。
2. 注意**经济局**（eco / force）的胜负，常是转折点。
3. 学习道具：暂停时看解说拆解烟雷。
4. 想复盘自己：先保存一场比赛的录像，选定回合，再对照玩家视角记录一次可改进的决定。[Demo 复盘指南](../gameplay/05-tactics-and-demo-review.md)

## 常见问题 { #section-6 }
**Q：Rating 2.1 是什么？** HLTV 的评分体系，综合击杀、伤害、存活、补枪等。
**Q：哪里能看中文解说？** B 站直播和完美电竞 APP，Major 期间有中文频道。
**Q：怎么知道某场比赛什么时候打？** HLTV / Liquipedia 赛事页或官方 Major Hub。

## 相关资源
- [HLTV](https://www.hltv.org) — CS 电竞第一门户
- [Liquipedia（Counter-Strike）](https://liquipedia.net/counterstrike) — 电竞维基（CS 板块）
- [bo3.gg](https://bo3.gg) — 赛事比分与战术数据站
- [Esports Charts](https://escharts.com) — 电竞观赛数据统计站（第三方）
- [Twitch](https://www.twitch.tv) — 全球直播平台（CS2 官方赛事转播）
- [B 站 CS2 内容区](https://www.bilibili.com) — 国内视频社区 CS2 分区
- [Leetify](https://leetify.com) — 个人对局数据平台（四维评分）
