# Oral, part 3: rule, repository, video, limits and next steps

Owner: part 3 of [oral-plan.md](oral-plan.md). About 6 minutes. Every figure below was re-run on a fresh clone of the repository on 11 December 2026 (commit `de02d33`), offline, standard library only.

## Outline (speaking notes)

1. **The rule in one sentence.** Each question goes to the cheapest model that answered its whole family correctly in TD 1, and the check depends on what an error costs: nothing for an internal figure on simple families, 2-of-3 on the declared panel P for a customer-facing figure, 3-of-5 plus a deterministic recomputation and a human review for a payout. Source: [reports/td2.md](../reports/td2.md), Step 3, "The rule".
2. **The first model per family** (TD 1 rates, `python td2/rates_by_family.py`): gpt-oss-20b on F1 period (6/6), F3 product list (4/4) and F4 combinations (5/5); gpt-oss-120b on F2 age at a date (4/4, the only model without an error) and F2b age at the order (1/1).
3. **Line 6b, the branch we recommend.** For a customer-facing figure the rule sends every question, whatever the family, to the three members of P = {gpt-oss-120b, gpt-oss-20b, qwen3.8-27b}, k = 2, plus the zero check on F2 and F2b (no model call). When P abstains, no model figure is shown: the figure goes to `td2/recompute.py` or to a person. In the table: 66 attempts, 6 access failures (the HTTP 429 retries: 5 on qwen3.8-27b, 1 on gpt-oss-20b), 60 calls with known tokens, 38 226 input and 13 081 output tokens, 0.03346738 USD API-equivalent, 0.00167337 USD per question, 20 right, 0 wrong, 0 without answer. Real spend N/A (Groq, no dated proof of the free plan).
4. **The fallback.** In the order of the branches of `choose` in `atelier-routage.py`: the next eligible model on included capacity, then wait for the free quota to refill if the request can wait, then the paid gpt-oss-120b route within budget (0.00033 USD per request), then abstain. For the customer branch an unavailable member stays in n and does not vote, so no single model, first or fallback, can show a figure alone.
5. **The simulator.** `python atelier-routage.py` gives the nine scenarios of `routage-apres.jsonl`, nature `simulation`; the "customer figure" scenario reads "2-of-3 quorum on {gpt-oss-120b, gpt-oss-20b, qwen3.8-27b}". Its resources, quotas and costs are scenario inputs, not provider measurements.
6. **The repository** (see the checklist below): public, opens without sign-in, every artefact of the assignment is present except the video.
7. **Limits, then next steps** (sections below). Close with: the decision holds for this batch of twenty questions; it is a reasoned choice, not a guarantee.

## The rule as applied in line 6b, family by family

| Family | Questions | First model (TD 1) | Customer-facing check (6b) | If gpt-oss-120b is unavailable |
|---|---|---|---|---|
| F1 period | C01, C04, C05, C06, C07, C20 | gpt-oss-20b, 6/6 | 2-of-3 on P | 120b stays in n; 20b and qwen must agree |
| F3 product list | C03, C12, C13, C14 | gpt-oss-20b, 4/4 | 2-of-3 on P | same |
| F4 combinations | C15 to C19 | gpt-oss-20b, 5/5 | 2-of-3 on P | same |
| F2 age at a date | C02, C08, C09, C11 | gpt-oss-120b, 4/4 | 2-of-3 on P and zero check | same; no other eligible first model |
| F2b age at the order | C10 | gpt-oss-120b, 1/1 | 2-of-3 on P and zero check | same |

The internal-dashboard branch (line 6a: 36 attempts, 0.00083191 USD per question, 20/0/0) and the payout branch (3-of-5, recomputation, human review) are the same rule with another use; they are not the recommendation.

## The repository: checklist for the panel and for Moodle

Repository: https://github.com/Nayl-git/esilv-next-gen-ai-td

Checked on 11 December 2026 without any credentials:

