# 数据分析与复盘

| 名称 | 网址 | 定位 | 关键参数 | 风险 | 状态 |
|---|---|---|---|---|---|
| <span id='res-blitz-gg'>BLITZ.GG</span> | blitz.gg | 对局数据与辅助应用 | 桌面应用 + 网页 | 辅助应用需确认符合平台用户协议 | ok |
| <span id='res-csstats-gg'>csstats.gg</span> | csstats.gg | 大规模战绩统计站 | 首页自报累计处理约 4.121 亿局、记录约 4510 万玩家、跟踪约 570 万次 VAC 封禁（2026-11-30 快照） | 第三方工具需 Steam 登录授权，注意授权范围 | verified |
| <span id='res-faceit-com-faceit'>FACEIT 数据面板</span> | www.faceit.com | FACEIT 对局与生涯数据查看（官方页与第三方面板生态） | 官方 API 支撑的第三方生态丰富 | 第三方面板请甄别来源 | ok |
| <span id='res-github-com-akiver-cs-demo-manager'>CS Demo Manager</span> | github.com/akiver/cs-demo-manager | 开源录像管理与复盘桌面应用 | 支持 CS2 与 CS:GO 录像，桌面版支持 Windows、macOS 和 Linux | 源码采用 MIT 许可，复制或分发时须按许可证保留版权及许可声明 | verified |
| <span id='res-github-com-laihoe-demoparser'>demoparser2</span> | github.com/LaihoE/demoparser | 高性能 Demo 解析库（Rust + Python 绑定） | Rust 内核；Python 包 `pip install demoparser2`（PyPI）；JS/WASM 包 `@laihoe/demoparser2`（npm）；GitHub 仓库名为 LaihoE/demoparser（CS2/Source 2），旧 CS:GO 版在 Python-demoparser | 开源项目 | verified |
| <span id='res-github-com-pnxenopoulos-awpy'>awpy</span> | github.com/pnxenopoulos/awpy | 开源 CS2 demo 解析与战术分析 Python 库 | 配套 ESTA 数据集（前期调研） | 商用需授权；遵守接口速率限制与数据使用条款 | conflict |
| <span id='res-github-com-steamre-steamkit'>SteamKit</span> | github.com/SteamRE/SteamKit | .NET Steam 协议开源库 | C#/.NET；开源项目 | 需遵守 Steam 开发者条款，滥用有账号风险 | ok |
| <span id='res-leetify-com'>Leetify</span> | leetify.com | 个人对局数据平台（四维评分） | 四维评分体系（前期调研） | 第三方工具需 Steam 登录授权，注意授权范围 | conflict |
| <span id='res-pvp-wanmei-com'>完美世界竞技平台（完美对战平台）</span> | pvp.wanmei.com | 国服官方对战平台 | 官网介绍平台自有的 128 tick 服务器、PAC 反作弊与 WE Rating。原大会员、通行证及商城道具付费通道已关闭。2025-10-29 的帮助文档说明，收到指定提示的玩家需按指引启用 CPU 虚拟化。 | 事实基准，以官方最新公告为准 | verified |
| <span id='res-scope-gg'>Scope.gg</span> | scope.gg | CS2 个人数据分析平台（Leetify 同类竞品） | 覆盖表现指标与录像片段回放；基础功能免费+订阅档（以官网为准） | 第三方工具需 Steam 登录授权，注意授权范围 | ok |
| <span id='res-steamrep-com'>SteamRep</span> | steamrep.com | Steam 诈骗记录与声誉查询站 | 历史声誉数据库 | 近年数据更新有限，仅作辅助参考，不能作为唯一依据 | ok |

## 复核记录

- **csstats.gg**（2026-11-30）：独立检索可读取首页列出的三项累计统计，均采用站点自身口径。 [来源 1](https://csstats.gg/)
- **CS Demo Manager**（2026-11-30）：项目网站列明支持的平台，代码仓库及许可文件确认开源许可；原材料的“商用需授权”表述已修正。 [来源 1](https://cs-demo-manager.com/) · [来源 2](https://github.com/akiver/cs-demo-manager) · [来源 3](https://github.com/akiver/cs-demo-manager/blob/main/LICENSE)
- **完美世界竞技平台（完美对战平台）**（2026-11-30）：平台首页的服务器介绍只适用于其自有服务。虚拟化指引针对收到弹窗的玩家。旧材料中的会员定价仅作历史记录。 [来源 1](https://pvp.wanmei.com/?game=cs) · [来源 2](https://pvp.wanmei.com/csgo/question/detail?id=29&page=1)
