# CS2 武器、投掷物与装备数据表

> 枪械数值取自 CS2 游戏文件 weapons.vdata 的固定版本镜像（资料 1）。价格为游戏内购买价，弹匣为单次装满的容量。 霰弹伤害按「单颗基础伤害 × 每发弹丸数」列示。穿甲率按 m_flArmorRatio × 50 换算为百分数，保留一位小数。 射速按 60 ÷ 主射击模式的 m_flCycleTime 取整，单位为发/分钟；R8 有蓄力与速射两种操作，表中以「—」标示。 2026-03-18 换弹机制更新后，备弹量以游戏内实际为准。（核验日期：2026-11-30）

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/game/csgo/pak01_dir/scripts/weapons.vdata) · [资料 2](https://cs2.gs/weapons/) · [资料 3](https://steamcommunity.com/games/CSGO/announcements/detail/4177730135016140041) · [资料 4](https://docs.pureskill.gg/datascience/adx/cs2/csds/enums/)

## 武器

<div id="weapon-comparison"></div>

| 武器 | 中文名 | 类别 | 阵营 | <span data-compare-stat>价格</span> | 击杀奖励 | <span data-compare-stat>基础伤害</span> | <span data-compare-stat>穿甲率</span> | <span data-compare-stat>射速(RPM)</span> | <span data-compare-stat>弹匣</span> | 特点 |
|---|---|---|---|---|---|---|---|---|---|---|
| <span id='wpn-ak47' data-compare-weapon>AK-47</span> | AK-47 | 步枪 | T | $2,700 | $300 | 36 | 77.5% | 600 RPM | 30 发 | T 方核心主战步枪；全距离穿头盔一枪毙命，前几发点射精度高。 |
| <span id='wpn-m4a4' data-compare-weapon>M4A4</span> | M4A4 | 步枪 | CT | $2,900 | $300 | 33 | 70.0% | 667 RPM | 30 发 | CT 方主战步枪（2025 年初由 $3,100/$3,000 降至 $2,900）；弹匣 30 发、射速快，适合防 Rush。 |
| <span id='wpn-m4a1s' data-compare-weapon>M4A1-S</span> | M4A1 消音版 | 步枪 | CT | $2,900 | $300 | 38 | 70.0% | 600 RPM | 20 发 | CT 方消音主战步枪；自带消音器且混烟无曳光弹道，单发伤害更高、后坐力更稳，但弹匣仅 20 发。 |
| <span id='wpn-galil' data-compare-weapon>Galil AR</span> | 加利尔 AR | 步枪 | T | $1,800 | $300 | 30 | 77.5% | 667 RPM | 35 发 | T 方高性价比经济步枪；35 发大弹匣，适合强起或半起局。 |
| <span id='wpn-famas' data-compare-weapon>FAMAS</span> | 法玛斯 | 步枪 | CT | $1,950 | $300 | 30 | 70.0% | 667 RPM | 25 发 | CT 方经济步枪（2025 年初由 $2,050 降至 $1,950）；支持三连发切换。 |
| <span id='wpn-sg553' data-compare-weapon>SG 553</span> | SG 553 | 步枪 | T | $3,000 | $300 | 30 | 100% | 545 RPM | 30 发 | T 方带镜步枪；100% 穿甲率且穿头甲一枪毙命，开镜远距离架点强但射速较慢。 |
| <span id='wpn-aug' data-compare-weapon>AUG</span> | AUG | 步枪 | CT | $3,300 | $300 | 28 | 90.0% | 600 RPM | 30 发 | CT 方带镜步枪；90% 高穿甲且开镜提升远距离精度，极近距离穿头甲可一枪毙命。 |
| <span id='wpn-ssg08' data-compare-weapon>SSG 08</span> | 鸟狙（SSG 08） | 狙击枪 | 通用 | $1,700 | $300 | 88 | 85.0% | 48 RPM | 10 发 | 高机动轻型狙击枪；持枪移速极快且跳狙精度高，穿头甲一枪毙命，打身体对有甲目标约 70+ 伤害，常用于强起局。 |
| <span id='wpn-awp' data-compare-weapon>AWP</span> | AWP（大狙） | 狙击枪 | 通用 | $4,750 | $100 | 115 | 97.5% | 41 RPM | 5 发 | 顶级栓动重狙；腰部以上命中无视护甲一击必杀，但价格高昂且击杀奖励仅 $100。 |
| <span id='wpn-g3sg1' data-compare-weapon>G3SG1</span> | G3SG1（T 方连狙） | 狙击枪 | T | $5,000 | $300 | 80 | 82.5% | 240 RPM | 20 发 | T 方半自动连狙；20 发弹匣可连续压制，价格 $5,000，被缴获风险高。 |
| <span id='wpn-scar20' data-compare-weapon>SCAR-20</span> | SCAR-20（CT 方连狙） | 狙击枪 | CT | $5,000 | $300 | 80 | 82.5% | 240 RPM | 20 发 | CT 方半自动连狙；与 G3SG1 同为 20 发弹匣、240 RPM，价格 $5,000。 |
| <span id='wpn-glock18' data-compare-weapon>Glock-18</span> | 格洛克 18（Glock-18） | 手枪 | T | $200 | $300 | 30 | 47.0% | 400 RPM | 20 发 | T 方默认免费手枪（丢弃后重买 $200）；20 发大弹匣且跑打精度好，支持三连发，穿甲较低。 |
| <span id='wpn-usps' data-compare-weapon>USP-S</span> | USP 消音版 | 手枪 | CT | $200 | $300 | 35 | 50.5% | 353 RPM | 12 发 | CT 方默认免费手枪（重买 $200）；消音且首枪精度极高，手枪局打无头甲可一枪爆头，备弹较少。 |
| <span id='wpn-p2000' data-compare-weapon>P2000</span> | P2000 | 手枪 | CT | $200 | $300 | 35 | 50.5% | 353 RPM | 13 发 | CT 方默认免费手枪替选（重买 $200）；无消音但比 USP-S 多 1 发弹匣与更多备弹，适合混烟泼水。 |
| <span id='wpn-dual-berettas' data-compare-weapon>Dual Berettas</span> | 双持贝瑞塔（双枪） | 手枪 | 通用 | $300 | $300 | 38 | 57.5% | 500 RPM | 30 发 | 30 发超大弹匣与极高近距离射速；手枪局防 Rush 或近点突击利器，中远距离穿甲乏力。 |
| <span id='wpn-p250' data-compare-weapon>P250</span> | P250 | 手枪 | 通用 | $300 | $300 | 38 | 64.0% | 400 RPM | 13 发 | Eco 局经典副武器；价格仅 $300，近距离穿甲伤害明显高于默认手枪。 |
| <span id='wpn-tec9' data-compare-weapon>Tec-9</span> | Tec-9 | 手枪 | T | $500 | $300 | 33 | 90.6% | 500 RPM | 18 发 | T 方强起手枪；移动射击精度极高且穿甲 90.6%，近距离穿头甲一枪毙命。 |
| <span id='wpn-fiveseven' data-compare-weapon>Five-SeveN</span> | FN57（Five-SeveN） | 手枪 | CT | $500 | $300 | 32 | 91.2% | 400 RPM | 20 发 | CT 方强起手枪；20 发弹匣与 91.2% 高穿甲，近距离穿头甲一枪毙命，守近点强。 |
| <span id='wpn-cz75' data-compare-weapon>CZ75-Auto</span> | CZ75 自动手枪 | 手枪 | 通用 | $500 | $300 | 31 | 77.7% | 600 RPM | 12 发 | 全自动手枪；近点爆发力强，适合 Eco 阴点偷枪，但切枪与换弹较慢、备弹极少。 |
| <span id='wpn-r8' data-compare-weapon>R8 Revolver</span> | R8 左轮手枪 | 手枪 | 通用 | $600 | $300 | 86 | 93.2% | — | 8 发 | 左键蓄力高精度高单发伤害（86）、右键近距离速射；有射击延迟，属于非常规娱乐/特殊配装手枪。 |
| <span id='wpn-deagle' data-compare-weapon>Desert Eagle</span> | 沙漠之鹰（沙鹰） | 手枪 | 通用 | $700 | $300 | 53 | 93.2% | 267 RPM | 7 发 | 高风险高回报手枪；93.2% 穿甲使其在中近距离穿头甲一枪头毙命，强起与残局翻盘核心。 |
| <span id='wpn-mac10' data-compare-weapon>MAC-10</span> | MAC-10 | 冲锋枪 | T | $1,050 | $600 | 29 | 57.5% | 800 RPM | 30 发 | T 方最便宜的冲锋枪；高机动跑打极佳、击杀奖励 $600，T 方赢下手枪局后第 2 局首选。 |
| <span id='wpn-mp9' data-compare-weapon>MP9</span> | MP9 | 冲锋枪 | CT | $1,250 | $600 | 26 | 60.0% | 857 RPM | 30 发 | CT 方主力反 Eco 与半起冲锋枪；857 RPM 极高射速，近中距离压制力强，击杀奖励 $600。 |
| <span id='wpn-ump45' data-compare-weapon>UMP-45</span> | UMP-45 | 冲锋枪 | 通用 | $1,200 | $600 | 35 | 65.0% | 667 RPM | 25 发 | 经济实用冲锋枪；单发伤害高、穿甲较优，但距离衰减大且弹匣仅 25 发。 |
| <span id='wpn-ppbizon' data-compare-weapon>PP-Bizon</span> | PP-野牛 | 冲锋枪 | 通用 | $1,300 | $600 | 27 | 63.0% | 750 RPM | 64 发 | 2026-01 更新由 $1,400 降至 $1,300；64 发超大弹匣专克无甲 Rush，但打有甲目标较刮痧。 |
| <span id='wpn-mp7' data-compare-weapon>MP7</span> | MP7 | 冲锋枪 | 通用 | $1,400 | $600 | 30 | 62.5% | 750 RPM | 30 发 | 2026-01 更新由 $1,500 降至 $1,400，基础伤害由 29 升至 30 且减弱距离衰减；控枪稳但移速略慢。 |
| <span id='wpn-mp5sd' data-compare-weapon>MP5-SD</span> | MP5-SD | 冲锋枪 | 通用 | $1,400 | $600 | 28 | 62.5% | 750 RPM | 30 发 | 2026-01 更新由 $1,500 降至 $1,400，基础伤害由 27 升至 28；带消音器与更快跑速。 |
| <span id='wpn-p90' data-compare-weapon>P90</span> | P90 | 冲锋枪 | 通用 | $2,350 | $300 | 26 | 69.0% | 857 RPM | 50 发 | 50 发大弹匣高射速冲锋枪；注意其击杀奖励仅为 $300（低于其他 SMG 的 $600），且价格接近经济步枪。 |
| <span id='wpn-sawedoff' data-compare-weapon>Sawed-Off</span> | 截短霰弹枪 | 霰弹枪 | T | $1,100 | $900 | 32×8 | 75.0% | 71 RPM | 7 发 | T 方贴脸霰弹枪；极近距离爆发极高但射程极短，击杀奖励 $900。 |
| <span id='wpn-nova' data-compare-weapon>Nova</span> | 新星（Nova） | 霰弹枪 | 通用 | $1,050 | $900 | 26×9 | 50.0% | 68 RPM | 8 发 | 经济霰弹枪；中近距离弹丸集中，击杀奖励 $900，打无甲目标尤为致命。 |
| <span id='wpn-mag7' data-compare-weapon>MAG-7</span> | MAG-7（警喷） | 霰弹枪 | CT | $1,300 | $900 | 30×8 | 75.0% | 71 RPM | 5 发 | CT 方近点守点神器；75% 穿甲且跳跃射击精度尚可，击杀奖励 $900。 |
| <span id='wpn-xm1014' data-compare-weapon>XM1014</span> | XM1014（连喷） | 霰弹枪 | 通用 | $2,000 | $600 | 20×6 | 80.0% | 171 RPM | 7 发 | 全自动霰弹枪；防窄道强突极强，击杀奖励为 $600（与冲锋枪相同，低于单喷的 $900）。 |
| <span id='wpn-negev' data-compare-weapon>Negev</span> | 内格夫（Negev） | 机枪 | 通用 | $1,700 | $300 | 35 | 71.0% | 800 RPM | 150 发 | 价格已定格在 $1,700（非早年 $5,700）；连续射击约 15 发后弹道收敛成激光，适合 CT 封锁窄口。 |
| <span id='wpn-m249' data-compare-weapon>M249</span> | M249 | 机枪 | 通用 | $5,200 | $300 | 32 | 80.0% | 750 RPM | 100 发 | 高价重机枪（$5,200）；100 发弹箱但性价比远低于步枪与大狙，极少在严肃竞技中使用。 |

## 投掷物

| 道具 | 中文名 | 阵营 | 价格 | 持续时间 | 效果与机制 |
|---|---|---|---|---|---|
| <span id='util-smoke'>Smoke Grenade</span> | 烟雾弹 | 通用 | $300 | 约 18 秒 | 生成动态 3D 体积烟雾遮蔽视线，可熄灭燃烧弹/燃烧瓶；被高爆手雷炸击或枪械射击时会短暂破开视野缝隙。 |
| <span id='util-flash'>Flashbang</span> | 闪光弹 | 通用 | $200 | 满闪约 2–3 秒 | 致盲并致聋直视爆点的玩家（最多可携带 2 颗），攻防推进与反清核心道具。 |
| <span id='util-he'>HE Grenade</span> | 高爆手雷 | 通用 | $300 | 瞬爆 | 中心最高对无甲目标造成约 98 伤害、对有甲目标造成约 57 伤害；可短暂炸散体积烟雾创造击杀窗口。 |
| <span id='util-molotov'>Molotov</span> | 燃烧瓶 | T | $400 | 约 7 秒 | 游戏内火焰覆盖范围大于 CT 方燃烧弹，持续更久。烟雾弹可将火焰提前熄灭。 |
| <span id='util-incendiary'>Incendiary Grenade</span> | 燃烧弹 | CT | $500 | 约 5.5 秒 | 游戏内火焰覆盖范围小于 T 方燃烧瓶，持续较短。烟雾弹可将火焰提前熄灭。 |
| <span id='util-decoy'>Decoy Grenade</span> | 诱饵弹 | 通用 | $50 | 约 18 秒 | 模拟持有的主武器枪声并在敌方雷达显示红点，结束时轻微自爆，可用于伪装动静或防被闪（假闪）。 |

## 护甲与装备

| 装备 | 中文名 | 阵营 | 价格 | 作用与机制 |
|---|---|---|---|---|
| <span id='gear-kevlar'>Kevlar Vest</span> | 防弹衣（半甲） | 通用 | $650 | 大幅减少身体与手臂受到的子弹和手雷伤害，并防止被击中时准星剧烈上跳（aimpunch）。 |
| <span id='gear-kevlar-helmet'>Kevlar + Helmet</span> | 防弹衣 + 头盔（全甲） | 通用 | $1000 | 包含半甲效果并防护头部（若半甲耐久仍为 100，可花 $350 单补头盔）。可防多数手枪与冲锋枪一枪头，但防不住 AK-47、沙鹰、SG 553 及狙击枪。 |
| <span id='gear-defuse-kit'>Defuse Kit</span> | 拆弹器（钳子） | CT | $400 | CT 专属装备；将拆包时间从 10 秒缩短至 5 秒，手枪局与全起局团队至少配备 1–2 个。 |
| <span id='gear-zeus'>Zeus x27</span> | 电击枪 | 通用 | $200 | 击杀奖励 $100；极近距离一击必杀，CS2 中可充能冷却复用，常用于 Eco 阴点缴枪。 |
