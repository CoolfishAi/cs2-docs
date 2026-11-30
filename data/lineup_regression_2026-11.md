# Lineups 静态回归清单（2026-11-30）

本机未发现 Steam/CS2 安装目录或运行中的 cs2 进程。本清单核对了 56 条记录的地图、来源、起点、准星、投掷方式和错误提示字段，实际落点仍需在当前客户端练习房复现。

| 地图 | 条目数 | 来源字段 | 客户端复现状态 |
|---|---:|---|---|
| Mirage | 8 | 每条均有 sources | 待当前客户端复现 |
| Inferno | 8 | 每条均有 sources | 待当前客户端复现 |
| Dust II | 8 | 每条均有 sources | 待当前客户端复现 |
| Nuke | 8 | 每条均有 sources | 待当前客户端复现 |
| Ancient | 8 | 每条均有 sources | 待当前客户端复现 |
| Anubis | 8 | 每条均有 sources | 待当前客户端复现 |
| Cache | 8 | 每条均有 sources | 待当前客户端复现 |

## 复现步骤

1. 在当前 CS2 版本启动对应地图练习房。
2. 依次按 `data/lineups.yaml` 的 `start`、`aim`、`throw` 字段复现，记录是否需要 crouch、W 或不同松键时机。
3. 输入 `sv_grenade_trajectory_prac_pipreview 1`，记录第一碰撞点、最终落点和是否出现烟缝。
4. 将结果写回对应条目的 `mistake` 或新增 `verified_on` 字段，失效条目注明地图版本和替代点位。

## 逐条记录

