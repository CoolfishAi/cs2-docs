---
id: kb-gameplay-003
title: 在练习房复现地图道具点位
scenario: gameplay
tags: [道具, Lineup, 跳投, 烟雾弹, 练习房, 地图指南]
as_of: 2026-11-30
confidence: medium
volatility: high
sources:
  - https://steamcommunity.com/games/CSGO/announcements/detail/6500469346429600837
  - https://steamcommunity.com/games/CSGO/announcements/detail/532126482488623354
  - https://steamcommunity.com/sharedfiles/filedetails/?id=3806788261
related_resources: [res-counter-strike-net, res-steamcommunity-com-yprac]
---

# 在练习房复现地图道具点位

想练哪颗道具，先在[七张地图的点位表](../reference/lineups.md)里按地图和目标位置查找。每条都有起点、准星、按键和出处。各图的中文报点与英文名称可在[地图报点表](../reference/maps.md)对照。当前版本的逐条复现结果记录在仓库文件 `data/lineup_regression_2026-11.md`，该清单在有客户端环境时逐项更新。


```mermaid
flowchart TD
    A["选定地图与目标点位"] --> B["确认站位和准星"]
    B --> C{"投掷方式"}
    C -->|原地投| D["固定站位与左键"]
    C -->|跳投| E["固定站位与跳投绑定"]
    C -->|前移跳投| F["记录移动时机"]
    D --> G["在练习图重复"]
    E --> G
    F --> G
    G --> H["看落点并修正偏差"]
```

## 用地图指南对齐站位和准星

先进入 CS2 的练习模式并选定地图。如果条目来自 Valve 地图指南，可以在暂停菜单打开该地图的官方指南，根据对应标记站位，再把准星移到瞄准标记。作者教程给了截图时，先对齐角色脚下的墙角，再找截图里准星所在的纹理。脚下的位置相差一步，即便看着同一处屋檐，实际方向也会改变。[Valve 地图指南说明](https://steamcommunity.com/games/CSGO/announcements/detail/532126482488623354)

## 原地投、跳投和前移跳投怎么区分

原地投时先停稳，保持条目写明的站姿和投掷按键。原地跳投先按住投掷键，手动起跳后迅速松开投掷键。前移跳投还要复现作者给出的移动起点和出手时机；把前移跳投练成原地跳投，会改变落点。Valve 已将手动跳投做成可重复的输入，练习时可以分别按跳跃和投掷键。[Valve 跳投说明](https://steamcommunity.com/games/CSGO/announcements/detail/6500469346429600837)

## 用落点预览排查偏差

在自己的练习房输入 `sv_grenade_trajectory_prac_pipreview 1`，用画中画观察烟雾弹的预计落点。投出后先观察道具碰到的第一面墙，再检查最终落点。如果第一处碰撞就和演示不同，先核对站位、站蹲姿势和准星；如果路线相同但飞行距离有偏差，再核对左右键、移动和松键时机。练烟时还可以换到被封的一侧检查烟边有无空隙。[落点预览指令](../reference/commands.md#cmd-sv-grenade-trajectory-prac-pipreview)

## 如何用创意工坊重复练同一颗道具

在 Steam 创意工坊订阅对应地图的 CS2 练习项目，等待下载完成，再从游戏的创意工坊地图入口启动。以 setpos.gg 的练习地图为例，作者提供轨迹预览、落点镜头和重放功能，可以对照同一次投掷的起点与落点。地图几何更新后，先用当前版本复现目标点位。[工坊作者的地图合集与说明](https://steamcommunity.com/sharedfiles/filedetails/?id=3806788261)
