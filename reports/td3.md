# TD 3 report: quantifying and deciding

Session 3, 11 December 2026. Sub-group DIA2-1. Assignment: the online TD 3 assignment (final version, pack 2026-12-11-students-8 of 07/12/2026; the
local copy [enonce-td3-en](../enonce-td3-en.md) is an older version, see "Causes and limits"). Work folder:
[td3/](../td3/).

## Summary

We computed, on the data of the day, the cost and the outcomes of eight configurations of our TD 1 models on the
20 test questions, then chose one for a figure shown to a customer. With an error at 200 USD and an abstention at
2 USD (hypotheses from Lecture 3, slide 33), we recommend **line 6b**, the routing rule of TD 2 for a
customer-facing figure: a 2-of-3 quorum on P = {gpt-oss-120b, gpt-oss-20b, qwen3.8-27b} for every family, plus the
zero check on the age families. It gives 20 right, 0 wrong, 0 without answer of 20, for 0.001673 USD per question
(API-equivalent at the prices of 2026-12-02). gpt-oss-120b alone (line 2) is cheaper, 0.000397 USD, and also 0 wrong
of 20, but it has no check; 0 wrong of 20 still allows a true error rate up to 16.1 % (Wilson, 95 %), and line 2
loses as soon as its true error rate passes 0.00064 %. In the modified case of the day (gpt-oss-120b withdrawn, HTTP
404), we keep line 6b: 12 right, 0 wrong, 8 without answer, 0.801276 USD per question; the withdrawal costs
0.7996 USD per question.

The day model (`inclusionai/ling-3.0-flash-sante:free`) is **replayed**: its 20 lines come from
[traces-day-model.csv](../td3/traces-day-model.csv), a replay of 2026-09-25 given with the data of the day, not from
calls made by us.

## Work completed

| Step | Pair | Status | Evidence |
|---|---|---|---|
| 1: configuration table | A | done | [configuration-table.md](../td3/configuration-table.md), [configuration-calc.py](../td3/configuration-calc.py), one call computed by hand in [td3/README.md](../td3/README.md); commit `abaf86a` |
| 2: outcomes and decision, three slides | B | done | [decision.md](../td3/decision.md), [outcomes.py](../td3/outcomes.py), [slides/](../td3/slides/); commits `b7d1760`, `cde3511`, fixed in `5d71267` |
| 3: analysis | C | done | [analysis.md](../td3/analysis.md), [analysis-calc.py](../td3/analysis-calc.py); commit `f66e214` |
| 4: cross-review | all | done | [review-A.md](../td3/review-A.md) (C reviews A), [review-B.md](../td3/review-B.md) (C reviews B), [review-C.md](../td3/review-C.md) (B reviews C); commits `59e052d`, `49be636`, `c94a07a`, fixes in `f66e214`, `bb6608d` and the commit after `be41a7c` (review-A) |
| 5: modified case | B | done | [modified-case.md](../td3/modified-case.md), [modified-case-table.md](../td3/modified-case-table.md), [modified-case-calc.py](../td3/modified-case-calc.py); commit `bb6608d` |
| 6: slide 3 sources | B for C | done after 17:30 | [slide3-sources.md](../td3/slide3-sources.md) |
| Oral | C | done | deck of the oral, one slide per TD: [td3-slides-oral.pdf](../td3/slides/td3-slides-oral.pdf), built by [make_oral_slides.py](../td3/slides/make_oral_slides.py); speaker plan [oral-plan.md](../td3/oral-plan.md); commit `8ea9943` |

Commit of 15:30: the first table and the first decision were pushed before 15:30 (`f66e214`, 15:10) and are kept
as they are; the modified case is in separate files. The table is rebuilt from a fresh clone with
`python td3/configuration-calc.py` (checked: `git status` shows no change afterwards).

After the last commit of the session (17:16): `slide3-sources.md` was pushed, then the three fixes proposed in
[review-A.md](../td3/review-A.md) were applied (tie-break by date in `configuration-calc.py`, a note in
[td3/README.md](../td3/README.md) on the two reference values that start with a space, one sentence in the
limitations of line 7). Only the `limitations` cell of line 7 changes in the two tables; every count and cost, and
the outputs of `outcomes.py` and `analysis-calc.py`, are identical to those of `be41a7c`. The final check of the
repository added [prompts-en.md](../prompts-en.md) (the prompt of the kit, unchanged, asked in the TD 1 list) and
[td1/check_prompts.py](../td1/check_prompts.py), which finds that the `prompt_sha256` of the 114 TD 1 trace lines
and of the 20 lines of the day model is the hash of that prompt.

## Successes and failures

Observed facts:

- **Line 6b, 0 wrong of 20**, like lines 2 and 5; line 1 (gpt-oss-20b alone) is wrong on C02 (0 instead of 590 320)
  and C11 (322 160 instead of 446 690); the day model alone is wrong on C18 and C19
  ([configuration-table.md](../td3/configuration-table.md), "Outcome per question").
- **Line 4 (the fixed panel of TD 2) abstains 5 times of 20** (C09, C10, C16, C17, C19): it never gives a wrong
  figure, but an abstention is not a detected error, it only sends the question to a person or to
  [td2/recompute.py](../td2/recompute.py).
- **Every figure was recomputed by another pair** and found equal: the table by Pair C
  ([review-A.md](../td3/review-A.md)), the outcomes and the decision by Pair C ([review-B.md](../td3/review-B.md)),
  the tipping point and the intervals by Pair B ([review-C.md](../td3/review-C.md)).
