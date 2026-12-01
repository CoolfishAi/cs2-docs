# CS2 设置、启动项与控制台指令指南

<dl class="article-metadata" aria-label="文章核验信息"><div><dt>核验日期</dt><dd><time datetime="2026-11-30">2026-11-30</time></dd></div><div><dt>置信度</dt><dd>高</dd></div><div><dt>易变性</dt><dd>中</dd></div></dl>

在游戏设置里启用「开发者控制台」，按设置中绑定的控制台键打开输入框。下文的显示、声音和键位设置在本机生效；练习规则由自建房房主设置。指令按 2026-11-23 的游戏构建核对，完整用法、权限及逐条出处见[控制台指令速查](../reference/commands.md)。


```mermaid
flowchart TD
    A["明确训练目标"] --> B{"需要哪类设置?"}
    B -->|练投掷物| C["sv_cheats 与练习指令"]
    B -->|调整准星/枪模| D["准星码与 viewmodel"]
    B -->|排查卡顿| E["帧率、网络与数据指标"]
    B -->|日常操作| F["autoexec 与按键绑定"]
    C --> G["保存配置并重启验证"]
    D --> G
    E --> G
    F --> G
```

## 跑图时预览道具落点，延长拆弹回合 { #section-1 }

从「练习」进入自己主持的拆弹地图。在控制台输入 `sv_grenade_trajectory_prac_pipreview 1` 打开落点画中画，移动准星看预览是否落在目标区域。用 `sv_grenade_trajectory_prac_trailtime 8` 将实际投掷轨迹保留 8 秒，对照预览和真实落点。

想在同一回合反复练习，先输入 `mp_roundtime_defuse 60`，再输入 `mp_restartgame 1`。前者将拆弹回合时长设为 60 分钟，后者在 1 秒后重开本局；还在热身时可用 `mp_warmup_end` 结束热身。想从另一位置观察刚才那次投掷，可在自建房开 `sv_cheats 1` 后输入 `sv_rethrow_last_grenade`。多人练习时，它重放房间内最后一次投掷。

## 导入准星码，调整准星和持枪模型 { #section-2 }