| ID | 地图 | 点位 | 来源 | 状态 |
|---|---|---|---|---|
| `lineup-mirage-window` | Mirage | T家到中路 VIP 窗烟 | 1 条 | 待客户端复现 |
| `lineup-mirage-connector` | Mirage | T家到连接烟 | 1 条 | 待客户端复现 |
| `lineup-mirage-cat` | Mirage | B小烟（Cat） | 1 条 | 待客户端复现 |
| `lineup-mirage-ct` | Mirage | A区警家烟 | 1 条 | 待客户端复现 |
| `lineup-mirage-t-ramp` | Mirage | A1斜坡入口烟 | 1 条 | 待客户端复现 |
| `lineup-mirage-apts` | Mirage | B二楼出口烟 | 1 条 | 待客户端复现 |
| `lineup-mirage-stairs` | Mirage | T家到A跳台烟（Stairs） | 1 条 | 待客户端复现 |
| `lineup-mirage-palace-a-flash` | Mirage | A二楼到A包点闪 | 1 条 | 待客户端复现 |
| `lineup-inferno-ct-boost` | Inferno | 香蕉道到警家双架烟 | 1 条 | 待客户端复现 |
| `lineup-inferno-coffins` | Inferno | 香蕉道到棺材烟 | 1 条 | 待客户端复现 |
| `lineup-inferno-left-top-mid` | Inferno | 中路顶左侧烟 | 1 条 | 待客户端复现 |
| `lineup-inferno-moto` | Inferno | A包点摩托烟 | 1 条 | 待客户端复现 |
| `lineup-inferno-banana` | Inferno | 香蕉道入口烟 | 1 条 | 待客户端复现 |
| `lineup-inferno-banana-half-wall` | Inferno | 香蕉道半墙烟 | 1 条 | 待客户端复现 |
| `lineup-inferno-mid` | Inferno | 中路烟 | 1 条 | 待客户端复现 |
| `lineup-inferno-banana-car-fire` | Inferno | 香蕉道火：香蕉道到车位（Car） | 1 条 | 待客户端复现 |
| `lineup-dust2-xbox` | Dust II | 中路 XBOX 烟 | 1 条 | 待客户端复现 |
| `lineup-dust2-b-doors` | Dust II | B洞到B门烟 | 1 条 | 待客户端复现 |
| `lineup-dust2-a-cross` | Dust II | A大过点烟 | 1 条 | 待客户端复现 |
| `lineup-dust2-mid-ct` | Dust II | 中门到警家烟（Mid CT） | 1 条 | 待客户端复现 |
| `lineup-dust2-ct` | Dust II | 墙角站投警家烟（CT） | 1 条 | 待客户端复现 |
| `lineup-dust2-b-tunnel` | Dust II | B包点到B洞口烟 | 1 条 | 待客户端复现 |
| `lineup-dust2-long-a-doors` | Dust II | A大门烟 | 1 条 | 待客户端复现 |
| `lineup-dust2-short-a-flash` | Dust II | A小到A包点闪 | 1 条 | 待客户端复现 |
| `lineup-nuke-close-mini-smoke` | Nuke | 外场近端烟（Mini 一侧） | 1 条 | 待客户端复现 |
| `lineup-nuke-far-garage-smoke` | Nuke | 外场远端烟（Garage 一侧） | 1 条 | 待客户端复现 |
| `lineup-nuke-unbreakable-smoke` | Nuke | 外场防弹玻璃烟（Unbreakable） | 1 条 | 待客户端复现 |
| `lineup-nuke-smoke-t-roof-to-a-main` | Nuke | T 房顶封 A 主门烟（Main） | 1 条 | 待客户端复现 |
| `lineup-nuke-smoke-t-spawn-to-vent` | Nuke | T 出生区封通风管烟（Vent） | 1 条 | 待客户端复现 |
| `lineup-nuke-flash-t-roof-to-a-site` | Nuke | T 房顶给 A 点的进点闪 | 1 条 | 待客户端复现 |
| `lineup-nuke-molotov-t-roof-to-hut-roof-2` | Nuke | T 房顶烧黄房顶（Hut Roof） | 1 条 | 待客户端复现 |
| `lineup-nuke-smoke-ramp-to-trophy` | Nuke | 斜坡房封奖杯室烟（Trophy） | 1 条 | 待客户端复现 |
| `lineup-ancient-top-mid-smoke` | Ancient | T 匪口封中路上端烟（Top Mid） | 1 条 | 待客户端复现 |
| `lineup-ancient-donut-smoke` | Ancient | T 匪口封甜甜圈烟（Donut） | 1 条 | 待客户端复现 |
| `lineup-ancient-ramp-smoke` | Ancient | 警家过道封 B 坡烟（Ramp） | 1 条 | 待客户端复现 |
| `lineup-ancient-ct-smoke` | Ancient | A 区封警家回防烟（CT） | 1 条 | 待客户端复现 |
| `lineup-ancient-smoke-ruins-to-cave` | Ancient | 废墟封 B 洞烟（Cave） | 1 条 | 待客户端复现 |
| `lineup-ancient-flash-b-doors-to-b-site-2` | Ancient | B 门给 B 点的进点闪 | 1 条 | 待客户端复现 |
| `lineup-ancient-molotov-b-doors-to-wood` | Ancient | B 门烧 B 点木板（Wood） | 1 条 | 待客户端复现 |
| `lineup-ancient-molotov-ct-alley-to-b-doors` | Ancient | 警家过道烧 B 门（B Doors） | 1 条 | 待客户端复现 |
| `lineup-anubis-heaven` | Anubis | A 区天堂烟（Heaven） | 1 条 | 待客户端复现 |
| `lineup-anubis-left-side-b` | Anubis | B 点左侧分割烟 | 1 条 | 待客户端复现 |
| `lineup-anubis-window` | Anubis | 中路封窗口烟（Window） | 1 条 | 待客户端复现 |
| `lineup-anubis-a-main` | Anubis | 警家封 A 大烟（A Main） | 1 条 | 待客户端复现 |
| `lineup-anubis-smoke-t-spawn-to-mid-doors-4` | Anubis | T 出生区封中门烟（Mid Doors） | 1 条 | 待客户端复现 |
| `lineup-anubis-molotov-ruins-to-b-pillar` | Anubis | 废墟烧 B 柱（Pillar） | 1 条 | 待客户端复现 |
| `lineup-anubis-flash-ruins-to-b-site-5` | Anubis | 废墟给 B 点的进点闪 | 1 条 | 待客户端复现 |
| `lineup-anubis-flash-heaven-to-water` | Anubis | A 天堂给水下反清闪（Water） | 1 条 | 待客户端复现 |
| `lineup-cache-cross-smoke` | Cache | 蓝门外 A 点过点烟（Cross） | 1 条 | 待客户端复现 |
| `lineup-cache-connector-smoke` | Cache | 中路连接烟（Connector / Z） | 1 条 | 待客户端复现 |
| `lineup-cache-tree-smoke` | Cache | 阳光房封 B 树位烟（Tree） | 1 条 | 待客户端复现 |
| `lineup-cache-heaven-smoke` | Cache | 阳光房封 B 天堂烟（Heaven） | 1 条 | 待客户端复现 |
| `lineup-cache-a-main-smoke` | Cache | 警车封 A 大烟（Truck → A Main） | 1 条 | 待客户端复现 |
| `lineup-cache-molotov-a-main-to-forklift-2` | Cache | A 大烧叉车（Forklift） | 1 条 | 待客户端复现 |
| `lineup-cache-molotov-sun-room-to-headshot` | Cache | 阳光房烧 B 爆头位（Headshot） | 1 条 | 待客户端复现 |
| `lineup-cache-flash-a-main-to-a-main` | Cache | A 大入口反前压闪 | 1 条 | 待客户端复现 |
