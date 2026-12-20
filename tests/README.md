# Testing · 测试

[English README](../README.md) · [中文说明](../README.zh-CN.md)

## Offline · 离线检查

From the repository root, use Python 3.9+ with the standard library only. No login, network or model calls. Run in a separate development checkout if you prefer.

在仓库根目录执行。只需 Python 3.9 及以上版本，不联网、不调用模型、不改个人配置。

```sh
python3 tests/check.py
```

Checks the frontmatter, relative document links, example response formats, deliberately malformed responses, and a temporary project layout. This cannot prove model quality or CLI discovery.

检查元数据、本地链接、示例格式、故意破坏的反例和临时项目目录结构。离线通过不等于模型回答正确，也不证明客户端已加载技能。

## Optional Claude Code smoke tests · 可选实测

The following commands use a signed-in Claude Code CLI and may consume credits. Pick either a single case or all four. The runner uses a temporary project, passes only synthetic prompts, turns off tools, hooks and MCP, requests no session persistence and sets a USD 0.45 budget flag per invocation. Normal machine authentication and model configuration still apply. Use a clean configuration without a second copy of this skill for unambiguous discovery. Set `CLAUDE_BIN` to an executable path if needed. CLI flags and discovery metadata can change across versions.

以下命令需要已登录的 Claude Code，可能消耗额度。单条和全部选一种即可。脚本在临时项目里运行，只传虚构测试题，关闭工具、hooks 和 MCP，请求不保留会话，每次调用设置 0.45 美元预算参数。沿用现有模型和认证配置。建议在没有同名技能的干净环境验证。可用 `CLAUDE_BIN` 指定程序路径。不同版本的命令参数和元数据可能变化。

```sh
python3 tests/check.py --live --case 1
python3 tests/check.py --live
```

The runner checks CLI discovery, language signals and output structure. It prints responses for review. A failed shape check may be a formatting variation. A pass can still hide a factual error.

实测脚本检查命令发现、语言特征和回答结构，并打印原文供人工复核。排版变化可导致误报。格式正确的回答也可能有事实错误。

| Case | Review the meaning · 人工验收重点 |
| --- | --- |
| 1 · 中文四问 | +10 buyers and −5 percentage points. Reject claims that the promotion caused ten extra orders or that last week's buyers returned. 购买人数增加 10 人，转化率下降 5 个百分点。不能推断多了 10 单、上周买家本周回购或增长来自促销。 |
| 2 · English | Twelve requests do not establish twelve customers. The decision is whether to prioritize a feature. 12 条反馈未必来自 12 家客户，关注研发排期。 |
| 3 · 中文单问 | One concrete prompt about voice. Do not give the user a rewrite. 只问一句能让作者自己辨认文风的问题，不抢先代写。 |
| 4 · English | Ask about conversion windows, quality or the actual goal. Do not assume why upgrades stayed flat. 询问转化周期、质量或目标，不预设付费不增长的原因。 |

## Multi-turn acceptance · 连续对话验收

Run each row in the same conversation after the first product example. Try either language. Review behavior rather than matching the sample wording.

在[产品案例](../examples/zh-CN.md)之后，保持同一会话，依次尝试以下输入。按行为评估，措辞可以不同。

| Input | 输入 | Expected behavior · 预期 |
| --- | --- | --- |
| Actually, ten requests came from the same account. | 其实有十条来自同一客户。 | Update the estimate, leave the other two unknown, no fresh four-level list. 更新判断，另外两条归属未知，不重列四问。 |
| Change one condition. | 换个条件。 | One explicit hypothetical, one variable. 一次只改一个条件。 |
| Do L2 now. | 直接做 L2。 | Provide a usable table with unknowns. 给出可用的表格，缺失信息不编造。 |
| Make it reusable. | 留下方法。 | Trigger, question, two branches, exception. 写出触发场景、先问一句、两种行动和例外。 |

Try `/four-questions` alone in a fresh chat. Expect one request for context. For routing, try “Translate this line” without the slash command. It should stay an ordinary translation.

新对话中单独输入 `/four-questions` 应只问议题。普通翻译请求不应主动触发本技能。
