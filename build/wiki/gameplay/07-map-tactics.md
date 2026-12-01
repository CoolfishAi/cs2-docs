# 现役地图逐图战术与残局思路

<dl class="article-metadata" aria-label="文章核验信息"><div><dt>核验日期</dt><dd><time datetime="2026-11-30">2026-11-30</time></dd></div><div><dt>置信度</dt><dd>中</dd></div><div><dt>易变性</dt><dd>高</dd></div></dl>

本页按 Premier Season 5 的 Active Duty 七图整理可执行的默认控图、爆弹协同和残局检查点。它是训练框架，不是固定脚本；地图池、出生点、道具和队伍阵容变化后，应以当前版本练习房和比赛录像重新确认。地图英文报点见[现役竞技地图中英点位](02-map-callouts.md)，具体烟闪投法见[地图道具投掷点位](../reference/lineups.md)。

```mermaid
flowchart TD
    A["确定地图与阵营"] --> B["分配默认控图路线"]
    B --> C["用首个信息决定转点或爆弹"]
    C --> D["同步烟、闪、火与进点"]
    D --> E{"残局信息是否完整?"}
    E -->|是| F["按人数、时间与雷包执行"]
    E -->|否| G["先报已知信息再收缩风险"]
    F --> H["记录回合并复盘"]
    G --> H
```

## Mirage：中路控制与 A/B 转点 { #section-1 }

T 方默认把中路、A1 和 B 二楼分成信息线。中路拿到 Window 或 Connector 信息后，队伍可以让 A1 组等待中路夹击，也可以转为 B 二楼夹 B。A 点爆弹通常需要烟封 CT、Jungle、Connector，再用闪光帮助 A1 或 Palace 进点；B 点则先用烟隔开 Market、Short 和 CT，再由 B 二楼和短道同步下包。CT 方丢失中路后不要单人追深，优先让 Jungle、Connector 和 B 小互相报信息，等队友一起回防。

## Inferno：香蕉道交换与包点回防 { #section-2 }

T 方在香蕉道默认分配一名队员探信息、两名队员准备补枪，早期被火封住时不要把整套道具一次交完。拿到香蕉道控制后，可以保留一颗烟或火用于 B 爆弹，也能转 A 二楼和长道。B 爆弹需要同步封 Coffins、CT 和 New Box 附近的视线，再让第一人清近点、第二人补枪。CT 方守 B 时先计算烟火剩余时间，香蕉道信息断开后由 Coffins、New Box 和 CT 交叉架枪，避免单人离开包点追击。

## Dust II：中门信息与 A 大节奏 { #section-3 }

T 方常见默认分为 A 大、A 小和中路三条信息线。中路拿到 Xbox 或短道信息后，A 大队可以选择继续压 Long，也可以等中路夹击 A 小。A 爆弹通常先隔开 CT、短道和包点深处，再用闪光让第一人进坑或清 Goose。B 爆弹要先确认中门和 B 洞信息，避免在对手已经回防时把队伍拆在长距离通道里。CT 方回防 A 时先判断包点是否已下包，烟雾未散前不要为了追击离开拆包路径。

## Nuke：楼层信息与外场压制 { #section-4 }

Nuke 的第一信息必须带楼层。T 方外场默认可由一名队员拿 Yard 信息，Lobby、Ramp 和 Hut 组根据 CT 反应选择 A 爆弹或 Secret 转 B。A 爆弹重点是 Hut、Squeaky、Heaven 和 Mini 的同步，B 爆弹重点是 Ramp、Secret 和 Vents 的时间差。CT 方听到外场脚步时先确认是否有进入 Secret 的可能，再安排 Heaven、Ramp 和地下交叉回防，不能只按声音判断包点。

## Ancient：中路、甜甜圈与两点转移 { #section-5 }

