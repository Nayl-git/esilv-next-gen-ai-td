# TD 3, Step 2: outcomes and decision (Pair B)

Reproduce from the root of the repository: `python td3/outcomes.py` (first case) and
`python td3/outcomes.py --modified` (modified case of the day). The script reads
`traces-td1.csv`, `td3/traces-day-model.csv`, `reference-td1.csv` and `td3/day-prices.csv`,
and runs the group's `Orchestrateur.vote_k_sur_n` (skeleton-multi-llm-en.py). The vote never
reads the reference: the comparison comes after each decision. For each model the last attempt
of each question is used (highest `attempts`).

The day model is `openrouter:inclusionai/ling-3.0-flash-sante:free` (nature `replay`).
Its twenty lines are added to the trace table for line 5.

## Outcomes of the six configurations (data of the day)

| Line | Configuration | Right | Wrong | No answer | Which questions |
|---|---|---|---|---|---|
| 1 | gpt-oss-20b alone | 18 of 20 | 2 of 20 | 0 of 20 | wrong: C02, C11 (age window) |
| 2 | gpt-oss-120b alone | 20 of 20 | 0 of 20 | 0 of 20 | - |
| 3 | day model alone | 18 of 20 | 2 of 20 | 0 of 20 | wrong: C18 (25290), C19 (0) |
| 4 | 2-of-3 TD 2 {120b, north-mini-code, qwen3.8-27b} | 15 of 20 | 0 of 20 | 5 of 20 | abstains: C09, C10, C16, C17, C19 |
| 5 | 2-of-3 of the day {120b, 20b, day model} | 20 of 20 | 0 of 20 | 0 of 20 | - |
| 6 | routing rule of TD 2 (first model of each family) | 20 of 20 | 0 of 20 | 0 of 20 | F1, F3, F4 on gpt-oss-20b; F2, F2b on gpt-oss-120b |

Line 5: the two errors of gpt-oss-20b (C02, C11) and the two errors of the day model
(C18, C19) are never on the same question, so each one is outvoted by the two other members.
An abstention is not a detected error: line 4 abstains on 5 questions, it does not "find" 5 errors.

## The use case

**A figure shown to the customer** (for example the revenue of a period, displayed in the customer's space).

- Cost of an error: **200 USD** (a wrong figure shown to a customer: complaint, correction, loss of trust).
  Origin: the value of the worked example of Lecture 3, slide 33; in a company the business gives it.
- Cost of an abstention: **2 USD** (a person computes the figure by hand, a few minutes of work).
  Origin: same slide; also a hypothesis of ours.

## Total cost per question

`total = calls per question + (wrong / 20) x 200 + (no answer / 20) x 2`, prices of the day
(gpt-oss-120b 0.33 / 0.71, gpt-oss-20b 0.17 / 0.36 USD per million tokens, Groq, 2026-12-02).
The call costs must be equal to Pair A's table: check them before the commit.

| Line | Calls / question (USD) | Errors part | Abstentions part | Total / question (USD) |
|---|---|---|---|---|
| 1 gpt-oss-20b alone | 0.000198 | 2 of 20 x 200 = 20.00 | 0 | 20.000198 |
| 2 gpt-oss-120b alone | 0.000397 | 0 | 0 | 0.000397 |
| 5 2-of-3 of the day | N/A (day model: no paid route) | 0 | 0 | N/A (known subtotal 120b + 20b: 0.000595) |
| 6 routing rule | 0.000265 | 0 | 0 | 0.000265 |
| 4 2-of-3 TD 2 | N/A (north-mini-code: no paid route) | 0 | 5 of 20 x 2 = 0.50 | N/A |

## Recommendation

**Line 6, the routing rule, with its customer-figure check: a deterministic recomputation
(`td2/recompute.py`) of every figure before it is shown, and the zero check on F2/F2b.**

- On this batch it has the lowest total cost per question that can be computed (0.000265 USD), with 0 of 20 wrong and 0 of 20 without answer.
- A figure shown to a customer needs a quorum or a deterministic check, for the fallback model too: the recomputation does not depend on which model answered, so it also covers the fallback gpt-oss-120b.
- Line 2 is close (0.000397) but is one model with no check; line 1 is ruled out by its 2 errors (20 USD per question).
- Line 5 gives the same 20 of 20 but its total is N/A (the day model has no documented paid route), and it calls three models per question.

These frequencies are observations of this batch of twenty questions, not error rates of the models.
