# 饰品进阶：多普勒相位、特殊模板、印花与纪念品

<dl class="article-metadata" aria-label="文章核验信息"><div><dt>核验日期</dt><dd><time datetime="2026-11-30">2026-11-30</time></dd></div><div><dt>置信度</dt><dd>中</dd></div><div><dt>易变性</dt><dd>中</dd></div></dl>
<aside class="article-disclaimer" aria-label="风险提示"><strong>风险提示</strong> 饰品价格会波动，社区分级与历史成交仅供辨认和比较，不构成投资建议。</aside>

同样显示「爪子刀｜多普勒（崭新出厂）」的两件饰品，可以有不同相位、花纹和磨损值。先在游戏内检视具体物品，再用同一型号的图鉴对照。本文核验于 2026-11-30，饰品价格会波动，社区分级与历史成交仅供参考，不构成投资建议。


```mermaid
flowchart TD
    A["打开饰品检视"] --> B["确认涂装编号与模板号"]
    B --> C["读取磨损值"]
    C --> D{"特殊图案或收藏品?"}
    D -->|是| E["核对相位、渐变、蓝顶或印花位置"]
    D -->|否| F["确认箱子、地图收藏品或纪念品归属"]
    E --> G["对照可靠资料和成交记录"]
    F --> G
```

## 检视时，先分清涂装编号、模板号和磨损值 { #section-1 }

| 检视字段 | 回答的问题 | 例子 |
|---|---|---|
| 涂装编号（Finish Catalog / paint index） | 这件武器使用哪一款涂装？ | 爪子刀的多普勒 P2 和红宝石对应不同编号。 |
| 模板号（Pattern Template / paint seed） | 同一款涂装的图案落在哪里？ | 两把 P2 的粉色区域可以落在刀刃的不同位置。 |
| 磨损值（Wear Rating / float） | 这件饰品处于什么磨损状态？ | 「崭新出厂」概括一个数值区间，同档内还可比较具体 float 与磨痕。 |