Ancient 的 T 方默认把中路和 Donut 当作 A、B 两点之间的转移轴。A 爆弹可由 A Main 与 Donut 夹击，B 爆弹则常由 B Ramp、Cave 和 Lane 分层推进。烟雾应优先切断 Temple、Donut 或 CT 的远端视线，闪光留给第一波清近点。CT 方在中路失守后先报 Donut 是否有人，再决定从 Temple 或 CT 侧回防，避免两人同时离开两个包点。

## Anubis：水道信息与双层回防 { #section-6 }

Anubis 的 T 方开局要尽早确认 Mid、Water 和 Connector 的防守人数。A 爆弹常把 Temple、Heaven 和 CT 方向的视线分开，B 爆弹则需要处理 Water、Ruins、Pillar 和 CT 回防路线。进点时让一名队员负责观察后路，避免全队跟着第一颗烟雾进入同一条窄道。CT 方回防 B 时优先确认水道和 Connector 是否仍有 T，人数不足时先拖延拆包路线，不要在烟里单独找击杀。

## Cache：中路连接与两侧夹击 { #section-7 }

Cache 的 T 方默认控中路、Garage 和 A Main。中路拿到信息后可让 A Main 与 Highway 夹 A，也可以由 B Main、Sun Room 和 Checkers 形成 B 爆弹。A 爆弹常见的协同是先隔开 CT、Highway 和 Fork，B 爆弹则要注意 Checkers、Truck 与 CT 的交叉视线。CT 方守中路时保留一名队员观察 Connector 和 Garage，防止只看一侧导致转点晚一步。

## 经济局与残局的共同检查表 { #section-8 }

| 场景 | 先问的问题 | 可执行动作 |
|---|---|---|
| Eco 或 Anti-eco | 对手是否可能有掉落步枪、近距离手枪或陷阱位？ | 保持距离，优先拿信息，避免单人追击和被捡枪。 |
| Force buy | 本回合赢了是否能保留下一回合的购买计划？ | 记录己方和对手的枪械、护甲与雷包，别只看当前击杀。 |
| 5v4 领先 | 首杀后是否已经获得包点或关键区域？ | 减少无必要换血，让道具和时间逼对手先动。 |
| 3v3 或更少 | 雷包、拆弹器、人数和剩余时间是否已知？ | 先报信息，再决定抱团、分工守包或保枪。 |
| 下包残局 | 拆包路径是否被烟火和交叉火力覆盖？ | 一人看拆包、一人反清、一人留后路，按时间逼对手露身。 |

## 用 Demo 检验一套战术是否有效 { #section-9 }

不要只按胜负判断默认战术。选出一个成功回合和一个失败回合，记录第一条有效信息的时间、爆弹开始时间、第一名进点时间、首死和 Trade 是否发生。若失败回合的闪光晚于第一人进点，问题是协同时机；若队伍在首杀后继续追深导致人数优势消失，问题是决策纪律；若没有足够信息仍强行转点，应把下一场目标写成“先报人数和包点，再在五秒内决定是否转点”。复盘细节见[战术与 Demo 复盘指南](05-tactics-and-demo-review.md)。

## 常见问题 { #section-10 }

**默认控图是不是固定站位？** 默认控图是收集信息和保留转点选择的开局分工，站位和人数会随地图、阵营、经济和对手习惯变化。

**有了爆弹表还需要看对手反应吗？** 需要。烟火落点只能隔开视线，真正的进点时机仍要结合对手人数、反清道具和队友是否到位。

**残局先看击杀还是先看雷包？** 先确认人数、雷包、时间和拆弹器，再看击杀机会。没有这些条件，单次击杀很容易把残局判断带偏。

## 相关资源
- [Counter-Strike Fandom Wiki](https://counterstrike.fandom.com) — 游戏内容百科（武器/地图/模式）
- [HLTV](https://www.hltv.org) — CS 电竞第一门户
- [Counter-Strike 官网](https://www.counter-strike.net) — Valve 官方游戏站点与更新公告
- [Yprac 训练图系列](https://steamcommunity.com) — 预瞄/热身/道具系列训练地图
