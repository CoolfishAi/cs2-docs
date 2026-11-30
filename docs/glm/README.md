# 2026 年 11 月初期调研原件

本目录保存 CS2 知识库初期调研的三个历史输入快照，供复现合并过程和追溯原始措辞。维护者在 [overrides.yaml](../../data/overrides.yaml) 记录资源修正，在 [content](../../content/) 和 [facts.yaml](../../data/facts.yaml) 维护带核验日期的现行说明。

| 文件 | 在项目中的用途 |
| --- | --- |
| CS2游戏知识库资源全景梳理.docx | 追溯初期调研的章节、观点和遗漏 |
| CS2知识库资源扩充清单.xlsx | 合并脚本读取的表格来源 |
| CS2知识库资源条目集.docx | 合并脚本读取的条目来源 |

## 已知差异

- 原材料列有完美平台会员 19 元/月。查阅资源目录的完美平台条目和事实记录 `fact-wanmei-free`，引用时核对日期与平台公告。
- 旧文将 Steam 新设备交易限制概括为 15 天。新设备登录、首次启用令牌和移除令牌各有适用条件，见[账号安全说明](../../content/trading/02-steam-rules-and-account-safety.md)及 `fact-steam-guard-limits`。
- 《全景梳理》遗漏 2026 年 6 月科隆 Major。补录位置为[更新年表](../../content/history/01-update-timeline.md)及 `fact-major-2026-cologne`。

外部检索器请将 `docs/glm/` 排除在索引之外，读取构建生成的 [corpus.jsonl](../../build/corpus.jsonl)。Wiki 发布入口为 `build/wiki/`。三份原件继续保存在版本库中，修改资源时按[项目规则](../../AGENTS.md)写入覆盖文件后重新生成。