打开设置中的「准星／瞄准镜」（Crosshair/Scopes）页，在「分享或导入」（Share or Import）中先复制自己的准星码，再粘贴对方的分享码并应用。Valve 在 2026-09-30 调整了分享码格式，旧码导入失败时，请对方从当前版本重新导出。[Valve 准星分享码更新](https://www.counter-strike.net/newsentry/675133527946166402)

想要固定的十字准星，可以试 `cl_crosshairstyle 4`，然后用 `cl_crosshair_length` 调线长、用 `cl_crosshair_gap` 调中心间距。若觉得枪模太占屏幕，试 `viewmodel_fov 68` 并同 60 比较；60–68 调整的是第一人称持枪模型，地图场景的视场角保持原值。

想在地图内边走边试准星，可使用新手指南收录的 crashz 创意工坊准星生成器，调好后在游戏设置里导出分享码。[新手的准星与练习工具](../newbie/03-rank-and-maps.md)

## 分清掉帧、网络延迟与数据未按时送达 { #section-3 }

感觉「卡」时，先打开游戏设置里的遥测，或在控制台输入以下命令。同一位置走一遍，观察卡顿发生时哪一项一起变化。

| 观察项 | 常显命令 | 怎样读 |
| --- | --- | --- |
| 帧时间和 FPS | `cl_hud_telemetry_frametime_show 2` | 帧时间以毫秒计。即使平均 FPS 较高，个别帧耗时突然升高也会让画面一顿。 |
| 网络延迟（ping） | `cl_hud_telemetry_ping_show 2` | ping 跳高而帧时间平稳时，优先检查到服务器的网络连接。 |
| 数据未按时送达 | `cl_hud_telemetry_net_misdelivery_show 2` | 显示因网络条件未及时送达的用户指令与服务器快照比例，和 ping 配合判断。 |

三项设置均可用 1 改为仅异常时显示，用 0 隐藏。遥测只显示观测值。

## 画面设置和帧率上限怎么取舍 { #section-4 }

在同一张图、同一视角记录帧时间，再一次只改一项。远处轮廓或文字难辨时先保留能看清的分辨率，比较抗锯齿对轮廓锯齿和帧时间的影响；显卡负载较高时再试降低渲染分辨率。观察墙角和地面阴影时，留意降低阴影质量后是否丢失自己依赖的视觉线索。最终留用能辨认目标、且在烟雾等复杂场面仍能维持稳定帧时间的配置。

`fps_max 144` 将帧率上限设为 144，`fps_max 0` 取消该上限。限帧只决定允许的最高帧率。比较设置时把帧率上限、地图和显示器刷新率记下来，避免把场景差异当成调参收益。

## 灵敏度、eDPI 和启动项排错 { #section-5 }

灵敏度比较先记录鼠标 DPI 与游戏内 sensitivity。`eDPI = 鼠标 DPI × 游戏内灵敏度`，例如 800 DPI × 1.0 等于 800 eDPI。eDPI 只能帮助比较输入尺度，不能直接代表瞄准能力；调整时一次只改一个变量，并在同一张练习图记录转身距离、急停和点射稳定性。启动项和 autoexec 只负责加载配置，不能替代游戏内视频、网络或服务器设置。

如果 `autoexec.cfg` 没有生效，按顺序检查文件实际位于 `game/csgo/cfg`、扩展名不是 `.txt`、控制台能执行 `exec autoexec.cfg`、文件末行的 `echo` 能出现，以及 Steam 启动项是否写成 `+exec autoexec.cfg`。若执行后立即恢复原值，检查后续配置文件或平台启动参数是否再次写入同一变量。

## 单独调队友语音和小地图 { #section-6 }

队友语音盖住环境音时，可以先保持主音量 `volume` 不动，只试 `snd_voipvolume 0.5`。在相同的游戏主音量下听队友讲话，再按自己的耳机调整。降低主音量会同时改变整场听感。

想让雷达多显示几个路口，试 `cl_radar_scale 0.4` 缩小小地图比例。若站在地图边缘时半张雷达空白，再试 `cl_radar_always_centered 0`，让雷达可以离开以自己为中心的布局。保留能分清相邻队友和点位的比例。

## Steam 启动项与 autoexec.cfg 怎么写 { #section-7 }

普通启动可以留空启动项。要固定加载个人设置，先在 Steam 库中打开 CS2 的「管理 → 浏览本地文件」，然后进入 `game/csgo/cfg`。用文本编辑器在这里创建 `autoexec.cfg`，让文件扩展名显示出来，检查没有保存成 `autoexec.cfg.txt`。每行写一条游戏指令，例如：

```text
cl_hud_telemetry_ping_show 2
cl_radar_scale 0.4
echo CS2_CONFIG_LOADED
```

先在游戏控制台输入 `exec autoexec.cfg`，看到 `CS2_CONFIG_LOADED` 表示读到了末行。重新启动游戏后再检查一次；若想显式指定启动时加载，可在 Steam 库右击 CS2，打开「属性 → 通用 → 启动选项」，填入 `+exec autoexec.cfg`。手动执行时用 `exec`，从 Steam 启动项调用时加前缀 `+`。[Steam 启动选项说明](https://help.steampowered.com/en/faqs/view/7D01-D2DD-D75E-2955)

## 侧键标点、手动跳投和旧版清血迹键 { #section-8 }

先用 `key_listboundkeys` 查看现有按键，把鼠标侧键的原动作记下来。输入 `bind "MOUSE4" "player_ping"` 后，按这个侧键会在准星所指处为队友标点。`unbind "MOUSE4"` 会清空这个键；要恢复原动作，需在键位设置里重新指定。

旧 CS:GO 配置常把跳跃与松开投掷合成一键跳投。Valve 从 2024-08-19 起默认忽略包含多个受限移动或攻击动作的组合绑定。练习 CS2 跳投时，先按住投掷键，手动跳起并迅速松开投掷键；在练习房连续投几次，用落点复核一致性。[Valve 对输入自动化的说明](https://steamcommunity.com/games/CSGO/announcements/detail/6500469346429600837)

旧配置中绑定 `r_cleardecals` 的一键清血迹也应移除。当前 CS2 构建未登记该旧命令；普通匹配里无法沿用这行来清除全图血迹。[当前构建的命令清单](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt)

## 常见问题 { #section-9 }

**预览窗口可以在官匹打开吗？** 道具落点画中画是练习服务器设置。请自己主持练习局，在控制台输入 `sv_grenade_trajectory_prac_pipreview 1`；普通玩家进入官匹后不能更改服务器的练习规则。

**配置文件能加载，为什么重启后声音又变了？** 先单独执行 `exec autoexec.cfg`，检查 `echo` 标记和音量实际值。如果当场生效，再检查同一设置是否在该文件后面的行或其他启动配置中被重新赋值。

## 相关资源
- [Counter-Strike 官网](https://www.counter-strike.net) — Valve 官方游戏站点与更新公告
- [SteamDB](https://steamdb.info) — 第三方 Steam 全平台数据库
- [Steam 客服与交易规则](https://help.steampowered.com) — Steam 官方客服中心（交易/市场/退款规则）
