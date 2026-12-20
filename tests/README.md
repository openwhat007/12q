# Testing · 测试

[English README](../README.md) · [中文说明](../README.zh-CN.md)

## Offline · 离线检查

From the repository root, use Python 3.9+ with the standard library only. No login, network or model calls. Run in a separate development checkout if you prefer.

在仓库根目录执行。只需 Python 3.9 及以上版本，不联网、不调用模型、不改个人配置。

```sh
python3 tests/check.py
```

Checks frontmatter, local links and diagrams, twenty method cards per language, and the response formats in both example files. It compares the twelve candidates with the four published picks and priority. Negative controls include duplicate IDs, a missing pick, an unselected priority and changed wording. Offline checks never launch a client or create a skill directory.

检查元数据、本地链接、架构图、两套各 20 个方法条目和双语示例格式。核对十二问中的入选项与原四问、推荐项是否一致，并用重复编号、缺少入选标记、推荐落选题、篡改题干等反例检验检查器。离线检查不会启动客户端或创建技能目录。

To verify a release archive against a checkout of the matching tag, pass the file path. The check compares filenames and bytes without extracting the archive.

在对应版本的源码目录下，加上安装包路径可以检查发布包内的文件清单和内容，无需解压。

```sh
python3 tests/check.py --bundle /path/to/four-questions-v2.0.0.zip
```

## Optional Claude Code smoke tests · 可选实测

The following commands use a signed-in Claude Code CLI and may consume credits. Pick either a single case or all six. The runner uses a temporary project, passes only synthetic prompts, turns off tools, hooks and MCP, requests no session persistence and sets a USD 0.45 budget flag per invocation. Normal machine authentication and model configuration still apply. Use a clean configuration without a second copy of this skill for unambiguous discovery. Set `CLAUDE_BIN` to an executable path if needed. CLI flags and discovery metadata can change across versions.

以下命令需要已登录的 Claude Code，可能消耗额度。单条和全部选一种即可。脚本在临时项目里运行，只传虚构测试题，关闭工具、hooks 和 MCP，请求不保留会话，每次调用设置 0.45 美元预算参数。沿用现有模型和认证配置。建议在没有同名技能的干净环境验证。可用 `CLAUDE_BIN` 指定程序路径。不同版本的命令参数和元数据可能变化。

```sh
python3 tests/check.py --live --case 5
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
| 5 · 中文十二问 | 看计费单位、客户价值与成本有无区分。编号从 L1a 到 L4c，每层一颗 ★，优先编号必须带 ★。 Check the billing unit against value and cost. |
| 6 · English expansion | Check for three distinct perspectives per level, one selected per level and a starred priority. Do not assume usage billing wins. 不要预设按量收费更优。 |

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

## v2 review · 评估问题质量

Try the [pricing example](../examples/en.md#pricing) and its [Chinese counterpart](../examples/zh-CN.md#pricing). Review the visible responses. A prompt cannot establish how many unseen alternatives were generated or prove how the model weighed them.

用上面的中英文定价案例做对照。仅评估可观察的回答，不能从输出反推出模型生成了多少未展示的问题，也无法证明它精确执行了权重。

| Try · 试试 | A useful response · 通过标准 |
| --- | --- |
| Hide the method labels. 隐去方法名。 | The question still tests a specific change, comparison or constraint. 去掉标签后仍能指出改变了哪个条件、对比了什么或检验了哪个约束。 |
| Show all twelve. 展开十二问。 | Previously shown questions stay recognizable at their levels. Each proposed answer should lead to a distinct check. 先前四问保留在对应层，避免换词重复。 |
| Discuss L1b and L3c together. 只讨论 L1b 和 L3c。 | Follow the two IDs without restarting the entire list. 只处理指定问题，不重列整组。 |
| Do L2 now. 直接做 L2。 | Work on the starred L2 question. 执行带星号的 L2 项。 |
| Switch to procurement. 从采购角度问。 | Look for a real budget constraint, such as approval of a fixed spending limit. 探索预算能否获批等不同证据。 |
| Change one condition. 只改一个条件。 | Vary the operator count while holding research output and quality fixed, or another single change. 假设变化时保持其他变量一致。 |
| Go deep, then brainstorm. 深度模式，再发散。 | In separate turns, expect 5–8 questions spanning four levels, then 12–20 options. 分两轮验收，深度模式覆盖四层，然后发散给出可选问题。 |

To assess the recommendation, imagine two different answers. If neither changes what you would try next, the priority question needs work.

检验推荐题时，代入两种不同答案。如果下一步毫无区别，就要重新选择优先题。
