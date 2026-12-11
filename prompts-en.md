# Prompts, as used

Sub-group DIA2-1. One prompt for every model, every question and every session: the prompt of the kit
(pack 2026-10-14-students-1), **unchanged**. It is defined in [skeleton-multi-llm-en.py](skeleton-multi-llm-en.py),
lines 104 to 121 (`SYSTEM_PROMPT`, `USER_PROMPT_TEMPLATE`), and assembled by `build_prompt()`, lines 124 to 128.
There is no variant: no line of the prompt was edited in TD 1, TD 2 or TD 3.

## System message

````text
You write SQLite queries for a small e-commerce database. Reply with exactly one SQLite SELECT statement and nothing else: no explanation, no comments, no markdown other than an optional ```sql fence.
````

## User template

`{schema}` is replaced by the content of [schema.sql](schema.sql) (stripped), `{question}` by the text of the
question in [questions-td1.json](questions-td1.json).

````text
Schema (SQLite):
{schema}

Conventions (binding):
- product.price is the unit price in euro cents, excluding VAT (an integer). Revenue excluding VAT is SUM(quantity_product * price), an integer number of cents.
- orders holds order lines: one row per (order_id, product_id). All lines of an order share the same customer_id and the same date.
- orders.date and customers.insert_date are UTC timestamps stored as text 'YYYY-MM-DD HH:MM:SS'. customers.birth_date is a date stored as text 'YYYY-MM-DD'. Compare them as text or with SQLite date functions.
- A period "from S to E" is closed on the left and open on the right: date >= S AND date < E.
- A customer's age on a day D is the number of completed years: someone born on B is N years old on D when the N-th anniversary of B is on or before D and the (N+1)-th anniversary is after D. "Exactly 25 years old" means completed age 25 on that day, computed from month and day, never from the year difference alone.
- Unless the question says "at the time of the order", ages are computed on the reference date given in the question.
- The query must return exactly one row and one column named revenue_cents. When no order line matches, return 0 (use COALESCE), not NULL.
- Use only the tables above. One SELECT statement, nothing else.

Question: {question}
````

## Fingerprint in the traces

`prompt_sha256` = SHA-256 of `SYSTEM_PROMPT + "\n" + user message`, written in every trace line. It is the same for
every model on a given question, and differs between questions only through `{question}`. Examples:
C01 `d25f63730bdd4980e31c3e5a449f59f3410bcee3a2cfc132d8f38efab03b1bdd`.

| Use | Trace file | Lines | Date | Same prompt |
|---|---|---|---|---|
| TD 1 batch, five models (real calls, retries included) | [traces-td1.csv](traces-td1.csv), [traces-td1.jsonl](traces-td1.jsonl) | 114 | 2026-10-21 | yes, 114 of 114 |
| TD 3 day model (replay supplied with the data of the day) | [td3/traces-day-model.csv](td3/traces-day-model.csv) | 20 | replay of 2026-09-25 | yes, 20 of 20 |

TD 2 and TD 3 made no new model call: they read these traces. Check, from the repository root, offline:

```
python td1/check_prompts.py     # last line: {"ok": true}
```

The script rebuilds the prompt of each question with `build_prompt()` and compares its hash with the
`prompt_sha256` of every trace line.

## Call parameters

The model identifiers and call parameters (output token limit `max_tokens`, batch limits) are read from
[modeles-autorises.json](modeles-autorises.json), not written in the code.
