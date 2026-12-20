# 12Q · Twelve Questions

[简体中文](README.md) · **English** · [Install](#install) · [20 thinking methods](references/methods.md) · [Examples](examples/en.md) · [Tests](tests/README.md)

**We tend to ask AI only the questions we already know how to ask.**

We can usually describe what’s hard. It’s much harder to see which angles we’ve missed or which questions might change our minds. Even a powerful AI can end up working within the limits of our first question.

A single problem offers four opportunities. The first two levels help us **understand and solve the problem**. The next two help us **develop our judgment and improve the system we’ll use next time**.

<picture>
  <source media="(max-width: 640px)" srcset="assets/lenses-mobile.svg">
  <img src="assets/lenses.svg" width="100%" alt="L1 Understand. What am I missing? L2 Deliver. What can I do now? L3 Grow. Where could I be wrong? L4 Build a system. What will help next time?">
</picture>

**The four levels guide what to ask. Thinking methods guide how to ask it.** Socratic questions challenge a judgment, first principles bring us back to basic facts, and the 5 Whys help trace a cause. Each can stand alone or work across levels.

**12Q** is a bilingual Claude Code skill. It draws on [20 thinking methods](references/methods.md) and adds expertise specific to your problem. One conversation can give you **new knowledge, a concrete result, better judgment and a practice you can reuse**.

**One dilemma → 12 candidates → 4 picks → 1 question to ask first**

## Pricing example · Should we charge per seat at all?

Sales suggests charging per seat for an enterprise AI research tool. Asking “How much per seat?” already assumes seats are a good measure of value. Change one condition.

> If two people could now do the work of ten, would seat count still be a good measure of value?

Give 12Q the original dilemma.

```text
/12q We're building an enterprise AI research tool. Sales wants per-seat pricing. Is that a good fit?
```

| Lens | What to ask | Methods |
| --- | --- | --- |
| **L1 Explain it** | Customer — Would you pay more for another login or another usable research report? | First principles × value metrics |
| **L2 Do it** | AI — Can you draft two quotes that vary only the billing unit and compare annual costs at the same workload? | Minimum viable experiment × quote testing |
| **L3 Coach me** | Me — If the same work took two people instead of ten, would I still charge per seat? | Counterfactual × seat pricing |
| **L4 Make it reusable** | Team — What signal would tell us that customer value and paid seats are drifting apart, triggering a pricing review? | Feedback loop × pricing review |

**Start with L3.** If customers value collaboration and permissions, test the value of another seat. If they value research output, compare usage and seat quotes for the same workload. Each choice calls for different evidence.

Try **“Show all twelve”** or **“Explore L1 and L3 together.”** [See how to pick four out of twelve when readers get free access →](examples/en.md#pricing)

## What does each level help with?

| Level | Ask yourself | Obstacle | How to tell the question helped |
| --- | --- | --- | --- |
| **L1 Understand** | What am I missing? | Gaps in knowledge | You can distinguish two similar ideas with your own example. |
| **L2 Deliver** | What can I do now? | Difficulty taking action | You have something to try and a way to check it. |
| **L3 Grow** | Where could I be wrong? | Blind spots in judgment | You can explain why a changed condition would or wouldn’t change your decision. |
| **L4 Build a system** | What will help next time? | Lessons that get lost | You know what signal should trigger a check or an action. |

Any level can lead. If scheduling depends on how many customers sent 12 requests, start with L2 and group the requests by account. If you're unsure whether frequency measures urgency, try L3 and test that judgment.

<a id="install"></a>
## Install or update

Choose one location and an empty destination. The skill follows your question's language unless you request another.

**Personal** · available across projects

```sh
git clone https://github.com/openwhat007/12q.git ~/.claude/skills/12q
```

**Project only** · from your project root

```sh
git clone https://github.com/openwhat007/12q.git .claude/skills/12q
```

Start a fresh Claude Code session in your project and type `/12q` followed by a dilemma. Follow up in plain language. [Claude Code skill locations](https://code.claude.com/docs/en/skills)

- **Updating a clone?** Run `git -C ~/.claude/skills/12q pull --ff-only` for a personal install. For a project clone, use `.claude/skills/12q` instead.
- **Manual install?** Download the [v2.1.0 skill bundle](https://github.com/openwhat007/12q/releases/download/v2.1.0/12q-v2.1.0.zip) and put the extracted `12q` directory under your chosen `skills/` directory. Keep [SKILL.md](SKILL.md) and [references/](references/) together for the v2 method library. No setup script or Python dependency is needed to use the skill.

### Moving from Four Questions v2.0

The repository is now `openwhat007/12q`. The new command is `/12q`. If you already have the original Git clone, skip the new install above. Check for local edits and make sure the destination is unused. Rename the existing skill folder from `four-questions` to `12q`, then run these commands inside the renamed folder.

```sh
git remote set-url origin https://github.com/openwhat007/12q.git
git pull --ff-only
```

For a manual install, move the old folder outside the skills directory before unpacking the new bundle. Start a fresh session and switch any saved prompts to `/12q`. The [v2.0.0 snapshot](https://github.com/openwhat007/12q/releases/tag/v2.0.0) remains available for the original command.

## How v2 works · Explore and narrow twice

The first pass chooses **how to think about the problem**. The second chooses **what to ask**.

![20 general methods and domain knowledge feed three questions per level. Check gaps, keep four, prioritize one.](assets/process.svg)

1. **Gather methods.** Identify the goal, facts, assumptions and constraints. Alongside [20 general methods](references/methods.md), the model brings in relevant mechanisms, theories, frameworks, practical rules or validation techniques for this domain and stage.
2. **Choose combinations.** Methods travel across levels. A counterfactual changes one condition. A value metric tells you which variable matters. Use one method when that suffices.
3. **Draft questions.** Standard mode explores three different angles per level. Then check what could still derail the decision if all twelve were answered. Add 1–3 candidates only for material gaps. For instance, usage fees might track value yet fail a fixed procurement budget.
4. **Select priorities.** Remove duplicates, generic prompts and untestable questions. Keep one per level. Recommend one **of those four** and show how two plausible answers lead to different actions. You can pick another or explore several together.

Selection favors decision impact (25%), insight and context fit (20% each), domain depth (15%), verifiability and actionability (10% each). These are adjustable priorities for model judgment. The skill doesn't report numerical scores.

### Twenty starting points, usable across levels

| Starting lens | General methods | Examples of domain knowledge |
| --- | --- | --- |
| Understanding | First principles, 5 Whys, Feynman technique, analogy, MECE | Learning transfer, conversion denominators |
| Action | Backward planning, Pareto, theory of constraints, minimum viable experiment, inversion | Quote testing, customer interviews |
| Judgment | Socratic questioning, falsification, counterfactuals, steelmanning, second-order thinking | Customer segments, usage pricing |
| Reuse | Systems thinking, feedback loops, leverage, abstraction and transfer, mistake-proofing | Quality sampling, regression tests |

Domain knowledge helps choose what to investigate. Check facts against evidence. Twelve tickets might come from one account. Ten more buyers cannot establish ten incremental orders caused by a promotion.

## Choose how far to go

| Say | What you get |
| --- | --- |
| “Quick pass” | Four questions selected from 4–8 candidates |
| Just describe the dilemma | Standard mode targets 12 candidates, shows four and recommends one |
| “Show all twelve” | Three per level, labeled L1a–L4c. Try “Explore L1b and L3a together.” |
| “Deep mode” | 5–8 questions across all four levels, selected from 16–20 |
| “Brainstorm” | 12–20 options to explore with a group |
| “Just one question. Coach me.” | One question at a time, with room to answer before advice |

Continue with “Why this question?”, “Switch lenses”, “Change one condition”, “What am I missing?”, “Do L2 now” or “Make it reusable”. No extra commands to memorize. Unseen alternatives may be reconstructed from the current conversation. Expand and save the list if you need a fixed record.

## Examples and tests

[Four walkthroughs](examples/en.md) cover sprint planning, promotion analysis, writing and enterprise pricing. The [test guide](tests/README.md) separates offline checks, optional live model calls and human review.

```sh
python3 tests/check.py
```

Contributions are welcome. Include an anonymized prompt, the question that missed the mark and what evidence would have changed the decision.

[简体中文](README.md) · [Method library](references/methods.md) · [MIT license](LICENSE)
