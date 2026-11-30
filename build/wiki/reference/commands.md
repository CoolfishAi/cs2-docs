# CS2 控制台指令速查

资料核对日期：2026-11-30。示例依据 2026-11-23 的 CS2 游戏构建转储，区分本机设置与自建房规则。控制台参数中的数值是可用示例；赛后可按原值恢复。

[打开控制台、配置文件与启动项说明](../gameplay/04-config-and-console.md)

## 跑图练习

### `sv_cheats` { #cmd-sv-cheats }

在自建练习房启用带 cheat 标记的练习功能。

示例：`sv_cheats 1`

适用范围：本地房主或有权限的服务器控制台。

退出练习后可设回 0。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L10950-L10951)

### `sv_grenade_trajectory_prac_pipreview` { #cmd-sv-grenade-trajectory-prac-pipreview }

用画中画预览投掷物落点，在跑图时调整瞄点。

示例：`sv_grenade_trajectory_prac_pipreview 1`

适用范围：本地练习房，由房主设置。

设为 0 关闭预览。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L11232-L11233)

### `sv_grenade_trajectory_prac_trailtime` { #cmd-sv-grenade-trajectory-prac-trailtime }

让实际投出的道具轨迹保留指定秒数，便于和落点预览比较。

示例：`sv_grenade_trajectory_prac_trailtime 8`

适用范围：本地练习房，由房主设置。

范围 0–8 秒。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L11235-L11236)

### `sv_rethrow_last_grenade` { #cmd-sv-rethrow-last-grenade }

重放服务器上最后一次投掷，方便换到另一视角检查效果。

示例：`sv_rethrow_last_grenade`

适用范围：自建练习房，先开 sv_cheats 1。

多人练习时，队友后投出的道具也会成为最后一次投掷。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L3569-L3570)

### `mp_roundtime_defuse` { #cmd-mp-roundtime-defuse }

设置拆弹模式每回合的时长，单位为分钟。

示例：`mp_roundtime_defuse 60`

适用范围：本地房主或有权限的服务器控制台。

范围 0–60；值为 0 时跟随 mp_roundtime。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L5478-L5479)

### `mp_restartgame` { #cmd-mp-restartgame }

按指定秒数倒计时重开本局，让新的回合规则生效。

示例：`mp_restartgame 1`

适用范围：本地房主或有权限的服务器控制台。

例如在拆弹图练道具时，先输入 mp_roundtime_defuse 60 延长回合至一小时，再输入 mp_restartgame 1 让新时间生效。重开会重置当前练习进度。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L5418-L5419)

### `mp_warmup_end` { #cmd-mp-warmup-end }

结束热身并进入正式回合，便于观察自己设定的回合时长。

示例：`mp_warmup_end`

适用范围：本地房主或有权限的服务器控制台。

在热身期间使用。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L2219-L2220)

## 准星与持枪视角

### `cl_crosshairstyle` { #cmd-cl-crosshairstyle }

选择准星形状和动态样式。

示例：`cl_crosshairstyle 4`

适用范围：本机客户端。

4 对应静态十字，6 对应单点。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1075-L1076)

### `cl_crosshair_length` { #cmd-cl-crosshair-length }

调整十字准星每条线的长度。

示例：`cl_crosshair_length 8`

适用范围：本机客户端。

线长随显示分辨率缩放。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1024-L1025)

### `cl_crosshair_gap` { #cmd-cl-crosshair-gap }

调整准星中心与线条之间的间距偏移。

示例：`cl_crosshair_gap 4`

适用范围：本机客户端。

配合静态十字观察间距变化。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1021-L1022)

### `viewmodel_fov` { #cmd-viewmodel-fov }

调整第一人称手部和武器模型的视场角。

示例：`viewmodel_fov 68`

适用范围：本机客户端。

取值 60–68；作用对象是持枪模型。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L12726-L12727)

## 网络与帧数

### `fps_max` { #cmd-fps-max }

