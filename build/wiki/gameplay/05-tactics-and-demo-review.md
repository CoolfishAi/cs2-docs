# CS2 进阶战术与个人 Demo 复盘指南

<dl class="article-metadata" aria-label="文章核验信息"><div><dt>核验日期</dt><dd><time datetime="2026-11-30">2026-11-30</time></dd></div><div><dt>置信度</dt><dd>高</dd></div><div><dt>易变性</dt><dd>中</dd></div></dl>

选一场自己打过的 CS2 拆弹赛，带着一个问题回看，例如「为什么我方三次拿到首杀，只赢了一回合？」取到完整比赛 Demo 后，先定位回合，再用个人视角和事件时间线核对，最后写下一项下一场能检验的改变。平台入口按 2026-11-30 可查文档整理。


```mermaid
flowchart LR
    A["下载 Demo"] --> B["定位目标回合"]
    B --> C["记录首杀、补枪、道具与经济"]
    C --> D["对照成功回合与失败回合"]
    D --> E["写出一个可计数的训练目标"]
    E --> F["下一场复盘验证"]
```

## 看懂队友说的 Default、Split、Execute 和 Lurk { #section-1 }

| 队内用词 | 在 CS2 回合里是什么意思 | 在 Demo 里看哪里 |
| --- | --- | --- |
| Default 默认控图 | T 方开局分配队员观察不同地图区域，根据雷达信息和剩余时间决定最后去 A 点还是 B 点。 | 暂停在携带 C4 的玩家开始转点时，记下队伍当时已经发现了什么。 |
| Split 夹击 | 不同组的游戏角色从两条路线进入同一包点，例如 Mirage 的 A 坡组与拱门组都去 A。 | 对比两组出现在包点的回合时钟，记下第一组离场时第二组是否已经到场。 |
| Execute 同步爆弹 | 围绕同一包点，把团队的游戏道具效果和进点时刻排到一起。一次 Split 也可以使用 Execute。 | 在时间线上标出烟雾生效、闪光生效和队友进入包点的先后。 |
| Lurk 自由人／断后，俗称「老六」 | 一名玩家在主队之外观察另一片地图区域，给队伍补充轮转信息。 | 暂停在队友选择包点前，核对自由人提供的信息是否赶上这次决定；语音缺失就把报点记作未知。 |

## Bait、Trade 和 Anti-eco 在战报里怎么读 { #section-2 }

**Trade（补枪）**指队友阵亡后，另一名队员很快击杀刚击杀队友的同一名对手。复盘时对齐前后两条击杀事件，再切到第二人的视角看当时是否有补枪机会。**Bait（卖队友）**是玩家对一方让队友先承担交火却没跟进的评价。被闪白、看不到同一名对手，或按约定承担其他任务，都可能导致补枪缺席。只有击杀顺序时，把「未补到」记为结果，把动机留作未知。

**Anti-eco（打对方经济局，队内也常提醒「防强起」）**通常指己方装备占优而对手可能省钱的回合。Eco 是省钱，Force buy 是资金紧张时仍强买装备。先看购买结束时己方装备、上一回合对手的保枪和掉枪，再用赛后装备栏核对自己的判断。若对方实际上强起，单独记录。己方掉落的步枪有没有被对手捡走，直接影响下回合的装备差距。

## 第一步：从官匹、完美或 FACEIT 下载比赛 Demo { #section-3 }

