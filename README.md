# Four Questions · 四层追问

**English** · [简体中文](README.zh-CN.md) · [Examples](examples/en.md) · [Tests](tests/README.md)

A bilingual Claude Code skill for the moment you have a decision to make and don’t know what to ask first.

![Four Questions — four lenses for one decision](assets/four-questions.svg)

```text
/four-questions Three sales reps forwarded 12 requests for bulk export. Should we put it in the next sprint?
```

> **L1 · Explain it** — What separates a slow export from a blocked delivery?
>
> **L2 · Do it** — Can we group the 12 requests by customer, link each to evidence and flag missing workarounds?
>
> **L3 · Coach me** — If this delayed a promised delivery by a week, would I still put it first?
>
> **L4 · Make it reusable** — What signal should trigger an urgent roadmap review next time?
>
> **Start with L2.** Several customers blocked near a deadline warrant an urgent review. Repeated reminders from one account with a workaround call for help with that export first.

The output is a starting point. Answer one question and the conversation follows your answer.

## Install in Claude Code

Run **one** command in a terminal. Use an empty destination. The repository root contains [SKILL.md](SKILL.md), so no package manager, build or setup script is needed.

**Personal** · available across projects

```sh
git clone https://github.com/openwhat007/four-questions.git ~/.claude/skills/four-questions
```

**Project only** · from your project root

```sh
git clone https://github.com/openwhat007/four-questions.git .claude/skills/four-questions
```

Start a fresh Claude Code session in your project and type `/four-questions` followed by your dilemma. For a shared repository, you can copy only `SKILL.md` into `.claude/skills/four-questions/` to avoid nesting a Git repository. [Claude Code skill locations](https://code.claude.com/docs/en/skills)

To update a personal clone, run `git -C ~/.claude/skills/four-questions pull --ff-only`. For a project clone, use its path instead. If you copied only the file, replace that copy manually.

## Why four levels?

| Level | What you want | A useful answer changes… |
| --- | --- | --- |
| L1 · Understand | Explain it | which two ideas you can now tell apart |
| L2 · Deliver | Do it | what you can ship or verify today |
| L3 · Grow | Coach me | which judgment you can make yourself |
| L4 · Build a system | Make it reusable | what you check the next time this happens |

No fixed order. The skill picks the question whose answers point to different next steps. A missing detail stays unknown until there’s evidence.

## Try a conversation

```text
/four-questions My essays get more views but sound less like me. Just one question.
```

After you answer, try “Change one condition”, “What am I missing?”, “Do L2 now” or “Make it reusable”. These are follow-up messages, not additional commands. The rule card stays in the conversation unless you save it.

[Three walkthroughs](examples/en.md) · [Test instructions](tests/README.md) · [MIT license](LICENSE)

Contributions are welcome. A useful issue includes an anonymized prompt, the question you got, and the decision it failed to clarify.
