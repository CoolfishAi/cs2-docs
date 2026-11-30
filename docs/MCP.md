# 在本地客户端接入 CS2 知识库

客户端通过标准输入输出（stdio）启动一个 Python 子进程。服务按脚本位置定位仓库，结构化查询读取本地 YAML 和 JSON，混合检索使用与命令行相同的语料、模型和索引。传输方式见 [MCP 官方 Python SDK 文档](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/client/transports.md)。

## 准备数据和模型

在仓库根目录使用 Python 3.12 虚拟环境。以 Windows PowerShell 为例。

```powershell
.venv/Scripts/python -m pip install -r requirements-mcp.txt
.venv/Scripts/python scripts/build.py
.venv/Scripts/python scripts/search.py "Mirage 的 VIP 在哪里" -k 1
```

最后一条命令会校验或构建本地索引，并运行一次真实模型推理。首次准备缺少的 BGE 模型文件时需要联网，缓存默认位于当前用户的 `~/.cache/cs2-docs/`。依赖、索引和模型准备好后即可离线运行。结构化查询可以单独使用，只有第一次混合检索会加载模型。

## 配置 mcp_config.json

将以下条目合并到客户端已有的 `mcpServers` 对象。示例使用本仓库的 Windows 绝对路径。请按实际安装位置调整解释器及脚本路径。macOS 和 Linux 使用 `.venv/bin/python`。

```json
{
  "mcpServers": {
    "cs2-kb": {
      "command": "D:/CoolfishAi/cs2-docs/.venv/Scripts/python.exe",
      "args": ["D:/CoolfishAi/cs2-docs/scripts/mcp_server.py"]
    }
  }
}
```

模型缓存在自定义位置时，在 `cs2-kb` 条目内添加 `"env": {"CS2_MODEL_CACHE": "D:/models/cs2-docs"}`，与准备模型时的设置保持一致。保存配置并重启客户端，或使用客户端的重新连接功能。列出工具后可先调用 `lookup_weapon`，传入 `{"name":"AK-47"}`，再用 `search_cs2_kb` 验证检索。

## 工具和结果

| 工具 | 参数示例 | 结果 |
| --- | --- | --- |
| `search_cs2_kb` | `{"query":"大狙多少钱","top_k":3,"category_filter":"weapon"}` | BGE 语义排名与 TF-IDF 字符 bigram 排名通过 RRF 融合。命中带有 ID、正文、分数、来源路径及语料元数据。 |
| `lookup_weapon` | `{"name":"大狙"}` | 中英文名称、俗称或条目 ID 对应的游戏数据，涵盖枪械、投掷物及装备。 |
| `lookup_map_callouts` | `{"map_name":"de_mirage"}` | 地图及其中英报点、别名、位置描述和地图池口径。 |
| `get_vrs_ranking` | `{"region":"asia","limit":3}` | 区域榜的队伍、积分、阵容、快照日期和 Valve 来源提交。支持 `global`、`europe`、`americas`、`asia`，默认全球前 10，limit 可取 1–30。 |
| `lookup_resource` | `{"query":"FACEIT"}` | 名称、别名或 ID 匹配的本地资源记录，保留条目自带的核验状态与风险提示。 |

工具返回结构化对象，匹配行存于 `results`。名称查询优先精确匹配，其次返回包含查询词的全部名称或别名。无匹配时返回空数组，空白输入、无效赛区或超出范围的条数会返回工具错误。

`search_cs2_kb` 默认返回 3 条，`top_k` 可取 1–20。`category_filter` 可省略，也可填片段类型（如 `map`、`vrs`）、资源分类（如 `risky`）、数据类别（如 `rifle`）或文章场景（如 `esports`）。筛选在截取条数之前进行。RRF 分数用于对同一次查询的命中排序。

武器、地图及排名的 `as_of` 和 `sources` 来自各自主数据文件，`source_path` 相对于仓库根目录。搜索结果还保留带 Wiki 锚点的 `meta.path`。术语表未记录独立核验日期时，检索命中的 `as_of` 为 `null`。资源的 `as_of` 沿用原始记录，可能仅精确到月。对于高风险资源，两种查询均返回风险提示并省略推广文案、站点地址和域名形式的名称或别名。

服务在进程内按需缓存数据和索引。更新主数据后重新运行构建和检索准备命令，再重启 MCP 子进程，即可读取同一版本的语料和结构化数据。