设置客户端的帧率上限。

示例：`fps_max 144`

适用范围：本机客户端。

144 是示例上限；0 表示不限帧。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L3409-L3410)

### `cl_hud_telemetry_frametime_show` { #cmd-cl-hud-telemetry-frametime-show }

在 HUD 查看帧时间与 FPS，排查本机掉帧。

示例：`cl_hud_telemetry_frametime_show 2`

适用范围：本机客户端。

0 隐藏，1 仅异常时显示，2 常显。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1450-L1451)

### `cl_hud_telemetry_ping_show` { #cmd-cl-hud-telemetry-ping-show }

在 HUD 查看连接服务器的网络延迟（ping）。

示例：`cl_hud_telemetry_ping_show 2`

适用范围：本机客户端。

0 隐藏，1 仅异常时显示，2 常显。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1468-L1469)

### `cl_hud_telemetry_net_misdelivery_show` { #cmd-cl-hud-telemetry-net-misdelivery-show }

显示受网络状况影响而未按时送达的用户指令与服务器快照占比。

示例：`cl_hud_telemetry_net_misdelivery_show 2`

适用范围：本机客户端。

配合 ping 观察卡顿；0 隐藏，1 异常时显示，2 常显。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1459-L1460)

## 声音与雷达

### `volume` { #cmd-volume }

调整游戏主音量。

示例：`volume 0.5`

适用范围：本机客户端。

取值 0–1，0 为静音。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L12876-L12877)

### `snd_voipvolume` { #cmd-snd-voipvolume }

单独调整队友语音播放音量。

示例：`snd_voipvolume 0.5`

适用范围：本机客户端。

取值 0–2。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L10494-L10495)

### `cl_radar_scale` { #cmd-cl-radar-scale }

调整小地图比例；降低数值可看到更广的地图范围。

示例：`cl_radar_scale 0.4`

适用范围：本机客户端。

取值 0.25–1。缩得过小会使相邻点位更难分辨。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1867-L1868)

### `cl_radar_always_centered` { #cmd-cl-radar-always-centered }

设置雷达是否始终以自己为中心。

示例：`cl_radar_always_centered 0`

适用范围：本机客户端。

0 允许地图边缘时偏离中心，1 始终居中。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/convars.txt#L1855-L1856)

## 常用键位绑定与配置

### `bind` { #cmd-bind }

将鼠标侧键绑定到游戏内标点，指给队友看准星所指的位置。

示例：`bind "MOUSE4" "player_ping"`

适用范围：本机客户端。

绑定前先记下原动作，重新绑定会覆盖这个键原有的设置。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L233-L234) · [资料 2](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L2587-L2588)

### `key_listboundkeys` { #cmd-key-listboundkeys }

列出当前绑定的按键与动作，检查侧键被哪个动作占用。

示例：`key_listboundkeys`

适用范围：本机客户端。

在改键前记录原有绑定，方便恢复。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L1924-L1925)

### `unbind` { #cmd-unbind }

解除指定键当前的绑定。

示例：`unbind "MOUSE4"`

适用范围：本机客户端。

解除后该键为空；想恢复旧动作，需按原值重新绑定。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L3728-L3729)

### `exec` { #cmd-exec }

读取 cfg 目录中的文本配置并逐行执行。

示例：`exec autoexec.cfg`

适用范围：本机客户端，示例用于个人配置。

先在游戏安装目录 game/csgo/cfg 下创建 autoexec.cfg。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L1491-L1492)

### `echo` { #cmd-echo }

在控制台输出一行文字，可检查配置文件是否执行到末尾。

示例：`echo CS2_CONFIG_LOADED`

适用范围：本机客户端，示例写在个人配置末行。

打开控制台查看自己设定的标记。

[资料 1](https://github.com/SteamTracking/GameTracking-CS2/blob/10495120218488f938b2ad7b574b314f87b6e10c/DumpSource2/commands.txt#L1194-L1195)
