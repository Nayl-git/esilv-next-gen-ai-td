# TD 3: quantifying and deciding (sub-group DIA2-1)

Status: structure only. Nothing below is computed yet; the day's data (`day-prices.csv`, `traces-day-model.csv` and `.jsonl`, `modified-case-en.md`) must be copied here first.

## Files

| File | Owner | Status |
|---|---|---|
| `README.md` | all | this file: hand calculation of one call, rebuild command |
| `configuration-table.csv` | A | to do: at least six configurations |
| `configuration-calc.py` | A | to do: rebuilds the table from the day's data |
| `decision.md` | B | to do: issues and decision |
| `slides/` | B | to do: three slides |
| `analysis.md` | C | to do: analysis |
| `review-A.md`, `review-B.md`, `review-C.md` | cross-review | to do |
| `modified-case.md` | all | step 5, after the 15:30 commit |
| `slide3-sources.md` | all | step 6: one line per figure of slide 3, with its evidence path |

## Hand calculation of one call

To do: one call taken from `traces-day-model.csv`, with input tokens, output tokens, prices from `day-prices.csv`, and the result of (input × input price + output × output price) / 1 000 000.

## Rebuild command

To do: the command, run from the repository root, that rebuilds `configuration-table.csv`.

## Conventions

- A missing datum is written `N/A`, never `0`.
- The API-equivalent cost and the real spending are separate columns, never added.
- A real spending of `0` needs the proof of the free plan used.
- Cost per question is divided by 20 questions, not by the number of answers.
- Prompts are kept as they were used.
