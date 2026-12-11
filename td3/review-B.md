# TD 3: cross-review, review of Pair B

Reviewers: Pair C, Pierre BOUDRAA (PierreBOUDRAA).
Reviewed: Pair B, Step 2, at commit `8ea9943` (11/12/2026, 15:07): [decision.md](decision.md),
[outcomes.py](outcomes.py), the three slides as written in [slides/make_slides.py](slides/make_slides.py).

Verdict: the outcomes and the decision are right, and the recommendation follows from the figures. One fault in `outcomes.py` changes no figure of the six lines today but would give a wrong outcome as soon as dots-3-note enters a configuration.

## What we recomputed

With our own script, written for this review (it does not import `outcomes.py` or the skeleton): the last attempt of each cell, a vote with a plain counter and threshold k, the reference read only after the decision, then the total cost per question with Pair B's costs (an error 200 USD, an abstention 2 USD) and the call costs of the day.

| Item of Pair B | Pair B | Our recomputation | Same? |
|---|---|---|---|
| Line 1 gpt-oss-20b alone | 18 / 2 / 0, wrong C02, C11 | 18 / 2 / 0, wrong C02 (0), C11 (322 160) | yes |
| Line 2 gpt-oss-120b alone | 20 / 0 / 0 | 20 / 0 / 0 | yes |
| Line 3 day model alone | 18 / 2 / 0, wrong C18, C19 | 18 / 2 / 0, wrong C18 (25 290), C19 (0) | yes |
| Line 4 2-of-3 of TD 2 | 15 / 0 / 5, abstains C09, C10, C16, C17, C19 | same | yes |
| Line 5 2-of-3 of the day | 20 / 0 / 0 | 20 / 0 / 0 | yes |
| Line 6b rule, customer-facing figure | 20 / 0 / 0 | 20 / 0 / 0 | yes |
| Total per question, line 1 | 20.000198 USD | 0.00019847 + 2/20 x 200 = 20.000198 | yes |
| Total per question, line 2 | 0.000397 USD | 0.00039738 + 0 + 0 = 0.000397 | yes |
| Total per question, line 6b | 0.001673 USD | 0.00167337 + 0 + 0 = 0.001673 | yes |
| Line 4, errors and abstentions part | 0 and 0.50, total N/A | 0 and 5/20 x 2 = 0.50, total N/A (north-mini-code has no paid route) | yes |
| Break-even of line 6b against line 2 | 0.00064 % | (0.00167337 - 0.00039738) / 200 = 0.00000638, so 0.00064 % | yes |
| Modified case, line 6b (`outcomes.py --modified`) | 12 / 0 / 8, total 0.801276 | 12 / 0 / 8, 0.001276 + 8/20 x 2 = 0.801276 | yes |

Checks on the decision against the assignment:

- The use case is named (a figure shown to the customer), with the cost of an error and of an abstention and their origin (Lecture 3, slide 33, kept as a hypothesis).
- The total cost per question is computed for more than three configurations, with frequencies written "x of 20"; a line whose call cost is N/A keeps its errors and abstentions part and a total of N/A.
- The recommended line, 6b, is not the lowest total: line 2 costs 0.000397 against 0.001673. The difference is argued with a figure (break-even at 0.00064 % of wrong answers, which 0 of 20 cannot show) and with the rule of the assignment: a figure shown to a customer needs a quorum or a deterministic check, for the fallback too. The check is named: 2-of-3 on P, zero check on F2 and F2b, recomputation or a person when P abstains.
- "An abstention is not a detected error" is written, and k is never confused with the number of votes obtained.

## What we found

1. **No wrong figure** in `decision.md` or on slide 3.
2. **`last_row` in `outcomes.py` (line 59) can pick a refused call instead of the answer.** It takes `max` on `attempts` alone; when two rows of a cell have the same number, `max` keeps the first one in file order. For dots-3-note on C01 to C08 the two rows both have `attempts` = 1, and the first is the HTTP 401 of `state-E.jsonl`: `outcomes.py` returns the refused call for these eight cells, not the answer of `state-E2.jsonl`. We checked it by calling the function. None of the six lines uses dots-3-note, so no figure of `decision.md` changes. But the payout branch (3-of-5, line 7) or any panel with dots-3-note computed with this function would lose up to eight votes, and line 7 would read 15 / 0 / 5 instead of the 16 / 0 / 4 of Pair A's table. Fix: `key=lambda r: (int(r["attempts"] or 0), r["date_utc"])`.
3. **Slide 3 points to `td3/analysis.md` and to `td3/slide3-sources.md`.** `analysis.md` was added by Pair C at commit `f66e214` and holds the figures of the slide (E = 0.01475 USD, 0 % to 16.1 %, the decision read at the upper bound, 32.23 USD per question). `slide3-sources.md` is still "to do": it is Pair C's work (Step 6), not Pair B's, and we write it.
4. **The slides were not opened in PowerPoint for this review** (no python-pptx on the reviewer's machine): the content was read in `make_slides.py`, which builds them. Someone with the `.pptx` should check that the text of slide 3 fits in its box. *Closed:* checked by Nayl SAIFOUDINE (Pair C) on the PDF export [slides/td3-slides.pdf](slides/td3-slides.pdf) of the three slides, which was opened and read page by page: the table and the five lines of text of slide 3 fit inside the slide, nothing is cut off. The `.pptx` itself was not opened in PowerPoint for this check.

## What was fixed

Waiting for Pair B's answer. Proposed: finding 2, the tie-break by date in `last_row` of `outcomes.py`, then run `python td3/outcomes.py` and `python td3/outcomes.py --modified` again (the six lines must not change). Findings 3 and 4 are on Pair C's side; for finding 3, `analysis.md` is done (`f66e214`), `slide3-sources.md` remains. The fixes and their commit are recorded here.

Answer of Pair B (Enki MILLET), 11/12/2026, 17:20: finding 2 accepted and fixed in `outcomes.py`, line 59, with the proposed tie-break (`key=lambda r: (int(r["attempts"] or 0), r["date_utc"])`), in the commit after `c94a07a`. `python td3/outcomes.py` and `python td3/outcomes.py --modified` were run again: their output is identical to the one before the fix, so no figure of `decision.md`, slide 3 or `modified-case.md` changes. Finding 4: the slides were opened in PowerPoint and exported to PDF by Pair B after the last edit of slide 3; the text fits in its box.
