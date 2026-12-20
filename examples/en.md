# 12Q in practice

[Home](../README.en.md) · [简体中文](zh-CN.md)

These fictional examples show how to change one condition, request a deliverable, and practice one question at a time. The final case takes a pricing decision from 12 candidates to four questions and one priority.

## 1. Product planning · Twelve requests

> /12q Three sales reps passed along 12 requests for bulk export. Should we add it to the next sprint?

<!-- four -->
**L1 Explain it** · Sales — What distinguishes a slow export from one that blocks a customer deadline? *First principles × customer jobs*

**L2 Do it** · AI — Can you group the 12 requests by customer, list blocked tasks and workarounds, and link each claim to a source request? *Structured breakdown × account deduplication*

**L3 Coach me** · Me — If this feature delayed a promised delivery by a week, would I still put it first? *Counterfactual × opportunity cost*

**L4 Make it reusable** · Team — What evidence should trigger an urgent roadmap review the next time similar requests pile up? *Transfer × roadmap review*

**Start with L2**. If several customers face imminent deadlines without workarounds, assess the cost of interrupting the sprint. If one customer followed up repeatedly and has a workaround, help them export now. Keep unidentified accounts separate.

Say ‘Show all twelve’ or pick a question to explore.
<!-- end -->

**Follow-up** — “Change one condition. What if only one customer is blocked?”

**Coach** — Assuming the deadline and lack of workarounds stay the same, would a single blocked account still justify interrupting the sprint?

## 2. Analytics · Should we run the promotion again?

> /12q Last week 20 of 100 visitors bought something. During this week's promotion 30 of 200 did. Should we repeat it?

<!-- four -->
**L1 Explain it** · Analyst — With ten more buyers but conversion down from 20% to 15%, which measure fits our goal? *Feynman technique × conversion rate*

**L2 Do it** · AI — Can you build a two-week comparison that separates observed changes from missing evidence about the promotion? *Backward planning × comparative analysis*

**L3 Coach me** · Me — If a comparable store without a promotion also gained ten buyers, would I approve the same budget? *Counterfactual × comparison group*

**L4 Make it reusable** · Team — Which goal and comparison group should we record before our next promotion to guide the repeat decision? *Feedback loop × experimental design*

**Start with L1**. For buyer growth, check the change against similar stores. For conversion, investigate the five-point drop by traffic source. These two totals alone cannot establish causality.

Say ‘Show all twelve’ or pick a question to explore.
<!-- end -->

**Follow-up** — “Do L2 now.”

| Measure | Prior week | Promotion week | Change |
|---|---:|---:|---:|
| Visitors | 100 | 200 | +100 |
| Buyers | 20 | 30 | +10 |
| Buyers ÷ visitors | 20% | 15% | −5 percentage points |

We still need an objective, a comparable period or store without the promotion, and other factors affecting traffic. For profit, add costs and margins. The totals cannot identify orders, returning buyers, or incremental lift.

## 3. Writing · One question at a time

> /12q My AI-assisted essays get more views but sound less like me. Just one question.

<!-- one -->
Which sentence in your latest widely read piece made you think, “I would never say that”?
<!-- end -->

**Me** — “What sets you apart is your ability to define the problem.” I agree, but I wouldn't put it that way.

**Coach** — The claim feels right and the tone feels off. How would you tell a friend about it over coffee?

**Me** — “We spent two hours debating speed before realizing our customer just wanted to skip a form.” Make it reusable.

**Candidate rule**

- **Trigger** — A draft contains a line that sounds like an aphorism.
- **Ask** — Can I recall an incident I witnessed?
- **Yes** — Start with what happened, then decide if the summary adds anything.
- **No** — Narrow the claim or cut it.
- **Exception** — Attribute someone else's story. Keep their perspective distinct from yours.

<a id="pricing"></a>
## 4. Enterprise AI research software · Should we charge by the seat?

> /12q We're pricing our AI research software for enterprise teams. Each operator needs a paid seat. Anyone can read reports for free. Should we charge by the seat alone?

### Standard reply

One assumption needs testing. We don’t yet know how closely operator count tracks the value customers get from research.

<!-- four -->
**L1 Explain it** · Customer — From requesting research to acting on a report, who needs to run the software and who only reads the results? *First principles × user roles*

**L2 Do it** · AI — Can you compare annual bills for two and ten seats at the same rate, using variables for unknown costs? *Backward planning × unit economics*

**L3 Coach me** · Me — If two operators could produce the same reports at the same quality as ten, would I still charge by the seat alone? *Counterfactual × value metric*

**L4 Make it reusable** · Team — At renewal, what change in seat count versus reports the customer acted on should trigger a pricing review? *Feedback loop × renewal analysis*

**Start with L3**. If lower seat revenue is acceptable, check whether two seats cover service costs. If it isn't, compare a seat-only quote with one including a base fee for the same work. The drop in operator count is hypothetical.

Say ‘Show all twelve’ or pick a question to explore.
<!-- end -->

### Follow-up — “Show all 12 candidates.”

A star marks the question chosen at each level. **Start with L3c** to test the billing unit.

| ID | Question | Methods | Pick |
|---|---|---|:---:|
| L1a | With the same operator count, which research outcome would justify paying more? | First principles × value-based pricing | |
| L1b | From requesting research to acting on a report, who needs to run the software and who only reads the results? | First principles × user roles | ★ |
| L1c | Which costs increase when the same customer runs one more study? | Structured breakdown × marginal cost | |
| L2a | Can you compare annual bills for two and ten seats at the same rate, using variables for unknown costs? | Backward planning × unit economics | ★ |
| L2b | Can you draft two quotes for the same work, one with a base fee, and ask a buyer which they would approve? | Minimum viable experiment × quote comparison | |
| L2c | If we can interview only two companies this week, how can we find similarly sized teams with different research frequencies? | Theory of constraints × segmentation | |
| L3a | What trial data would overturn my assumption that customers with more seats get more value? | Falsification × usage data | |
| L3b | If we charged per task, which exploratory studies would customers drop first? | Second-order thinking × usage pricing | |
| L3c | If two operators could produce the same reports at the same quality as ten, would I still charge by the seat alone? | Counterfactual × value metric | ★ |
| L4a | At renewal, what change in seat count versus reports the customer acted on should trigger a pricing review? | Feedback loop × renewal analysis | ★ |
| L4b | When we introduce a new tier, which high-usage, low-seat example should we test for losses? | Mistake-proofing × cost testing | |
| L4c | Before reusing this model for another product with free readers, which difference in user roles should we check? | Transfer × access design | |

**Why these four?** L1b distinguishes operators from beneficiaries. L2a works before we have a price list. L3c tests the billing unit by changing operator count while holding output constant. L4a gives the team a way to revisit that choice at renewal.

### Follow-up — “Look at this from procurement’s side. What am I missing?”

**Budget approval.** Even if researchers like usage pricing, procurement might need an annual cap. Ask the buyer, “If usage is unpredictable, what spending limit would you need to approve the deal?” A hard limit calls for a quote with a cap and explicit overage terms. With a flexible budget, check who approves extra spend.