同一张纹理映射到不同武器模型上，显眼的区域也会变化。识别模板时先看持握时可见的**展示面**（playside），再翻到反面，保留具体武器型号。参见 [Valve 涂装工作坊技术指南](https://www.counter-strike.net/workshop/workshopfinishes/)。

## 多普勒 P1–P4、红宝石、蓝宝石、黑珍珠怎么分 { #section-2 }

多普勒（Doppler）的相位由涂装编号标识，模板号只影响该相位内的纹路分布。以**爪子刀（Karambit）**为例，先读编号，再对照整片刀刃的色带。其他刀型须查各自的图鉴。

| 爪子刀多普勒 | 常见外观线索 | 涂装编号 |
|---|---|---|
| Phase 1（P1） | 暗底，带紫色纹路 | 418 |
| Phase 2（P2） | 粉色、紫红色较显眼 | 419 |
| Phase 3（P3） | 深蓝与黑色混合，可带青绿色调 | 420 |
| Phase 4（P4） | 亮蓝色较显眼，可见深色纹路 | 421 |
| Ruby（红宝石） | 刀面整体呈红色 | 415 |
| Sapphire（蓝宝石） | 刀面整体呈宝蓝色 | 416 |
| Black Pearl（黑珍珠） | 刀面整体偏暗紫、近黑，可见变彩 | 417 |

爪子刀 P4 即使恰好在展示面露出大片蓝色，涂装编号仍是 421。蓝宝石 Sapphire 的编号是 416。光照会影响截图色感。比较成交时应先按刀型和相位筛选，再看同相位的模板和磨损。[爪子刀各相位实物图鉴](https://csgoskins.gg/items/karambit-doppler) · [各相位检视图与编号对照](https://skinsviewer.com/guides/doppler-phases)

## 伽马多普勒的绿宝石 Emerald 怎么认 { #section-3 }

伽马多普勒（Gamma Doppler）有自己的 P1–P4，相位配色多见绿色、青色和深色纹路。绿宝石（Emerald）是这个系列中整体呈浓绿色的独立涂装。以爪子刀为例，绿宝石的涂装编号为 568，伽马 P2 为 570。即使一把伽马 P2 的展示面恰好很绿，也应按 P2 查询同类成交。普通多普勒里的红宝石、蓝宝石和黑珍珠归在另一组。[爪子刀伽马多普勒图鉴](https://csgoskins.gg/items/karambit-gamma-doppler) · [相位与编号对照](https://skinsviewer.com/guides/doppler-phases)

## 渐变之色 Fade 的百分比是什么意思 { #section-4 }

渐变度（Fade %）是社区根据**武器型号和模板号**描述渐变色带展开程度的指标。以开源计算器为例，它把同型号模板映射到 80%–100% 的刻度。标为 99% 的渐变之色表达的是这个模板在该刻度上的位置。磨损值 float 另行读取，99% 也不能解读为刀面恰有 99% 的像素着色或有 99% 的掉落概率。比较两个报价时，先统一刀型与计算工具，再看具体百分比、磨损和近期成交。不同工具的算法和显示精度可能不同。[渐变度计算器作者的算法说明](https://github.com/cs2specialist/fade-calculator#-frequently-asked-questions)

## 表面淬火的蓝顶和蓝宝石有什么区别 { #section-5 }

玩家说的 AK-47「蓝顶」，通常指**表面淬火（Case Hardened）**的模板让蓝色集中在机匣顶盖。社区也把显眼部位大面积呈蓝色的淬火图案称为 Blue Gem。举例说，AK-47 的模板号 661 是有实物图可对照的蓝顶。刀具另看该刀型的展示面和反面，同一个数字不能跨型号套用。分级表中的 Tier 代表作者采用的标准。比较这类饰品应记录型号、模板号、顶盖蓝区和磨损，分开看挂牌与实际成交。多普勒的蓝宝石 Sapphire 则由涂装编号识别。[AK-47 淬火模板作者图鉴](https://steamcommunity.com/sharedfiles/filedetails/?id=2941982575)

## 大理石渐变的冰火 Fire & Ice 怎么看 { #section-6 }

大理石渐变（Marble Fade）的基础色包括红、蓝、黄。「冰火」（Fire & Ice）是社区对特定配色模板的称呼。以爪子刀为例，检视时看展示面刀刃：典型冰火以红蓝相接、看不到明显黄色为特征。看似冰火但刀尖露黄，社区图鉴会另列为 Fake Fire & Ice。作者还按红色分布区分 Max 等级。这种排序只适用于对应刀型和图鉴。比较同类成交，应同时核对模板号、展示面和磨损。普通渐变之色使用的 Fade % 是另一套判断方法。[爪子刀大理石渐变的冰火与近似模板实物对照](https://steamcommunity.com/sharedfiles/filedetails?id=2946977801)

## 四连印花如何摆放，贴完还能移动或刮回来吗 { #section-7 }

「四连」（4x craft）通常指同一把武器贴了四张同款印花。Valve 在 **2024-02-06** 加入自由摆放和旋转，每把可贴印花的武器最多 **5 张**。在确认贴上之前调整位置和角度，贴好后位置固定。查看四连时，逐张核对款式、位置、重叠和刮损。四张未使用印花的单价之和不能直接算作整枪溢价。[Valve 2 月更新](https://steamcommunity.com/games/CSGO/announcements/detail/4064004264605234736) · [Steam 印花帮助](https://help.steampowered.com/en/faqs/view/3A24-96AB-AE41-1039)

**2024-10-02 武库更新**加入刮损程度选择。新贴时可预设磨损，已贴印花可用刮损滑杆预览效果。确认以后，单张印花的刮损只能增加。彻底移除会销毁该印花，不能回到库存再次使用。刮印花只改变所选贴纸，武器的磨损值 float 保持原值。[Valve 武库更新说明](https://steamcommunity.com/games/CSGO/announcements/detail/4674264042199559951) · [Steam 印花帮助](https://help.steampowered.com/en/faqs/view/3A24-96AB-AE41-1039)

## 武器箱、地图收藏品、纪念包和纪念品怎样区分 { #section-8 }

| 名称 | 从物品详情确认什么 | 实例 |
|---|---|---|
| 武器箱（Weapon Case） | 容器有自己的物品清单，系列名可用于查清单 | 千瓦武器箱（Kilowatt Case）发布时收录 17 款社区武器涂装，另列稀有特殊物品。 |
| 收藏品（Collection） | 一组涂装的归属。同组物品还可以有不同品质 | 「2021 荒漠迷城收藏品」是地图收藏品的名称。 |
| 纪念包（Souvenir Package） | 历届部分 Major 的赛事容器，标有届次及对应地图收藏品 | 2024 哥本哈根 Mirage 纪念包对应 2021 荒漠迷城收藏品。 |
| 纪念品（Souvenir） | 查武器自身的纪念品品质、赛事信息及已有印花 | 普通枪手贴赛事金贴仍属普通品质。旧届纪念包产出的武器可以带有赛事相关金贴，组合随届次变化。 |

辨认一把写着「荒漠迷城收藏品」的枪时，先核对收藏品、品质两个字段，再看届次和印花。只看到地图名或金贴都不足以确认纪念品身份。[Valve 千瓦武器箱公告](https://steamcommunity.com/games/CSGO/announcements/detail/4064004264605234736) · [Steam 的哥本哈根 Mirage 纪念包条目](https://steamcommunity.com/market/listings/730/G18BF263004) · [Valve 对斯德哥尔摩 2021 纪念包的说明](https://blog.counter-strike.net/2021/10/35800/)

## 2026 科隆 Major 如何把已有武器制成纪念品 { #section-9 }

Valve 在 2026 科隆 Major 公布了 Souvenir-O-Matic。按该届规则，选择库存中的普通或纪念品品质武器、已结束的比赛以及当场的一名选手，预览后可将武器永久转换为纪念品。转换会移除原有印花，应用对应的金色队标、选手签名和地图印花。这条官方转换路径与手动贴金贴、旧届地图纪念包各有不同，核对其他赛事时应查对应届次公告。[Valve 科隆 Major 纪念品 FAQ](https://www.counter-strike.net/newsentry/672869045073084948)

## 常见问题 { #section-10 }

**只知道是崭新爪子刀，怎么找可比成交？** 在游戏内检视涂装编号、模板号和 float。以多普勒为例，先在涂装图鉴查清相位，再用 CSFloat 或 BUFF 可见的交易记录核对同刀型、同相位、相近磨损的成交日期与币种。若只有挂牌或相差很大的个例，现有数据不足以定出可靠溢价。

**四连枪上一张刮花了，能换位置遮住吗？** 已贴印花位置固定，刮损只能增加。检视时看那张贴纸在持握视角还剩多少图案。其余三张可逐张查看。移除贴纸会将它销毁。[Steam 印花帮助](https://help.steampowered.com/en/faqs/view/3A24-96AB-AE41-1039)

## 相关资源
- [csgoskins.gg](https://csgoskins.gg) — 饰品价格对比与历史查询站
- [CSFloat](https://csfloat.com) — 以磨损值（Float）数据库见长的 P2P 市场（前身 Swap.gg）
- [网易BUFF](https://buff.163.com) — 网易旗下的国内主流 CS2 饰品交易所
- [Steam 客服与交易规则](https://help.steampowered.com) — Steam 官方客服中心（交易/市场/退款规则）
