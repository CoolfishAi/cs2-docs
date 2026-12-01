# 经济系统与回合规则

<dl class="article-metadata" aria-label="文章核验信息"><div><dt>核验日期</dt><dd><time datetime="2026-11-30">2026-11-30</time></dd></div><div><dt>置信度</dt><dd>中</dd></div><div><dt>易变性</dt><dd>中</dd></div></dl>

> 本页数值来自多个社区整理（联网检索，2026-11-30），**以 Valve 更新日志为准**。数值被改动时请更新本页并刷新 `as_of`。


```mermaid
flowchart TD
    A["回合结束"] --> B["查看个人与队伍资金"]
    B --> C{"下一回合目标"}
    C -->|完整装备| D["Full buy"]
    C -->|保留资金| E["Eco 或半起"]
    C -->|打断对手经济| F["Anti-eco"]
    D --> G["同步护甲、道具和保枪计划"]
    E --> G
    F --> G
```

## 竞技模式多少分赢 { #section-1 }

CS2 的 5v5 竞技赛制是 **MR12**。每赢一个回合得 1 分，上半场打满 12 回合后换边。常规时间先拿到 **13 分**就赢，例如比分到 13 比 9 时比赛结束。

打到 12 比 12 时，普通竞技匹配以平局结束。Premier（优先模式）则加赛一次，每半场最多 3 回合，先到 16 分获胜，打成 15 比 15 则平局。[竞技模式配置](https://github.com/SteamTracking/GameTracking-CS2/blob/master/game/csgo/cfg/gamemode_competitive.cfg) · [Premier 加时配置](https://github.com/SteamTracking/GameTracking-CS2/blob/master/game/csgo/cfg/gamemode_competitive_tmm.cfg)

## 起手资金 { #section-2 }
- 每半场第一回合（第 1 回合、第 13 回合）为**手枪局**，每人起手 **800** 美元。

## 炸弹爆炸或拆除的回合奖励 { #section-3 }

在 CS2 竞技爆破模式中，炸弹爆炸获胜时，**T 方每人拿到 3500 美元**游戏资金。CT 拆除炸弹获胜时，CT 方每人同样获得 3500。成功安包和拆包还各有 300 美元个人操作奖励。若下包后被拆，T 方每人在败方收入之外再得 600 美元。[游戏内竞技经济配置](https://github.com/SteamTracking/GameTracking-CS2/blob/master/game/csgo/cfg/gamemode_competitive.cfg)

## 其他回合收入与连败补偿 { #section-4 }

| 情形 | 收入 |
|---|---|
| 歼灭对方 / 时间耗尽获胜 | 3250 |
| 手枪局失败 | 1900 |
| 常规失败（连败阶梯） | 1400 起，每多连败一局 +500，上限 3400 |

### 连败阶梯
- 第 1 次连败：1400；第 2 次：1900；第 3 次：2400；第 4 次：2900；第 5 次及以后：3400。
- **赢一局只会让连败层级下降一档，而不是清零**。例如满档 3400 后赢一局，下一局再输只拿 2900。

## 击杀奖励（击杀者个人） { #section-5 }
| 武器类别 | 奖励 |
|---|---|
| 刀 | 1500 |
| 霰弹枪（XM1014 除外） | 900 |
| 冲锋枪（P90 除外）、XM1014 | 600 |
| 步枪（AK-47、M4 系列、Galil、FAMAS）、手枪、机枪、P90、狙击枪（Scout/连狙）、投掷物 | 300 |
| AWP、电击枪 | 100 |

CT 方每有人击杀 T，CT 全队另得 +50（社区口径）。

## 常见经济术语 { #section-6 }
- **Eco（存钱局）**：本回合少买或不买，为下回合攒钱。
- **Force buy（强起）**：钱不够也买装备硬拼。
- **Full buy（全起）**：全员步枪/狙击 + 全套道具。
- **Save（保枪）**：判定回合必输时躲起来保住装备。
- **Half buy（半起）**：买冲锋枪、较便宜装备兼顾下一局。

## 新手经济建议 { #section-7 }
1. 不要全队随便各买各的，**统一买法**比个人装备好更重要。
2. 手枪局先买什么由队伍约定：常见是买甲、拆弹器或道具。
3. 判断「下一局能不能全起」比这一局多买一把枪更重要。
4. 连败阶梯意味着：**连败到高档后，对手也要小心你的下一局全起**。

## 常见问题 { #section-8 }
**Q：为什么对面 Eco 还赢了？** 手枪和近距离交战的容错高，Eco 常见靠道具和近点位突袭。
**Q：钱会带到下一半场吗？** 换边后重置为手枪局规则，每人 800。

## 相关资源
- [Counter-Strike 官网](https://www.counter-strike.net) — Valve 官方游戏站点与更新公告
- [SteamDB](https://steamdb.info) — 第三方 Steam 全平台数据库
- [prosettings.net](https://prosettings.net) — 职业选手设置/外设数据库
