# TD 3: cross-review, review of Pair C

Reviewers: Pair B, Enki MILLET (enkimlt).
Reviewed: Pair C, Step 3, at commit `e2e41c6` (11/12/2026, 14:57): [analysis.md](analysis.md),
[oral-plan.md](oral-plan.md), [oral-part1.md](oral-part1.md), [oral-part2.md](oral-part2.md),
[oral-part3.md](oral-part3.md).

## What we recomputed

Recomputed from [configuration-table.csv](configuration-table.csv) (column
`api_equivalent_per_question_usd_ex_tax`, `incorrect`), without using Pair C's result, with a short
Python script run from the repository root, and with `python td3/outcomes.py` and
`python td3/outcomes.py --modified`.

| Item of Pair C | Pair C's value | Our recomputation | Same? |
|---|---|---|---|
| Tipping point, line 6b against line 1, the cost of an error E moves ([oral-part2.md](oral-part2.md), item 7) | E = 0.014749 USD | (0.00167337 - 0.00019847) / (2/20 - 0/20) = 0.0014749 / 0.1 = **0.014749 USD** | yes |
| Break-even of line 6b against line 2, the error rate of line 2 moves (item 8) | 0.00064 % | (0.00167337 - 0.00039738) / 200 = 0.00000638 = **0.00064 %** | yes |
| Wilson 95 %, 0 wrong of 20 (item 9) | 0 % to 16.1 % | 0 % to **16.1 %** | yes |
| Wilson 95 %, 2 wrong of 20 | 2.8 % to 30.1 % | **2.8 % to 30.1 %** | yes |
| Wilson 95 %, 5 abstentions of 20 | 11.2 % to 46.9 % | **11.2 % to 46.9 %** | yes |
| Decision read at the upper bound, 0 of 20 at 200 USD | about 32 USD per question | 3.8416 / 23.8416 x 200 = **32.23 USD** per question | yes |
| Line 6b in the table ([oral-part3.md](oral-part3.md), item 3) | 66 attempts, 6 access failures, 38 226 / 13 081 tokens, 0.03346738 USD | 66, 6, 38 226, 13 081, 0.03346738 | yes |
| Modified case, line 6b (oral-part3.md, "Likely questions") | 12 / 0 / 8, total 0.801276, cost of the fact 0.799603 USD per question | 12 / 0 / 8, 0.801276, 0.80127599 - 0.00167337 = **0.79960262** | yes |
| Trace counts ([oral-part1.md](oral-part1.md), item 2) | 114 rows: 77 correct, 19 incorrect, 8 access errors, 6 not executed, 4 invalid SQL | 114: 77, 19, 8, 6, 4 | yes |

## What we found

1. **The deliverable of Step 3 is missing: [analysis.md](analysis.md) is still "Status: to do".** In the
   final assignment (online version, pack 2026-12-10-students-6), Step 3 is "The analysis": the tipping
   point, the 95 % interval and the limits, in `td3/analysis.md`, and their figures on the third slide. The
   marker reads C3.1 and C3.2 (4 points) in `analysis.md`. Pair C's figures are right, but they are in
   `oral-part2.md` and `oral-part3.md`, which the scale does not read.
2. **Pair C followed an outdated copy of the assignment.** [../enonce-td3-en.md](../enonce-td3-en.md) at the
   root of the repository is an earlier version ("Step 3: oral presentations, 20 minutes per sub-group",
   a demonstration video). The final version online says: the oral is a discussion of five to seven
   minutes at the instructor's table, every member answers, four subjects, no slides or video to
   present. The plan "about 6 minutes per member" and the video of [oral-part3.md](oral-part3.md) are not
   asked.
3. **The tipping point is complete for C3.1**: the two configurations (line 6b, line 1) and the number
   that moves (E) are named, the equation uses figures of our table, and the side of each configuration
   and our use case (200 USD, far above 0.014749 USD) are stated. It matches slide 3
   ("E = 0.01475 USD"), so the remark "to be checked by C" of [oral-plan.md](oral-plan.md) is answered.
4. **The limits are complete for C3.2 (c)**: [oral-part3.md](oral-part3.md), "Limits written in the
   report", holds more than three limits, but the two that the scale names must be written in
   `analysis.md` in its words: the twenty questions are **not independent and not drawn from real
   traffic**, and the **reference values exist only on this test bench**. The current text says "twenty
   questions, one run each" but not these two sentences.
5. [oral-part2.md](oral-part2.md) says the commands were not re-run ("no Python on the machine used"). We
   re-ran `python td3/configuration-calc.py` (no change to the table) and `python td3/outcomes.py`: the
   figures of the note are found.

## What was fixed

Pair C answered in commit `f66e214` (15:10), checked by us at 15:37:

- finding 1: [analysis.md](analysis.md) now holds the tipping point (line 6b against line 1, E moves,
  0.014749 USD, side of each line, our use case 13 560 times higher), the break-even against line 2
  (0.00064 %), the Wilson table for 0 to 3 wrong of 20, the decision read at the upper bound (32.23 USD per
  question for 6b against 60.21 USD for line 1 at its own upper bound) and seven limits. It is computed by
  [analysis-calc.py](analysis-calc.py); we ran `python td3/analysis-calc.py` and every figure of
  `analysis.md` is printed with the same value as in our table above;
- finding 4: limits 1 and 2 of `analysis.md` now state that the questions are not independent and not
  drawn from real traffic, and that the reference values exist only on this test bench;
- finding 2: [oral-plan.md](oral-plan.md) was rewritten for an oral of six to seven minutes (commit
  `8ea9943`).
