# TD 3, Step 3: oral presentation, split in three parts

Status: draft plan. Names to fill in. Source: [enonce-td3-en](../enonce-td3-en.md), Step 3: 20 minutes per sub-group, each member presents one part; the panel's questions refer back to the traces.

Timing: 20 minutes in all. About 6 minutes per member, plus about 2 minutes for questions to the member who is asked.

## Member 1: reference, traces, vote, wrong consensus (about 6 min)

- The reference: `reference-td1.csv`, the twenty questions, one example question with its SQL.
- The traces: `traces-td1.csv`, `td3/traces-day-model.csv`; how a trace line is read (value, verdict, attempt).
- The vote: `vote_k_sur_n` in `skeleton-multi-llm-en.py`; the 2-of-3 table (15 / 5 / 0) from [reports/td2.md](../reports/td2.md), Step 1.
- The wrong consensus: C09, qwen3.8-27b and dots-3-note both return 0 for 487 980; the fixed panel abstains.
- Proof: `python tableau-vote.py` and `python td2/wrong_consensus.py`.

Likely questions: why does an error stay in n? Why does C19 change with 3-of-5? (retry after HTTP 429.)

## Member 2: configurations, costs, decision, equilibrium and interval (about 6 min)

- The configuration table: `td3/configuration-table.md`, eight lines, prices dated 2 December 2026 (`td3/day-prices.csv`).
- One hand calculation: line `groq:openai/gpt-oss-120b:C01`, 638 and 101 tokens, 0.00028225 USD.
- The use case and the decision: line 6b, customer-facing figure, [td3/decision.md](decision.md).
- Equilibrium: the cost of an error at which line 6b and line 1 cost the same, 0.01475 USD ("E = 0.01475" on the slide, to be checked by C).
- Interval: 0 wrong of 20 gives 0 % to 16.1 % (Wilson 95 %).
- Proof: `python td3/configuration-calc.py`, `python td3/outcomes.py`.

Likely questions: why is line 6b not line 2 (gpt-oss-120b alone, 0.000397)? Answer: no check, one model; break-even at 0.00064 % wrong.

## Member 3: rule, repository, video, limits and next steps (about 6 min)

- The routing rule of TD 2 as applied in line 6b: families, first model, check, fallback, from [td2/](../td2/) and `atelier-routage.py`.
- The limits written in the report: 20 questions, one run each, replayed day model, real spend N/A on Groq lines, no dated proof of the free plan.
- The repository opens without sign-in: check on a fresh clone; the commit hash and the report link for Moodle.
- The demonstration video: one call, the verdict, the vote (to record; not yet in the repository).
- Next steps: what we would change (a dated proof of the free plan, a larger batch, the modified case of Step 5).

Likely questions: where does the 200 USD come from? (Lecture 3 worked example, slide 33, plus our hypothesis.) What changes if the day model is withdrawn? (`td3/outcomes.py --modified`.)

## Before the oral

- Each member opens the file of their part and can point to the line that proves each figure.
- Slide 3 figures are listed in `td3/slide3-sources.md` (still empty).
- Confirm the names of the three members and their parts.
