# Oral, part 1: reference, traces, vote, wrong consensus

Owner: part 1 of [oral-plan.md](oral-plan.md). About 6 minutes. Every figure below was re-run on the repository on 11 December 2026.

## Outline (speaking notes)

1. **Reference.** `reference-td1.csv`: 20 rows, one per question, with the SQL and the revenue in cents. The reference is compared after each decision and never given to a vote.
2. **Traces.** `traces-td1.csv`: 114 rows, 20 questions, 5 models. Verdicts: 77 correct, 19 incorrect, 8 access errors, 6 not executed, 4 invalid SQL. Each row keeps the value, the verdict, the attempt number and the HTTP status.
3. **Vote.** `vote_k_sur_n` in `skeleton-multi-llm-en.py`. A value wins with k votes, an error stays in n without a vote, a duplicate is refused. Fixed panel 2-of-3 {gpt-oss-120b, north-mini-code, qwen3.8-27b}: 15 correct, 5 abstentions, 0 wrong. 3-of-5 adds gpt-oss-20b and dots-3-note: 16 correct, 4 abstentions, 0 wrong. Only C19 changes.
4. **C19, the one change.** 1 990 is correct; three of five models return it. gpt-oss-20b answers 1 990 only on its second attempt, after an HTTP 429 on the first.
5. **Wrong consensus, C09.** qwen3.8-27b and dots-3-note both return 0 for a reference of 487 980 cents (6 customers, 68 order lines). Different causes: qwen's `WHERE` compares month and day with the same bound; dots reads "exactly 25" as "turns 25 on the order date". With the panel {gpt-oss-120b, qwen, dots} they would win; with the fixed 2-of-3 panel they abstain, because north-mini-code failed on C09.

## Worked example: C01, one question, one reference, two trace lines

**The question** (C01, family "period"): "What is the revenue excluding VAT, in euro cents, of the orders placed from 2026-03-01 00:00:00 to 2026-06-01 00:00:00?"

**The reference** (`reference-td1.csv`, columns `case_id`, `sql`, `revenue_cents`): 792 800 cents, from

```sql
SELECT COALESCE(SUM(o.quantity_product * p.price), 0) AS revenue_cents
FROM orders o JOIN product p ON o.product_id = p.product_id
WHERE o.date >= '2026-03-01 00:00:00' AND o.date < '2026-06-01 00:00:00';
```

The period is closed on the left and open on the right; `COALESCE` turns an empty period into 0.

**How a trace line is read** (`traces-td1.csv`, cell `groq:openai/gpt-oss-120b:C01`):

| Column | Value | Meaning |
|---|---|---|
| `value` | 792800 | the figure the model's SQL returned, read-only on the database |
| `reference` | 792800 | the reference, compared after the answer |
| `verdict` | correct | `correct`, `incorrect`, `sql_invalid`, `not_executed` (refused call, such as HTTP 429) or `access_error` (such as HTTP 401) |
| `http_status`, `error` | 200, empty | the call itself |
| `attempts` | 1 | attempt number; the last attempt of a cell is the one the vote uses |
| `tokens_prompt`, `tokens_completion` | 638, 101 | the basis of the cost (the 19 reasoning tokens are inside the 101) |
| `nature` | real | the call was made in the TD 1 batch |

**The day model** (`td3/traces-day-model.csv`, cell `openrouter:inclusionai/ling-3.0-flash-sante:free:C01`): same question, same `prompt_sha256` (`d25f6373...`), same value 792 800, verdict correct, 648 input and 94 output tokens, `cost_native` 0. Its `nature` is `replay`: the twenty lines are the day's data, replayed, and are not a call made today. No paid route exists for this model, so its API-equivalent cost is N/A, not 0.

## Proof, by command (from the repository root)

| Claim | Command | Expected |
|---|---|---|
| 20 reference rows | `python -c "import csv; print(len(list(csv.DictReader(open('reference-td1.csv', encoding='utf-8')))))"` | 20 |
| Vote table, 2-of-3 and 3-of-5 | `python tableau-vote.py` | 20 rows, C19 is the only change |
| Vote on the four synthetic examples | `python atelier-vote.py` | four JSON lines, nature simulation |
| C09 wrong consensus | `python td2/wrong_consensus.py` | `"outcome": "WRONG CONSENSUS"` for C09 |

Files to open on the screen: [reports/td2.md](../reports/td2.md) (Step 1 and Step 2 sections), [td2/wrong-consensus-C09.md](../td2/wrong-consensus-C09.md).

## Likely questions

- Why does an error stay in n? (It counts as a member of the panel that did not vote: a missing answer must not make a quorum easier to reach.)
- Why does C19 change with 3-of-5? (Three models give 1 990; the fixed panel holds only one of them, and gpt-oss-20b's first attempt failed with HTTP 429.)
- Is C09 a model error or a shared error? (Two different SQL errors, both returning 0: a shared wrong value, not a copy.)
- Is 2-of-3 with north-mini-code safe on C09? (No: it abstains only because north-mini-code failed. Had it answered 0, the panel would have accepted it.)
