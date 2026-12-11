# TD 3, Step 5: the modified case of the day

The fact ([modified-case-en.md](modified-case-en.md)): **the provider withdrew `openai/gpt-oss-120b`**.
Every call to this model is refused before any answer: HTTP 404, no value, no token counter. No other
route serves this exact model. The prices of the day and the other models do not change. No model of the
five was replaced in TD 1, so the withdrawn model is the model of line 2.

The first table ([configuration-table.csv](configuration-table.csv)) and the first decision
([decision.md](decision.md)) are kept as they are at the commit of 15:30.

Reproduce from the root of the repository, no network call:

```
python td3/modified-case-calc.py                                   # writes td3/modified-case-table.csv and .md
python td3/outcomes.py --modified                                 # Pair B: outcomes and total cost per question
```

`modified-case-calc.py` reuses Pair A's `configuration-calc.py` unchanged (same configurations, same
`vote_k_sur_n`, same prices of the day). Only the traces change: every gpt-oss-120b line is removed, and each
question sent to gpt-oss-120b becomes one refused call (HTTP 404, in `attempts` and `access_failures`, no
token, cost 0, real spend 0 with the HTTP status as proof). A quorum keeps n = 3 and k = 2: the withdrawn
member stays in n and does not vote.

## 1. The new table

Full columns: [modified-case-table.csv](modified-case-table.csv); outcome per question:
[modified-case-table.md](modified-case-table.md).

| Line | Attempts | Access failures | Known usage | Coverage | API-equivalent / question (USD) | Right | Wrong | No answer |
|---|---|---|---|---|---|---|---|---|
| 1 gpt-oss-20b alone | 21 | 1 | 20 | 20/20 | 0.00019847 | 18 of 20 | 2 of 20 | 0 of 20 |
| 2 gpt-oss-120b alone | 20 | 20 | 0 | N/A (no call returned an answer) | 0.00000000 | 0 of 20 | 0 of 20 | 20 of 20 |
| 3 day model alone | 20 | 0 | 20 | 0/20 | N/A | 18 of 20 | 2 of 20 | 0 of 20 |
| 4 2-of-3 of TD 2 | 65 | 25 | 40 | 20/40 | N/A (known subtotal 0.02155040) | 10 of 20 | 0 of 20 | 10 of 20 |
| 5 2-of-3 of the day | 61 | 21 | 40 | 20/40 | N/A (known subtotal 0.00396938) | 16 of 20 | 0 of 20 | 4 of 20 |
| 6a routing rule, dashboard branch | 36 | 14 | 22 | 22/22 | 0.00058300 | 11 of 20 | 0 of 20 | 9 of 20 |
| 6b routing rule, customer branch | 66 | 26 | 40 | 40/40 | 0.00127599 | 12 of 20 | 0 of 20 | 8 of 20 |
| 7 3-of-5 (optional) | 114 | 34 | 80 | 40/80 | N/A (known subtotal 0.02551978) | 11 of 20 | 0 of 20 | 9 of 20 |

## 2. The new decision

Same use case (a figure shown to the customer), same cost of an error (200 USD) and of an abstention
(2 USD), with their origin in [decision.md](decision.md).

| Line | Calls / question (USD) | Errors part (USD) | Abstentions part (USD) | Total / question (USD) |
|---|---|---|---|---|
| 1 gpt-oss-20b alone | 0.00019847 | 2 of 20 x 200 = 20.00 | 0 of 20 x 2 = 0.00 | **20.00019847** |
| 2 gpt-oss-120b alone | 0.00000000 | 0 of 20 x 200 = 0.00 | 20 of 20 x 2 = 2.00 | **2.00000000** |
| 4 2-of-3 of TD 2 | N/A | 0 of 20 x 200 = 0.00 | 10 of 20 x 2 = 1.00 | **N/A** |
| 5 2-of-3 of the day | N/A | 0 of 20 x 200 = 0.00 | 4 of 20 x 2 = 0.40 | **N/A** |
| 6b routing rule, customer branch | 0.00127599 | 0 of 20 x 200 = 0.00 | 8 of 20 x 2 = 0.80 | **0.80127599** |
| 7 3-of-5 | N/A | 0 of 20 x 200 = 0.00 | 9 of 20 x 2 = 0.90 | **N/A** |

