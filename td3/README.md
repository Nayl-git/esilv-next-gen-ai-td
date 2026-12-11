# TD 3: quantifying and deciding (sub-group DIA2-1)

Status: Steps 1 to 6 done and cross-reviewed (see [reports/td3.md](../reports/td3.md)). The four files of the day are copied here from
`https://storage.googleapis.com/docs.g.quanticfactory.io/ESILV/next-generation-ai/latest/students/td3-day/index.html`
(online at 13:30, 11/12/2026); `traces-day-model.csv` has SHA-256
`52e5a5e3425bddadac4073d53c8d94e0c016f87082892054f890ec1397bd5c6b` and `traces-day-model.jsonl`
`f37a43b8c60a28a4890129f9fdf4632d669de6ae5c854a9c4d1e67045b9510e7`, identical to the files online.

## Files

| File | Owner | Status |
|---|---|---|
| `README.md` | all | this file: hand calculation of one call, rebuild command |
| `day-prices.csv` | data of the day | copied: dated prices, gpt-oss-120b and gpt-oss-20b updated on 2026-12-02 |
| `traces-day-model.csv`, `traces-day-model.jsonl` | data of the day | copied: 20 replay lines of `inclusionai/ling-3.0-flash-sante:free` |
| `modified-case-en.md` | data of the day | copied: the fact of Step 5 |
| `configuration-table.csv` | A | done: eight lines (six required, line 6 for two uses, optional 3-of-5) |
| `configuration-table.md` | A | done: readable table, outcome per question, limitations per line |
| `configuration-calc.py` | A | done: rebuilds both files from the data of the day; last attempt of a cell chosen by `attempts`, then `date_utc` (review-A, finding 2) |
| `outcomes.py` | B | done: outcomes and total cost per question of six lines (`python td3/outcomes.py`, `--modified` for Step 5); call costs equal to `configuration-table.csv` |
| `decision.md` | B | done: use case, total cost per question, recommendation (line 6b) and its check |
| `slides/` | B | done: `td3-slides.pptx` and `.pdf`, built by `python td3/slides/make_slides.py` (needs python-pptx) |
| `analysis.md`, `analysis-calc.py` | C | done: tipping point, Wilson intervals, limits (`python td3/analysis-calc.py`) |
| `review-A.md` | C reviews A | done: no wrong figure; findings 2, 3 and 4 fixed, no figure changed |
| `review-B.md` | C reviews B | done: finding 2 fixed in `outcomes.py` (`bb6608d`), no figure changed |
| `review-C.md` | B reviews C | done: `analysis.md` added (`f66e214`) |
| `modified-case.md` | A, B | done (step 5): new table, new decision, difference explained |
| `modified-case-table.csv`, `modified-case-table.md` | A, B | done (step 5): the eight lines with gpt-oss-120b withdrawn (HTTP 404) |
| `modified-case-calc.py` | A, B | done (step 5): rebuilds `modified-case-table.csv` and `.md` (`python td3/modified-case-calc.py`), reusing `configuration-calc.py` with gpt-oss-120b refused (HTTP 404) |
| `slide3-sources.md` | all | done (step 6): one line per figure of slide 3, with its evidence path; three links followed by Pair B |
| `slides/td3-slides-oral.pptx`, `.pdf` | C | done: the deck of the oral, one slide per TD, built by `python td3/slides/make_oral_slides.py` (see [slides/README.md](slides/README.md)) |
| `oral-plan.md`, `oral-part1.md` to `oral-part3.md` | C | speaker plan and long notes of the oral; `oral-part1.md` to `oral-part3.md` were written from the older local copy of the assignment, so their mention of a demonstration video is obsolete: the final assignment asks for none |

## Hand calculation of one call

Trace line `groq:openai/gpt-oss-120b:C01` of [traces-td1.csv](../traces-td1.csv) (source `state-A.jsonl`, nature `real`, HTTP 200, attempt 1).

- Question C01: "What is the revenue excluding VAT, in euro cents, of the orders placed from 2026-03-01 00:00:00 to 2026-06-01 00:00:00?" (value 792800, correct).
- Model: `openai/gpt-oss-120b` on Groq.
- Input tokens (`tokens_prompt`): 638. Output tokens (`tokens_completion`): 101. The 19 reasoning tokens are already inside the 101 on the Groq route, so they are not added again.
- Prices of the day ([day-prices.csv](day-prices.csv), Groq Developer, 2026-12-02, https://console.groq.com/docs/models): input 0.33 USD and output 0.71 USD per million tokens.
- Cost: (638 × 0.33 + 101 × 0.71) / 1 000 000 = (210.54 + 71.71) / 1 000 000 = **0.00028225 USD** excluding tax.

With the kit prices of 05/10/2026 (0.15 and 0.60), the same call would be 0.0001563 USD: a table built on those prices is wrong for this session.

The day model cannot be costed this way: a line such as `openrouter:inclusionai/ling-3.0-flash-sante:free:C01` (648 input, 94 output tokens) has no dated price for a paid route of the same model in `day-prices.csv` ("none: no endpoint serves this model"), so its cost is N/A, not 0.

## Rebuild command

From the repository root, standard library only, no network:

```
python3 td3/configuration-calc.py
```

It reads `traces-td1.csv`, `reference-td1.csv`, `td3/traces-day-model.csv` and `td3/day-prices.csv`, takes each quorum decision with `Orchestrateur.vote_k_sur_n` of `skeleton-multi-llm-en.py`, compares with the reference only after the decision, and writes `td3/configuration-table.csv` and `td3/configuration-table.md`.

## Notes on the table

- Reference values are compared as integers. In `reference-td1.csv`, C03 (`" 936350"`) and C04 (`" 2826250"`) start with a space; the file is kept as handed in at TD 1, and the conversion to `int` removes the space. A comparison as text would mark C03 and C04 wrong for every model (review-A, finding 3).
- When a cell has two rows with the same `attempts` (dots-3-note, C01 to C08: HTTP 401 of `state-E.jsonl`, then the answer of `state-E2.jsonl`), the later `date_utc` is kept, in `configuration-calc.py` as in `outcomes.py`.
- No model of the five was replaced in TD 1: they are the five models of the 14 October 2026 selection. The 8 HTTP 401 of the first dots-3-note run (`state-E.jsonl`) are kept as access failures in line 7.
- Line 6 depends on the use, because the TD 2 rule gives one check per use. 6a is the internal dashboard (F1, F3: gpt-oss-20b alone; F2: gpt-oss-120b with read-only execution and zero check; F2b, F4: 2-of-3 on P). 6b is the customer-facing figure (2-of-3 on P = gpt-oss-120b, gpt-oss-20b, qwen3.8-27b, on every family). The payout branch is the 3-of-5 quorum of line 7, plus a deterministic recomputation and a human review that have no token cost and are not in the table.
- Real spend: OpenRouter gives `cost_native` = 0; refused calls cost 0 with their HTTP status as proof. Groq gives no native cost, and no dated proof of the Groq free plan is stored in the repository, so every line with a Groq call has a real spend of N/A. If a member adds a dated proof of the free plan (Groq console, plan and date), the Groq lines can be set to 0.
- `elapsed_seconds` is the sum of the latencies of all calls of the line, as if they ran one after the other.

## Conventions

- A missing datum is written `N/A`, never `0`.
- The API-equivalent cost and the real spending are separate columns, never added.
- A real spending of `0` needs the proof of the free plan used.
- Cost per question is divided by 20 questions, not by the number of answers.
- Prompts are kept as they were used.
