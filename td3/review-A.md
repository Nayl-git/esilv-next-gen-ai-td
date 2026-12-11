# TD 3: cross-review, review of Pair A

Reviewers: Pair C, Pierre BOUDRAA (PierreBOUDRAA).
Reviewed: Pair A, Step 1, at commit `8ea9943` (11/12/2026, 15:07): [configuration-calc.py](configuration-calc.py),
[configuration-table.csv](configuration-table.csv), [configuration-table.md](configuration-table.md),
the hand calculation of [README.md](README.md), [day-prices.csv](day-prices.csv).

Verdict: the table is exact. We found no wrong figure. The remarks are about how the last attempt of a cell is chosen and one formatting point of the reference file.

## What we recomputed

With our own script, written for this review: it reads `traces-td1.csv`, `td3/traces-day-model.csv`, `reference-td1.csv` and `td3/day-prices.csv`, and does not import `configuration-calc.py` or the skeleton. The vote is a plain counter with threshold k; the reference is read only after the decision. Costs follow Lecture 3: `(input tokens x input price + output tokens x output price) / 1 000 000`, output tokens counted once, a refused call costs 0, a call with no paid route of the exact same model makes the total N/A.

| Line | Item | Pair A | Our recomputation | Same? |
|---|---|---|---|---|
| 1 gpt-oss-20b alone | attempts / failures / known / costed | 21 / 1 / 20 / 20 | 21 / 1 / 20 / 20 | yes |
| 1 | tokens in / out, API-equivalent, per question | 12 814 / 4 975, 0.00396938, 0.00019847 | 12 814 / 4 975, 0.00396938, 0.00019847 | yes |
| 1 | right / wrong / no answer | 18 / 2 / 0 (C02, C11) | 18 / 2 / 0 (C02, C11) | yes |
| 2 gpt-oss-120b alone | tokens, API-equivalent, per question, outcomes | 12 814 / 5 238, 0.00794760, 0.00039738, 20 / 0 / 0 | same | yes |
| 3 day model alone | attempts, tokens, coverage, cost, outcomes | 20, 12 958 / 2 527, 0/20, N/A, 18 / 2 / 0 (C18, C19) | same; 20 lines `nature` replay, `cost_native` 0 | yes |
| 4 2-of-3 of TD 2 | attempts / failures, coverage, known subtotal, outcomes | 65 / 5, 40/60, 0.02949800, 15 / 0 / 5 | same | yes |
| 5 2-of-3 of the day | attempts / failures, coverage, known subtotal, outcomes | 61 / 1, 40/60, 0.01191698, 20 / 0 / 0 | same | yes |
| 6b rule, customer-facing figure | attempts / failures, tokens, API-equivalent, per question, outcomes | 66 / 6, 38 226 / 13 081, 0.03346738, 0.00167337, 20 / 0 / 0 | same | yes |
| 7 3-of-5 | attempts / failures, coverage, known subtotal, outcomes | 114 / 14, 60/100, 0.03346738, 16 / 0 / 4 | same, once the tie between two rows of the same cell is broken by date (finding 2) | yes |
| README, one call by hand | `groq:openai/gpt-oss-120b:C01`, 638 / 101 tokens at 0.33 / 0.71 | 0.00028225 USD | (638 x 0.33 + 101 x 0.71) / 1 000 000 = 0.00028225 USD | yes |

Other checks:

- **Access failures.** The 14 refused calls are 8 HTTP 401 of dots-3-note (`state-E.jsonl`), 5 HTTP 429 of qwen3.8-27b and 1 HTTP 429 of gpt-oss-20b. Each one has an HTTP status, so cost 0 is right; none is a network error with no status, which would have to be N/A.
- **Prices.** The two updated prices (gpt-oss-120b 0.33 / 0.71, gpt-oss-20b 0.17 / 0.36) are those of the day, dated 2026-12-02 with their source; the kit prices of 05/10/2026 are kept apart in their own columns and not used.
- **Sum and division.** On every line right + wrong + no answer = 20, and the per-question cost is the total divided by 20.
- **Rebuild from a fresh clone.** `git clone` then `python td3/configuration-calc.py` from the root: the script runs offline and `git status` shows no change, so the committed table is the one the command produces.

## What we found

1. **No wrong figure** in the table, the README calculation or the price lines.
2. **The last attempt depends on the order of the file when two rows have the same attempt number.** For dots-3-note on C01 to C08, `traces-td1.csv` holds two rows with `attempts` = 1: the HTTP 401 of the first run (`state-E.jsonl`) and the answer of the second run (`state-E2.jsonl`). `configuration-calc.py` (line 151, `>=`) keeps the later row in file order, which is the right one today because the E2 rows come after the E rows. A first version of our own script took the first row of the tie and got line 7 at 15 / 0 / 5 (C02 without answer) instead of 16 / 0 / 4. Breaking the tie by `date_utc` removes the dependency on the order of the merge.
3. **Two reference values start with a space** in `reference-td1.csv`: C03 is `" 936350"` and C04 `" 2826250"`. Pair A's script converts to integers, so the table is right, but a comparison as text marks C03 and C04 wrong for every model (it happened to our script). Either strip the two cells, with a line in the report saying that only the formatting changed, or say in `td3/README.md` that the values are compared as integers.
4. **Line 7 and line 6b have the same known subtotal, 0.03346738 USD.** This is not a copy error: the costable calls of line 7 are exactly the 60 Groq calls of line 6b (gpt-oss-120b, gpt-oss-20b, qwen3.8-27b), and the calls to north-mini-code and dots-3-note have no paid route. One sentence in the limitations of line 7 would keep a marker from reading it as a mistake.

## What was fixed

Proposed by Pair C: finding 2, tie-break by `date_utc` in `configuration-calc.py` (no figure changes); finding 3, a note in `td3/README.md`; finding 4, one sentence in the limitations of line 7. The fixes and their commit are recorded here.

Fixes applied for Pair A, 11/12/2026, in the commit that follows `be41a7c` (message "TD 3 (Pair A): apply the review of Pair C"):

- **Finding 2, accepted and fixed.** `last_row` in [configuration-calc.py](configuration-calc.py) now takes the highest `attempts` and breaks a tie by `date_utc`, the same rule as `outcomes.py` line 59. The choice no longer depends on the order of the rows in `traces-td1.csv`.
- **Finding 3, accepted: note added.** [README.md](README.md), "Notes on the table", says that the reference values are compared as integers and that C03 and C04 start with a space in `reference-td1.csv`. The file is left unchanged: it is the TD 1 deliverable, and a stripped cell would change no figure.
- **Finding 4, accepted and fixed.** The limitations of line 7 now say that its known subtotal equals line 6b's because the costable calls are the same Groq calls, and that it is not a copy error. The sentence gives no figure, so it stays true in the modified case (both subtotals are 0.02551978 USD there).
- **Check.** `python td3/configuration-calc.py` and `python td3/modified-case-calc.py` were run again: in `configuration-table.csv` and `modified-case-table.csv` only the `limitations` cell of line 7 changes, and every count and cost is identical. The outputs of `python td3/outcomes.py`, `python td3/outcomes.py --modified` and `python td3/analysis-calc.py` are identical to those of `be41a7c`. No figure of `decision.md`, `analysis.md`, `modified-case.md`, the slides or `slide3-sources.md` changes.
