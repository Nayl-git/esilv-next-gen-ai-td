# Oral, part 2: configurations, costs, decision, equilibrium and interval

Owner: part 2 of [oral-plan.md](oral-plan.md). About 6 minutes. Every figure below is read in [configuration-table.md](configuration-table.md), [decision.md](decision.md) or [README.md](README.md); the equilibrium and the Wilson intervals were recomputed by hand for this note (formulas below).

## Outline (speaking notes)

1. **The table.** [configuration-table.md](configuration-table.md): eight lines, prices of 2 December 2026 ([day-prices.csv](day-prices.csv)). Two separate columns: API-equivalent cost (tokens times a dated price) and real spend (never added to it). Real spend is N/A on every line with a Groq call: no dated proof of the free plan is stored in the repository. N/A is not 0.
2. **One call by hand.** Cell `groq:openai/gpt-oss-120b:C01`: 638 input tokens, 101 output tokens (the 19 reasoning tokens are already inside the 101). Prices of the day, Groq Developer: 0.33 and 0.71 USD per million. (638 x 0.33 + 101 x 0.71) / 1 000 000 = **0.00028225 USD**. With the kit prices of 5 October (0.15 and 0.60) it would be 0.0001563 USD: a table on those prices is wrong for today.
3. **Costs per question** (divided by 20 questions, not by answers): gpt-oss-20b alone 0.00019847 USD, gpt-oss-120b alone 0.00039738 USD, routing rule for a customer-facing figure (line 6b) 0.00167337 USD. Lines 3, 4, 5 and 7 have a model with no paid route of the same model: total N/A, coverage stated (for example line 4: 40 costed calls of 60), the known subtotal is labelled and is not the cost of the line.
4. **Outcomes on the twenty questions** ([decision.md](decision.md)): gpt-oss-20b alone 18 right, 2 wrong (C02, C11); gpt-oss-120b alone 20 right; 2-of-3 TD 2 15 right, 5 abstentions, 0 wrong; routing rule 6b 20 right, 0 wrong. A frequency over twenty questions is an observation of this batch, not an error rate.
5. **The use case.** A figure shown to the customer. Cost of an error 200 USD, cost of an abstention 2 USD (hypotheses taken from the worked example of Lecture 3, slide 33; in a company the business gives them). Total per question = calls + (wrong / 20) x 200 + (no answer / 20) x 2.
6. **The decision.** Line 6b: the 2-of-3 quorum on P = {gpt-oss-120b, gpt-oss-20b, qwen3.8-27b} for every family, plus the zero check on F2 and F2b; when P abstains, no model figure is shown and the figure goes to the recomputation ([../td2/recompute.py](../td2/recompute.py)) or to a person. Total 0.001673 USD per question, 0 wrong, 0 without answer.
7. **The equilibrium (tipping point).** Line 6b against line 1 (gpt-oss-20b alone): 0.00019847 + 0.1 x E = 0.00167337, so E = 0.0014749 / 0.1 = **0.014749 USD**, about 1.5 cents. Above that cost of an error, the quorum is cheaper than the 20b alone, given the 2 errors seen in 20 questions. At 200 USD the 20b costs 20.000198 USD per question against 0.001673.
8. **Why not line 2.** Line 2 is cheaper (0.00039738) and has 0 wrong of 20, but it is one model with no check. The extra 0.001276 USD per question of 6b is paid back as soon as line 2 is wrong on more than 0.001276 / 200 = 0.00064 % of the questions. Twenty questions cannot show a rate that low.
9. **The interval (Wilson 95 %, n = 20).** 0 wrong of 20: 0 % to 16.1 %. 2 wrong of 20: 2.8 % to 30.1 %. 5 abstentions of 20: 11.2 % to 46.9 %. Read at the upper bound, a line with 0 wrong of 20 could still be wrong on 16.1 % of questions, which at 200 USD is about 32 USD per question: the observation does not prove line 2 safe, and does not prove 6b safe either. It is a statement about this batch, not a bound guaranteed by the quorum.

## Wilson formulas (recompute on a calculator)

For k events in n = 20 and z = 1.96: centre = (p + z^2 / 2n) / (1 + z^2 / n), half-width = z x sqrt(p(1 - p) / n + z^2 / 4n^2) / (1 + z^2 / n), with p = k / n. For k = 0 this gives the upper bound z^2 / (n + z^2) = 3.8416 / 23.8416 = 16.1 %.

## Proof, by command (from the repository root)

| Claim | Command | Expected |
|---|---|---|
| The table and its costs | `python3 td3/configuration-calc.py` | rewrites `td3/configuration-table.csv` and `.md`, no change |
| Outcomes and total per question | `python td3/outcomes.py` | 6 lines, call costs equal to the table |
| Hand calculation of C01 | open [../traces-td1.csv](../traces-td1.csv), cell `groq:openai/gpt-oss-120b:C01`, and [day-prices.csv](day-prices.csv) | 0.00028225 USD |

These commands were not re-run when this note was written (no Python on the machine used); the figures come from the committed files above. Re-run them before the oral.

## Likely questions

- Why is line 6b not line 2? (Line 2 is one model with no check: not acceptable for a customer-facing figure. Break-even at 0.00064 % wrong; 0 of 20 has an upper bound of 16.1 %.)
- Where does the 200 USD come from? (The worked example of Lecture 3, slide 33, plus our hypothesis. It is a hypothesis, not a measurement. The tipping point 0.014749 USD shows how far it can fall before the decision against line 1 changes.)
- Why is the real spend N/A and not 0? (Groq returns no native cost and the repository holds no dated proof of the free plan. OpenRouter lines have `cost_native` 0, a measurement.)
- Why is the cost of line 4 not given? (north-mini-code has no paid route of the same model: total N/A, coverage 40/60, known subtotal 0.029498 USD is not the cost of the line.)
- Does the interval say the quorum is safe? (No. It says that with 0 wrong of 20 we cannot exclude 16.1 %. P was also chosen on these same twenty questions, and two gpt-oss members are one family.)
- What changes if gpt-oss-120b is withdrawn? (Step 5 of the assignment, [modified-case-en.md](modified-case-en.md): the member stays in n and does not vote, 6b then needs both other members to agree.)
