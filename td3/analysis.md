# TD 3, Step 3: the analysis (Pair C)

Use case: a figure shown to the customer. Cost of an error 200 USD, cost of an abstention 2 USD: hypotheses taken from the worked example of Lecture 3, slide 33, as written in [decision.md](decision.md). Costs are in USD excluding tax, prices of 2 December 2026 ([day-prices.csv](day-prices.csv)). Every figure below is computed by `python td3/analysis-calc.py` from [configuration-table.csv](configuration-table.csv), column `api_equivalent_per_question_usd_ex_tax` and the counts of wrong figures.

## The tipping point

**Two configurations and the number that moves.** Line 6b, the routing rule of TD 2 for a customer-facing figure (2-of-3 quorum on P = {gpt-oss-120b, gpt-oss-20b, qwen3.8-27b} plus the zero check), against line 1, gpt-oss-20b alone. The number that moves is E, the cost of one wrong figure.

**Equation.** Total cost per question = calls per question + (wrong / 20) x E; neither line has an abstention.

- Line 6b: 0.00167337 + 0/20 x E.
- Line 1: 0.00019847 + 2/20 x E (two wrong figures, C02 and C11).

Both cost the same when 0.00167337 = 0.00019847 + 0.1 x E, so **E = 0.0014749 / 0.1 = 0.014749 USD**, about 1.5 cents.

**Which configuration applies on each side.** Below 0.014749 USD per error, line 1 is cheaper: the quorum costs more in calls than the errors it prevents. Above it, line 6b is cheaper. Our use case is a figure shown to the customer at 200 USD per error, which is 13 560 times higher than the tipping point, so **line 6b applies**. At 200 USD, line 1 costs 20.00 USD per question against 0.0017 USD for line 6b.

**Second comparison, line 6b against line 2** (gpt-oss-120b alone, 0.00039738 USD per question, 0 wrong of 20). At E = 200 USD, line 6b pays back its extra 0.00167337 - 0.00039738 = 0.001276 USD per question as soon as line 2 is wrong on more than 0.001276 / 200 = 0.00000638 of the questions, that is 0.00064 %. Twenty questions cannot show a rate that low.

## The uncertainty

The decision uses a frequency read in our traces: 0 wrong of 20 for line 6b and 2 wrong of 20 for line 1 ([decision.md](decision.md)). A frequency over twenty questions is an observation of this batch. The 95 % Wilson interval (z = 1.96, n = 20):

| Wrong figures out of 20 | 95 % interval | Upper bound x 200 USD |
|---|---|---|
| 0 | 0.0 % to 16.1 % | 32.23 USD per question |
| 1 | 0.9 % to 23.6 % | 47.23 USD per question |
| 2 | 2.8 % to 30.1 % | 60.21 USD per question |
| 3 | 5.2 % to 36.0 % | 72.08 USD per question |

**The decision read at the upper bound.** Line 6b observed 0 wrong of 20, but its true frequency could be as high as 16.1 %. At that frequency, line 6b would cost 0.00167337 + 0.1611 x 200 = **32.23 USD per question**, which is more than line 1 at its observed frequency (20.00 USD). The two intervals overlap (0 % to 16.1 % and 2.8 % to 30.1 %): the twenty questions alone do not prove that line 6b makes fewer errors than line 1. Read at the upper bounds of both, line 6b (32.23 USD) stays below line 1 (60.21 USD). The choice of line 6b therefore rests on its design, a figure is shown only if two members agree and a zero is checked against the population, and not on the frequency alone. It is a reasoned choice for this batch, not a bound guaranteed by the quorum.

## The limits

1. **The questions are not independent and not drawn from real traffic.** The twenty questions of [questions-td1.json](../questions-td1.json) are written by the course, five families on one shop database; several share a family and a condition (all the wrong values involve the age condition, [reports/td1.md](../reports/td1.md)). They do not represent what customers ask.
2. **The reference values exist only on this test bench.** `reference-td1.csv` is computed by SQL written for the lab. A live service has no such reference: this is why the check in production is a recomputation without a model ([td2/recompute.py](../td2/recompute.py)) and a person, not a comparison with a reference.
3. **One run per cell, and P was chosen in-sample.** Each model answered each question in one run, with a second attempt only after an access failure such as HTTP 429 ([traces-td1.csv](../traces-td1.csv)), and P was chosen after reading the same twenty traces, so its 20 of 20 is optimistic. Two of its members are gpt-oss models of the same family, so their errors may be correlated ([td2/panels.py](../td2/panels.py)).
4. **The day model is a replay** of 2026-09-25 (`nature` `replay`, [traces-day-model.csv](traces-day-model.csv)), not a call of the day. It has no paid route, so its cost is N/A, never 0 ([day-prices.csv](day-prices.csv)).
5. **Prices and tokens do not come from the same date.** Prices of 2026-12-02 are applied to tokens of runs made on 2026-10-21 ([configuration-table.md](configuration-table.md)).
6. **The real spend is N/A on every line with a Groq call.** Groq returns no native cost and no dated proof of the free plan is stored in the repository. The API-equivalent cost and the real spend are never added.
7. **The cost of an error and of an abstention are hypotheses.** 200 USD and 2 USD come from the worked example of Lecture 3, slide 33. The tipping point of 0.014749 USD shows how far the cost of an error can fall before the choice between lines 6b and 1 changes.

## Reproduce

```
python td3/analysis-calc.py     # tipping point, break-even, Wilson table, upper-bound readings
python td3/outcomes.py          # outcomes and total cost per question
```