**Recommendation: line 6b is kept**, 2-of-3 on P = {gpt-oss-120b, gpt-oss-20b, qwen3.8-27b}, with
gpt-oss-120b in n and refused. **Its check:** a figure is shown only when gpt-oss-20b and qwen3.8-27b
return the same value (2 votes out of k = 2), plus the zero check on F2 and F2b. The 8 of 20 questions where
P abstains are not shown from a model: they go to the deterministic recomputation
[td2/recompute.py](../td2/recompute.py) or to a person.

- It is the lowest total that can be computed among the lines with a quorum on every question: 0.80127599 USD
  per question, 0 of 20 wrong.
- Line 2 has no answer at all (2.00 USD per question of abstentions). Line 1 still costs 20.00019847 USD per
  question because of its 2 wrong answers, and has no check.
- Line 5 has fewer abstentions (4 of 20, 0.40 USD per question) and its known calls cost 0.00019847 USD per
  question, so even if the day model cost 0 its total would be at least 0.40019847 USD, below 6b. We do not
  recommend it: [day-prices.csv](day-prices.csv) records "none: no endpoint serves this model" (2026-12-02),
  so the day model cannot be called today, and its twenty lines are a replay of 2026-09-25. Its cost of calls
  is N/A, so its total is N/A.

## 3. The difference explained

| Line | What changes, or why it does not change |
|---|---|
| 1 gpt-oss-20b alone | **No change**: the line never calls gpt-oss-120b. |
| 2 gpt-oss-120b alone | **Everything changes**: 20 calls, all refused with HTTP 404 (20 access failures, 0 known usage, coverage N/A). Refused calls cost 0, so the API-equivalent cost is 0.00000000 and the real spend is 0 (proof: HTTP 404). 20 of 20 right becomes 20 of 20 without an answer. |
| 3 day model alone | **No change**: the line never calls gpt-oss-120b. |
| 4 2-of-3 of TD 2 | gpt-oss-120b stays in n and does not vote: a value needs north-mini-code and qwen3.8-27b to agree. 15 / 0 / 5 becomes 10 / 0 / 10: C02, C08, C11, C15 and C18 are new abstentions. Access failures 5 to 25, known usage 60 to 40, coverage 40/60 to 20/40, known subtotal 0.02949800 to 0.02155040 (the gpt-oss-120b calls are gone). Total still N/A. |
| 5 2-of-3 of the day | A value needs gpt-oss-20b and the day model to agree. 20 / 0 / 0 becomes 16 / 0 / 4: on C02 and C11 gpt-oss-20b is wrong, on C18 and C19 the day model is wrong; with gpt-oss-120b gone the right value has 1 vote out of 2 required, so the panel abstains. No wrong answer appears: the two errors are different values. Known subtotal 0.01191698 to 0.00396938. Total still N/A. |
| 6a routing rule, dashboard branch | F2 (C02, C08, C09, C11) is sent to gpt-oss-120b alone. The rule's fallback for F2 is "wait for refill, then the paid gpt-oss-120b route, then abstain": waiting gives no answer today and no route serves the model, so these 4 questions have no answer. F2b and F4 go to P and need gpt-oss-20b and qwen3.8-27b to agree: C10, C15, C16, C17, C19 have no answer. F1 and F3 on gpt-oss-20b do not change. 20 / 0 / 0 becomes 11 / 0 / 9. |
| 6b routing rule, customer branch | P keeps n = 3 and k = 2; gpt-oss-120b does not vote. 20 / 0 / 0 becomes 12 / 0 / 8 (no answer: C02, C09, C10, C11, C15, C16, C17, C19). Calls per question 0.00167337 to 0.00127599: the 20 gpt-oss-120b calls (0.00039738 per question) become 20 refused calls at 0. Access failures 6 to 26. |
| 7 3-of-5 (optional) | A value needs 3 votes among the 4 remaining members. 16 / 0 / 4 becomes 11 / 0 / 9: C02, C08, C11, C18 and C19 are new abstentions. |

**Does the recommendation change?** No: line 6b is still recommended, with the same check. What changes is its
outcome: 8 of 20 questions now have no answer and go to the recomputation or to a person.

**What the modified fact costs for our use case, per question:** 0.80127599 - 0.00167337 =
**0.79960262 USD per question** on line 6b: the calls cost 0.00039738 USD less, and the 8 of 20 new abstentions
cost 8 / 20 x 2 = 0.80 USD more.

These frequencies are observations of this batch of twenty questions. The withdrawal is simulated on the stored
traces: no call was made to observe the HTTP 404.