| Check | Command | Result |
|---|---|---|
| Visibility | `curl -s https://api.github.com/repos/Nayl-git/esilv-next-gen-ai-td` | `"private": false`, `"visibility": "public"` |
| Opens without sign-in | `GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote https://github.com/Nayl-git/esilv-next-gen-ai-td.git HEAD` | returns the hash of `main`, no password asked |
| Fresh clone runs | `git clone ...` then `python3 td3/configuration-calc.py`, `python3 td3/outcomes.py`, `python atelier-routage.py` | all run offline, standard library only |

Artefacts required by the assignment (Step 3):

| Artefact | Where | Status |
|---|---|---|
| Reference | `reference-td1.csv` | present |
| Trace tables | `traces-td1.csv`, `traces-td1.jsonl`, `traces-A.csv` to `traces-E2.csv`, `state-*.jsonl`, `td3/traces-day-model.csv` | present |
| Skeleton with the vote | `skeleton-multi-llm-en.py`, `Orchestrateur.vote_k_sur_n` | present |
| Wrong consensus commented | `td2/wrong-consensus-C09.md`, `td2/wrong_consensus.py` | present |
| Routing rule and simulator outputs | `reports/td2.md` Step 3, `atelier-routage.py`, `routage-avant.jsonl`, `routage-apres.jsonl` | present |
| Configuration table | `td3/configuration-table.csv`, `td3/configuration-table.md` | present |
| Three slides | `td3/slides/td3-slides.pptx`, `.pdf` | present |
| Prompts as they are | `SYSTEM_PROMPT` and `USER_PROMPT_TEMPLATE` in `skeleton-multi-llm-en.py` (see `reports/td1.md`); same `prompt_sha256` for every model on a question | present |
| Demonstration video | | missing: to record (plan below) |
| Session report | `reports/td3.md` | skeleton, to complete |

For Moodle, after the last commit of the session: the repository URL above, the full hash (`git rev-parse HEAD`), and the report at that commit, `https://github.com/Nayl-git/esilv-next-gen-ai-td/blob/<full hash>/reports/td3.md`. Keep the TD 1 and TD 2 entries.

## The demonstration video (to record, about 2 minutes)

The assignment asks for one call, the verdict, the vote.

1. **One call.** `python3 skeleton-multi-llm-en.py --run --cases C01 --models groq:openai/gpt-oss-20b --state td3/video-state.jsonl`: one real call on one question. Show the SQL returned, the value 792 800, the verdict `correct` against the reference, the tokens. Keep the state file and label it in the report as a real call of 11 December (it is not part of the TD 1 batch).
2. **The verdict.** Open the trace line and read `value`, `reference`, `verdict`, `attempts` (the table of [oral-part1.md](oral-part1.md)).
3. **The vote.** `python tableau-vote.py`: the twenty decisions, C19 the only change between 2-of-3 and 3-of-5; then `python td2/wrong_consensus.py` for C09.

If no key is available at recording time, `python3 skeleton-multi-llm-en.py --demo --cases C09` runs the same chain on three simulated models, no network; it must then be called a simulation in the video and in the report.

## Limits written in the report

- **Twenty questions, one run each.** Every frequency (0 wrong of 20 for line 6b) is an observation of this batch, not an error rate. With 0 of 20, the Wilson 95 % interval still goes from 0 % to 16.1 %. Temperature 0 does not guarantee the same answer on a second run.
- **P was chosen in-sample**, after reading the same twenty traces; its 20/20 is optimistic. Two of its members are gpt-oss models of the same family, so their errors may be correlated (their errors did not coincide in TD 1: C02 and C11 were wrong on gpt-oss-20b only).
- **The day model is a replay** of 2026-09-25 (`nature` `replay`), not a call of the day, and has no paid route: its cost is N/A, never 0.
- **Prices and tokens are not from the same date**: prices of 2026-12-02 applied to tokens of 2026-10-21.
- **Real spend N/A on every Groq line**: Groq gives no native cost and no dated proof of the free plan is stored in the repository.
- **The cost of an error (200 USD) and of an abstention (2 USD)** come from the worked example of Lecture 3, slide 33; they are our hypothesis, not a figure from a business.
- **The simulator assumes** its resources, quotas and costs; the fallbacks of the rule were never triggered in the traces (no model was unavailable in TD 1).
- **The recomputation** (`td2/recompute.py`) covers only the five known families; its parameters are written by hand, and 29 February is not handled.
- **Outside the batch**: no free-text question outside the five families, no other database, no load or latency test (`elapsed_seconds` is a sum, as if the calls ran one after the other).

