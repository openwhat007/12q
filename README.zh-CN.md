# 四层追问 · Four Questions

[English](README.md) · **简体中文** · [案例](examples/zh-CN.md) · [测试](tests/README.md)

手头有个难题，却不知道先问什么？这个 Claude Code 技能会从四个角度各提一问，再选出最可能改变你下一步行动的那一句。

![四层追问，一件事的四个角度](assets/four-questions.svg)

```text
/four-questions 三位销售转来了 12 条批量导出需求，下个迭代要排进去吗？
```

> **L1 讲给我听**　“导出很慢”和“客户无法按时交付”有什么区别？
>
> **L2 帮我做完**　能把 12 条反馈按客户去重，标出原始出处和有没有替代办法吗？
>
> **L3 陪我练习**　如果插入这个功能会让已承诺的项目延期一周，我还会把它排第一吗？
>
> **L4 留下方法**　下次集中收到同一功能的反馈，什么信号值得我们打断排期？
>
> **先问 L2**。如果多家客户交付在即又没有替代办法，优先评估插队成本。如果主要是同一位客户催促且有临时办法，先帮他完成导出。

只需回答其中一句，AI 会顺着你的回答继续。

## 安装到 Claude Code

在终端里**任选一条命令**，目标目录应为空。项目根目录有 [SKILL.md](SKILL.md)，无需额外安装脚本或运行时依赖。

**个人使用** · 所有项目可用

```sh
git clone https://github.com/openwhat007/four-questions.git ~/.claude/skills/four-questions
```

**仅当前项目** · 在项目根目录执行

```sh
git clone https://github.com/openwhat007/four-questions.git .claude/skills/four-questions
```

在项目里新开一个 Claude Code 会话，输入 `/four-questions` 并附上问题。团队项目也可以只把 `SKILL.md` 放进 `.claude/skills/four-questions/`，避免嵌套 Git 仓库。[Claude Code 技能目录说明](https://code.claude.com/docs/en/skills)

个人版更新命令为 `git -C ~/.claude/skills/four-questions pull --ff-only`。项目版请换成对应目录。如果只复制了文件，更新时手动替换即可。

## 四层分别练什么？

| 层次 | 使用方式 | 好问题带来的变化 |
| --- | --- | --- |
| L1 获取知识 | 讲给我听 | 能分清原先混在一起的两个概念 |
| L2 完成任务 | 帮我做完 | 产出今天能用、可以核验的成果 |
| L3 提升认知 | 陪我练习 | 保留一次自己做判断的机会 |
| L4 构建系统 | 留下方法 | 留下一条下次还能验证的规则 |

四层没有固定顺序。哪一个问题的不同答案最能改变下一步，就从哪里开始。缺少证据时保留未知。

## 试一轮对话

```text
/four-questions 用 AI 写稿后，阅读量上去了，文章却越来越不像我。只问一句。
```

回答后可以继续说“换个条件”“我漏了什么”“直接做 L2”或“留下方法”。这些都是自然语言，不用再输命令。生成的规则卡留在当前对话里，可自行保存。

[三个完整案例](examples/zh-CN.md) · [如何测试](tests/README.md) · [MIT 许可](LICENSE)

欢迎反馈。提 Issue 时，请提供脱敏后的问题、AI 给出的追问，以及这个追问没能帮你厘清的选择。
