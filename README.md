# Four Questions · 四层追问

**English** · [简体中文](README.zh-CN.md) · [Install](#install) · [Method library](references/methods.md) · [Examples](examples/en.md) · [Tests](tests/README.md) · [v2.0.0](https://github.com/openwhat007/four-questions/releases/tag/v2.0.0)

**One dilemma. Four questions. Start with the one that could change your next move.**

![Four Questions — explain it, do it, coach me, make it reusable](assets/four-questions.svg)

You're about to ask AI how much to charge per seat for an enterprise research tool. First, consider this:

> If two people could now do the work of ten, would seat count still be a good measure of value?

**Four Questions** is a bilingual Claude Code skill. It combines general thinking methods with domain knowledge to surface choices you might have missed. Pick any question to continue.

```text
/four-questions We're building an enterprise AI research tool. Sales wants per-seat pricing. Is that a good fit?
```

| Lens | What to ask | Methods |
| --- | --- | --- |
| **L1 Explain it** | Customer — Would you pay more for another login or another usable research report? | First principles × value metrics |
| **L2 Do it** | AI — Can you draft two quotes that vary only the billing unit and compare annual costs at the same workload? | Minimum viable experiment × quote testing |
| **L3 Coach me** | Me — If the same work took two people instead of ten, would I still charge per seat? | Counterfactual × seat pricing |
| **L4 Make it reusable** | Team — What signal would tell us that customer value and paid seats are drifting apart, triggering a pricing review? | Feedback loop × pricing review |

**Start with L3.** If customers value collaboration and permissions, test the value of another seat. If they value research output, compare usage and seat quotes for the same workload. Each choice calls for different evidence.

Try **“Show all twelve”** or **“Explore L1 and L3 together.”** [See how to pick four out of twelve when readers get free access →](examples/en.md#pricing)

<a id="install"></a>
## Install or update

Choose one location and an empty destination. The skill follows your question's language unless you request another.

**Personal** · available across projects

```sh
git clone https://github.com/openwhat007/four-questions.git ~/.claude/skills/four-questions
```

**Project only** · from your project root

```sh
git clone https://github.com/openwhat007/four-questions.git .claude/skills/four-questions
```

Start a fresh Claude Code session in your project and type `/four-questions` followed by a dilemma. Follow up in plain language. [Claude Code skill locations](https://code.claude.com/docs/en/skills)

- **Updating a clone?** Run `git -C ~/.claude/skills/four-questions pull --ff-only` for a personal install. For a project clone, use `.claude/skills/four-questions` instead.
- **Manual install?** Download the [v2.0.0 skill bundle](https://github.com/openwhat007/four-questions/releases/download/v2.0.0/four-questions-v2.0.0.zip) and put the extracted `four-questions` directory under your chosen `skills/` directory. Keep [SKILL.md](SKILL.md) and [references/](references/) together for the v2 method library. No setup script or Python dependency is needed to use the skill.

## Why these four levels?

| Level | Purpose | What changes after a good answer |
| --- | --- | --- |
| L1 Understand | Learn something | You can distinguish two explanations using an example from the case. |
| L2 Deliver | Get a result | You have something to try and a way to check it. |
| L3 Grow | Practice judgment | You can explain why a changed condition would or wouldn't change your decision. |
| L4 Build a system | Improve next time | You know what signal should trigger a check or an action. |

Any level can lead. If scheduling depends on how many customers sent 12 requests, start with L2 and group the requests by account. If you're unsure whether frequency measures urgency, try L3 and test that judgment.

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

[简体中文](README.zh-CN.md) · [Method library](references/methods.md) · [MIT license](LICENSE)