## Next steps

- Store a dated proof of the Groq free plan (console, plan, date) so that the Groq lines can show a real spend of 0 instead of N/A.
- Run a larger batch (new questions per family, several runs per question) to test P out of sample and measure how often the two gpt-oss members are wrong together.
- Replace a gpt-oss member of P by a model of another family if a shared gpt-oss error appears, as the rule already states.
- Apply the modified case of Step 5 in `td3/modified-case.md` (withdrawal of gpt-oss-120b, figures below).
- Record the video and complete `reports/td3.md`.

## Proof, by command (from the repository root)

| Claim | Command | Expected |
|---|---|---|
| First model per family | `python td2/rates_by_family.py` | gpt-oss-20b 6/6, 4/4, 5/5; gpt-oss-120b 4/4, 1/1 |
| Line 6b in the table | `python3 td3/configuration-calc.py` | line 6b: 66 attempts, 6 access failures, 0.00167337 per question, 20/0/0 |
| Simulator after adaptation | `python atelier-routage.py` | nine JSON lines, nature simulation, "customer figure" uses 2-of-3 on P |
| The panels of three | `python td2/panels.py` | P: 20 correct, 0 abstention, 0 wrong |
| Withdrawal of gpt-oss-120b | `python3 td3/outcomes.py --modified` | line 6b: 12 right, 0 wrong, 8 without answer |

Files to open on the screen: [reports/td2.md](../reports/td2.md) (Step 3), [td3/configuration-table.md](configuration-table.md), [td3/decision.md](decision.md).

## Likely questions

- **Where does the 200 USD come from?** The worked example of Lecture 3, slide 33, kept as our hypothesis; in a company the business gives it. The decision does not depend on its exact value: line 6b beats line 2 as soon as line 2 is wrong on more than 0.00064 % of the questions (0.001276 / 200), see [decision.md](decision.md).
- **What changes if gpt-oss-120b is withdrawn?** (`python3 td3/outcomes.py --modified`.) The rule keeps its text: gpt-oss-120b stays in n and does not vote. Line 6b falls to 12 right, 0 wrong, 8 without answer (C02, C09, C10, C11, C15, C16, C17, C19), calls 0.001276 USD per question, total 0.801276 USD per question with 2 USD per abstention. It stays the lowest total that can be computed (line 2 alone: 2.00; line 1: 20.000198; line 5: N/A). The withdrawal costs 0.801276 - 0.001673 = 0.799603 USD per question for this use case. The paid fallback route is the same model, so it is gone too: the abstentions go to the recomputation or to a person. To be confirmed by `td3/modified-case.md` (Step 5).
- **Why is the real spend N/A and not 0?** A 0 needs a dated proof of the free plan; we have none for Groq. OpenRouter gives `cost_native` = 0, which is a proof.
- **Why not the distinct-family panel {gpt-oss-120b, qwen3.8-27b, north-mini-code}?** It never fails silently but abstains on 5 of 20 questions (C09, C10, C16, C17, C19) and north-mini-code has no paid price. P covers the twenty, at the price of a possible correlation, which the rule watches.
- **How do you know the repository opens without sign-in?** Checked with credentials disabled (`ls-remote` above) and through the public GitHub API, on 11 December.