- **Failure, then fix: line 6 of the first decision was not the rule of TD 2.** The first `outcomes.py` used "first
  model per family, no check" (0.000265 USD per question) instead of the customer-facing branch of the rule.
  Fixed to line 6b (`5d71267`), which equals Pair A's table (0.00167337). The slide showed a real spend of 0
  without proof; it is now N/A.
- **Failure, then fix: Step 3 first produced oral notes instead of `analysis.md`** (see "Causes"). Found by the
  review of Pair C (`59e052d`), fixed at `f66e214` before 15:30.
- **Same weakness in the table script, fixed after the session.** `configuration-calc.py` broke the same tie by file
  order (it kept the later row, which was right only because the `state-E2` rows come after the `state-E` rows);
  it now uses the date, like `outcomes.py`. Line 7 stays at 16 / 0 / 4 ([review-A.md](../td3/review-A.md)).
- **Failure found by the review, fixed: `outcomes.py` could keep a refused call** when two rows of a cell have the
  same attempt number (dots-3-note, C01 to C08). No line of the decision uses dots-3-note, so no figure changed;
  fixed with a tie-break by date (`bb6608d`), outputs identical before and after.

## Causes and limits

Causes (observed, then hypotheses):

- Line 6 was wrong because the TD 2 rule has two branches (internal dashboard, customer-facing figure) and the first
  script took the cheaper one; the use case of the decision is a customer-facing figure. Observed in
  [reports/td2.md](td2.md), "The rule", lines 190-196.
- Pair C followed the local copy of the assignment, which still described a 20-minute oral and a video; the online
  version asks for `analysis.md`. Observed by comparing the two texts.
- Hypothesis: the gpt-oss-20b errors on C02 and C11 come from the age calculation at a reference date, the family
  where four of five TD 1 models made an error (TD 2, Step 3); not re-checked on the SQL today.

Limits:

- 20 questions: the questions are not independent and not drawn from real traffic; a frequency over 20 is not an
  error rate (0 of 20 gives 0 % to 16.1 %).
- The reference values exist only on this test bench; in production there is none, so the control has to be the
  quorum, the zero check and the deterministic recomputation, not a comparison with a reference.
- P is chosen on the same 20 questions (in-sample), and its two gpt-oss members may be wrong together.
- 200 USD and 2 USD are hypotheses; the tipping point (0.01475 USD) shows the decision holds far below 200 USD.
- Costs are API-equivalent at the prices of 2026-12-02; the real spend is N/A (free Groq plan, no dated proof);
  the day model has no paid route, so every line that uses it has a N/A cost.
- The day model is replayed, not called.

## Contributions

| GitHub account | Pair | Contribution |
|---|---|---|
| FeliciaEsilv (Felicia AFONSO) | A | Step 1, as a pair: data of the day copied and checked, configuration table, `configuration-calc.py`, hand calculation of one call (`abaf86a`, pushed from FeliciaEsilv's account); answer to the review of Pair C, fixes of findings 2 to 4 (`b83c3bc`) |
| ambrere (Ambre DEBROU) | A | Step 1, as a pair: data of the day copied and checked, configuration table, `configuration-calc.py`, hand calculation of one call (`abaf86a`, pushed from FeliciaEsilv's account); answer to the review of Pair C, fixes of findings 2 to 4 (`b83c3bc`) |
| AmandineBaranger (Amandine BARANGER) | A | Step 1, as a pair: data of the day copied and checked, configuration table, `configuration-calc.py`, hand calculation of one call (`abaf86a`, pushed from FeliciaEsilv's account); answer to the review of Pair C, fixes of findings 2 to 4 (`b83c3bc`) |
| francktank (Franck TANKHAPANYA) | B | Step 2: first `outcomes.py`, `decision.md`, the three slides and their script (`b7d1760`, `cde3511`) |
| enkimlt (Enki MILLET) | B | Step 2: fix of line 6 to the rule of TD 2 (6b), slide 3 (`5d71267`); review of Pair C (`59e052d`); Step 5, modified case (`bb6608d`); answer to the review of Pair B; Step 6, `slide3-sources.md`; this report |
| SinaESILV (Sina BALAEI) | B | Step 2 with Pair B: outcomes, decision and slides |
| Nayl-git (Nayl SAIFOUDINE) | C | Structure of `td3/` and report skeleton (`23ebcbd`); Step 3, `analysis.md` and `analysis-calc.py` (`f66e214`); oral deck, one slide per TD (`8ea9943`); oral plan (`5fb0061`) and oral notes, part 1: reference, traces, vote and wrong consensus, with the worked example of C01 ([oral-part1.md](../td3/oral-part1.md), `f06f3e8`, `de02d33`) |
| PierreBOUDRAA (Pierre BOUDRAA) | C | Reviews of Pairs A and B, costs and outcomes recomputed (`49be636`, `c94a07a`); oral notes |
| nohamsantenac (Noham SANTENAC) | C | Oral notes, part 2: configurations, costs, decision, interval (`3c876ad`) |

## Use of coding assistance

Some members used AI coding assistants to help write scripts and text. Every figure of the deliverables is
produced by a script of the repository and was recomputed by another pair during the cross-review.

## Next steps

- Store a dated proof of the Groq free plan (console, plan, date) so that the Groq lines can show a real spend of 0
  instead of N/A.
- Test the rule on new questions not used to choose P, to measure the rate of disagreement and abstention of P.
- Add a fallback for a withdrawn model to the rule (today a withdrawn member stays in n and the quorum abstains
  more often) and keep alerts on HTTP 404, 401 and 429 and on price changes.
