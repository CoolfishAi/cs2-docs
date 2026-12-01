---
id: kb-newbie-001
title: 新手入门：CS2 是什么、怎么开始玩
scenario: newbie
tags: [入门, 国服, 对战平台, 模式]
as_of: 2026-11-30
confidence: medium   # official / high / medium / low
volatility: low      # 内容变化快慢，决定复核频率
sources: [res-counter-strike-net, res-pvp-wanmei-com, res-5eplay-com-arena-5eplay-com, res-b5csgo-plus, res-faceit-com]
related_resources: [res-counter-strike-net, res-pvp-wanmei-com, res-5eplay-com-arena-5eplay-com, res-b5csgo-plus, res-faceit-com, res-steamcommunity-com-app-730-workshop]
---

# 新手入门：CS2 是什么、怎么开始玩


```mermaid
flowchart TD
    A["第一次接触 CS2"] --> B["完成基本设置"]
    B --> C["练习移动、瞄准和投掷"]
    C --> D{"选择匹配入口"}
    D -->|官匹| E["Premier 或竞技"]
    D -->|完美| F["完美平台匹配"]
    D -->|进阶| G["FACEIT"]
    E --> H["复盘并逐步扩展地图池"]
    F --> H
    G --> H
```

## 一句话介绍
《反恐精英2》（Counter-Strike 2，简称 CS2）是 Valve 开发的 5v5 第一人称战术射击游戏，2023 年 9 月作为 CS:GO 的免费升级版本上线。中国大陆由完美世界代理国服。

## 基本玩法
- **两队对抗**：恐怖分子（T）与反恐精英（CT）各 5 人。
- **T 的目标**：在包点安放并引爆炸弹，或消灭所有 CT。
- **CT 的目标**：阻止 T 下包、拆除炸弹，或消灭所有 T。
- **每回合只有一条命**：死亡后本回合不能复活，因此「存活」和「信息」很重要。
- **每回合买装备**：金钱来自上一回合结果，见 [经济与规则](02-economy-and-rules.md)。

## 国服新手怎么开始：官匹和完美从哪里排队

国服玩家常说的「官匹」从 CS2 游戏内排队。想打完美平台的天梯，则从完美世界竞技平台进入匹配。
1. **安装游戏**：通过 Steam 下载（Steam 商店页 AppID 730）。
2. **选择对战入口**（三选一或多选）：
   - **官方匹配 / Premier**：游戏内直接排队，使用 Valve 官方服务器。
   - **完美世界竞技平台**（[pvp.wanmei.com](https://pvp.wanmei.com)）：从平台客户端进入天梯匹配，使用平台的 PAC 反作弊。关于 PAC 提示与官匹 VAC 的区别，见[机制与反作弊指南](../gameplay/06-core-mechanics-and-anticheat.md)。
   - **第三方平台**：5E（[5eplay.com](https://5eplay.com)）、B5（[b5csgo.plus](https://b5csgo.plus)），都需绑定 Steam 账号。
3. **先熟悉再排位**：建议先用创意工坊练习图热身（见下）。

> 新手和休闲玩家可先从官方匹配或完美平台起步。使用第三方平台前，请先阅读 [Steam 规则与账号安全](../trading/02-steam-rules-and-account-safety.md)。

## FACEIT 适合哪些玩家

FACEIT 适合已熟悉 CS2 基本规则、想按 Elo 水平与实力相近的对手打排位的进阶玩家。若经常与海外队友组排，可以按常用地区选择服务器，并留意自己和队友的延迟。FACEIT 的 CS2 技能等级分为 1 至 10 级；绑定游戏要求 Steam 账号已有 Prime 状态，且 CS2 个人资料等级高于 10 级。[FACEIT 技能等级](https://support.faceit.com/hc/en-us/articles/10525200579740-FACEIT-CS2-Elo-and-skill-levels) · [游戏注册条件](https://support.faceit.com/hc/en-us/articles/9935301488540-Initial-CS2-game-registration)

## 主要模式（概览）
| 模式 | 说明 |
|---|---|
| Premier（优先模式） | 使用 CS Rating 分数制，见 [段位与地图](03-rank-and-maps.md) |
| 竞技（Competitive） | 传统段位制匹配 |
| 搭档（Wingman） | 2v2 小地图快节奏 |
| 休闲 / 死斗 | 轻松练枪、熟悉枪械手感 |

> 具体模式列表与改动会随更新变化，请以 [官方更新日志](https://blog.counter-strike.net) 为准。

## 练习资源（创意工坊）
| 想练什么 | 推荐地图 / 工具 |
|---|---|
| 综合练枪、打靶 | aim_botz |
| 预瞄（Prefire） | Yprac 系列 |
| 道具投掷 | Yprac / Nade Practice 类地图 |
| 调整准星 | crashz 准星生成器 |

注意：创意工坊曾出现恶意内容事件，只订阅知名作者的原版作品，警惕仿冒页面。

## 常见问题
**Q：CS2 要钱吗？** 游戏本体免费，皮肤和饰品是可选的虚拟物品。
**Q：国服和国际服是一个游戏吗？** 都是 CS2，国服通过完美世界渠道与服务；具体账号与数据以官方说明为准。
**Q：可以不碰饰品吗？** 可以，饰品不影响枪械数值，只改变外观。
**Q：为什么对战平台都要绑定 Steam？** 游戏本体由 Steam 启动，第三方平台通过 Steam 账号识别身份。
