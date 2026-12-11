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
| 6b | routing rule of TD 2, customer-facing figure: 2-of-3 on P = {120b, 20b, qwen3.8-27b} for every family | 20 of 20 | 0 of 20 | 0 of 20 | - |

Line 6 is the rule of [reports/td2.md](../reports/td2.md), Step 3, "The rule". It gives one check per use;
for a customer-facing figure it is the 2-of-3 quorum on the declared panel P for every family, plus the
zero check on F2 and F2b (no model call). This is line 6b of Pair A's table
([configuration-table.csv](configuration-table.csv)); the internal-dashboard branch is line 6a, not used here.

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
(gpt-oss-120b 0.33 / 0.71, gpt-oss-20b 0.17 / 0.36, qwen3.8-27b 0.80 / 4.00 USD per million tokens,
Groq, 2026-12-02). The call costs are equal to the column `api_equivalent_per_question_usd_ex_tax` of
Pair A's table (0.00019847, 0.00039738, 0.00167337), rounded to 6 decimals. The real spend is a
separate column of that table and is never added: N/A for every line with a Groq call (no dated proof of
the free plan in the repository).

| Line | Calls / question (USD) | Errors part | Abstentions part | Total / question (USD) |
|---|---|---|---|---|
| 1 gpt-oss-20b alone | 0.000198 | 2 of 20 x 200 = 20.00 | 0 | 20.000198 |
| 2 gpt-oss-120b alone | 0.000397 | 0 | 0 | 0.000397 |
| 5 2-of-3 of the day | N/A (day model: no paid route) | 0 | 0 | N/A (known subtotal 120b + 20b on the 20 questions: 0.01191698, not the cost of the line) |
| 6b routing rule, customer branch | 0.001673 | 0 | 0 | 0.001673 |
| 4 2-of-3 TD 2 | N/A (north-mini-code: no paid route) | 0 | 5 of 20 x 2 = 0.50 | N/A |

## Recommendation

**Line 6b, the routing rule for a customer-facing figure, with its check: the 2-of-3 quorum on P for
every family and the zero check on F2/F2b. When P abstains, no model figure is shown: the figure goes to
the deterministic recomputation (`td2/recompute.py`) or to a person.**

- Among the lines with a quorum on every question, it has the lowest total cost per question that can be computed (0.001673 USD), with 0 of 20 wrong and 0 of 20 without answer.
- A figure shown to a customer needs a quorum or a deterministic check, for the fallback model too: in 6b every question goes to the three members of P, and a member that is unavailable stays in n and does not vote, so no single model, first or fallback, can show a figure on its own.
- Line 2 is cheaper (0.000397) but is one model with no check, which is not acceptable for a customer-facing figure. The difference, 0.001673 - 0.000397 = 0.001276 USD per question, is paid back as soon as line 2 is wrong on more than 0.001276 / 200 = 0.00064 % of the questions; our 0 of 20 cannot show a rate that low (95 % interval 0 % to 16.1 %, Wilson). Line 1 is ruled out by its 2 errors (20 USD per question).
- Line 5 gives the same 20 of 20 but its total is N/A (the day model has no documented paid route).

These frequencies are observations of this batch of twenty questions, not error rates of the models.