- **Valve 官匹**可以在 CS2 的观战／比赛回放里找自己的近期比赛，选中地图和比分相符的一场后下载。也可在 Steam 登录比赛账号，在 CS Demo Manager 的 Download → Valve 中读取近期官匹并选择下载。手上已有比赛分享码时，软件还支持在 Pending Downloads → Share Code 输入分享码。链接失效时，先查自己或队友是否已保存原文件。[Valve 回放更新](https://www.counter-strike.net/newsentry/687519694976975304) · [游戏内比赛回放入口示例](https://scope.gg/guides/cs2-demo-guide-en/) · [CS Demo Manager 下载说明](https://cs-demo-manager.com/docs/guides/downloads)
- **完美世界竞技平台**先按日期和地图打开这场比赛的战绩详情。2026 年 10 月的 Windows 客户端实机截图展示了「数据 → 比赛记录 → 下载 Demo」，下载后点「DEMO 本地路径」找文件。按钮名称随版本可能变化。完美官网也提供手机查战绩、看 Demo 的入口；若要交给本地工具解析，应确认已取得完整的 `.dem` 文件。[完美世界竞技平台官网](https://pvp.wanmei.com/) · [Windows 客户端实机界面记录](https://cstv.games/guides/cs2-demo-download)
- **FACEIT**从已结束的比赛房间（matchroom）打开 **Watch Demo**，下载压缩包并解压出 `.dem`。FACEIT 帮助文档给出的下载窗口是最近 30 天。要在 CS2 播放，可将文件放入安装目录的 `game/csgo`，命名为 `review.dem`，在游戏控制台输入 `playdemo review`。[FACEIT 下载与播放说明](https://support.faceit.com/hc/en-us/articles/10622392832412-How-to-download-and-watch-a-CS2-demo)

## 第二步：用首杀、补枪、道具和经济定位回合 { #section-4 }

先挑一个异常指标，再找一个成功回合和一个失败回合对照。本地有 `.dem` 时，用 **CS Demo Manager** 分析文件，打开击杀时间线跳到目标回合。已收录在 **Leetify** 的比赛可打开单场报告，对照 Opening Duels、Trades 和 Utility。**SCOPE.GG** 的 Replay 提供浏览器 2D 回放，可对照队友位置、装备和道具效果。要跨多场用同一口径统计，可用 **awpy** 从本地 Demo 读取 rounds、kills 和 grenades，按回合号与 tick 匹配事件。[CS Demo Manager](https://cs-demo-manager.com/docs/guides/demos-analysis) · [Leetify 单场报告示例](https://leetify.com/app/match-details/1ef7aca5-c75b-4471-a90b-4b81ea262136/details-trades) · [SCOPE.GG 回放](https://scope.gg/guides/cs2-stats-match-analysis/) · [awpy 事件与回合表](https://awpy.readthedocs.io/en/stable/cli.html)

| 要诊断的问题 | 逐回合记什么 | 如何检验解释 |
| --- | --- | --- |
| Opening Duels 首杀／首死 | 记本回合第一个击杀、阵营、自己是否参与，以及该回合输赢。 | 分开统计「参与首个击杀事件的回合」与「拿到首杀的回合」。再看拿首杀后是否被立即换掉。 |
| Trade 补枪 | 记倒下的队友、击杀者以及下一次击杀的对象。 | 用本人视角核对是否有机会，再区分有机会却没尝试、尝试但没补到和成功补枪。 |
| Utility 道具浪费 | 记阵亡时剩余道具、关键道具生效的时刻和受影响的队员。 | 闪光若晚于队友进点才生效，就回看约定时机。烟雾即使伤害为零，也可能已挡住视线。 |
| 经济决策 | 记冻结时间结束时全队的购买、上回合保下的装备、下回合能否一起全起。 | 对比一次个人强起和一次随队省钱后的装备，再看这两次是否实现了队内购买计划。 |

## 用公开 Demo 核对第一回合的首杀 { #section-5 }

用 awpy 3.3.1 读取公开样本 `valve-de_mirage-472514809.dem`，可取得 13 个回合和 78 条击杀事件。要找第一回合的首杀，先从 `rounds` 取冻结结束和回合结束的 tick，再到 `kills` 表里筛选双方交手的事件。该版本的击杀表按 tick 记录事件，回合号在回合表里。[下载这场 Mirage 样本](https://github.com/pnxenopoulos/awpy-fixtures/releases/tag/valve-de_mirage-472514809) · [awpy 使用文档](https://awpy.readthedocs.io/en/stable/getting-started.html)

在已安装 `awpy==3.3.1` 的 Python 环境中，把录像放在当前目录运行：

```python
import polars as pl
from awpy import Demo

demo = Demo("valve-de_mirage-472514809.dem")
demo.load("kills")
round_one = demo.rounds.filter(pl.col("round_num") == 1).row(0, named=True)
sides = ["terrorist", "counter-terrorist"]
duels = demo.kills.filter(
    pl.col("tick").is_between(round_one["freeze_end_tick"], round_one["end_tick"])
    & pl.col("attacker_side").is_in(sides)
    & pl.col("victim_side").is_in(sides)
    & (pl.col("attacker_side") != pl.col("victim_side"))
).sort("tick")
print(duels.select("tick", "attacker_side", "victim_side").head(1))
```

样本第一回合的筛选区间为 tick 1761–2993，首个敌我击杀出现在 **tick 2136，T 方击杀 CT 方**。要判断首死时队友能否补枪，可从该 tick 前几秒开始播放，查看队友视角。这一步需要录像画面，事件表只能给出双方和先后顺序。

## 第三步：把一个回合写成下一场能检查的目标 { #section-6 }

**示例记录（虚构对局）**：Mirage，第 8 回合，T 方，时钟 0:48。回到首死前几秒，先从本人视角看，再开 2D 回放。队友进入 A 点时我还拿着闪光，队友阵亡后闪光才生效。回放能确认这个先后顺序；Demo 没有队内语音，无法确认谁先喊了进点。

**下一场目标**：仍由我负责进点闪时，先和第一个进点的队友约定口令。赛后找出三次同类配合，逐次记下闪光生效和队友进点的回合时钟，统计三次里有几次按约定顺序完成。若整场只有一次这种配合，就记录一次，留到下一场继续对照。

可复用的记录格式是「地图与回合号｜回合时钟或 Demo tick｜当时已知信息｜可观察的事件顺序｜下一场要改的一个动作｜如何计数」。复盘残局时，把暂停点设在自己决定保枪、回防或继续争包的那一刻。先记 HUD 上的时间、存活人数、C4 状态和拆弹器，再看事后才揭晓的对手位置，检查原先的选择依据。

## 常见问题 { #section-7 }

**个人 K/D 很高，怎么查为什么进点还是输？** 在 Leetify 或本地 Demo 里找出有首杀但丢分的回合，对照首次减员之后有没有 Trade、队友进点时道具是否已生效。同一场里再找一个进点成功的回合，比较事件先后。

**残局复盘先开全图还是先看自己？** 先暂停在做决定前，用本人视角写下剩余时间、C4 状态和最后一次已知报点。第二遍再从全图看对手实际位置。这样可以判断自己是否漏读了当时已有的信息。

## 相关资源
- [CS Demo Manager](https://github.com/akiver/cs-demo-manager) — 开源录像管理与复盘桌面应用
- [Leetify](https://leetify.com) — 个人对局数据平台（四维评分）
- [Scope.gg](https://scope.gg) — CS2 个人数据分析平台（Leetify 同类竞品）
- [awpy](https://github.com/pnxenopoulos/awpy) — 开源 CS2 demo 解析与战术分析 Python 库
- [完美世界竞技平台（完美对战平台）](https://pvp.wanmei.com) — 国服官方对战平台
- [FACEIT 数据面板](https://www.faceit.com) — FACEIT 对局与生涯数据查看（官方页与第三方面板生态）
