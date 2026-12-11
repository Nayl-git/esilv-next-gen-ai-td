# Lab kit, Trustworthy generative AI, ESILV DIA2-1

> Final. Pack 2026-10-14-students-1. Set your machine up with [Before TD 1](../before-td1-en.html).

Kit of 14 October 2026 for the three sessions of 21 October, 18 November and
11 December. The database and the twenty questions are the same for every
sub-group. Read the environment guide first and finish preparation by 18 October inclusive; each assignment gives the schedule of its afternoon.

## Sub-group DIA2-1

This repository is the shared repository of sub-group **DIA2-1** (class DIA2) for TD 1 to TD 3. Kit pack
`2026-10-14-students-1` (TD 1 and TD 2); TD 3 follows the final assignment of pack `2026-12-11-students-8`
(the local copy [enonce-td3-en.md](enonce-td3-en.md) is the older version of the kit, kept unchanged).

Members (pair of TD 3; the pairs of TD 1 and TD 2 are in each report):

| Name | GitHub account | TD 3 pair |
|---|---|---|
| Felicia AFONSO | FeliciaEsilv | A |
| Amandine BARANGER | AmandineBaranger | A |
| Ambre DEBROU | ambrere | A |
| Enki MILLET | enkimlt | B |
| Franck TANKHAPANYA | francktank | B |
| Sina BALAEI | SinaESILV | B |
| Nayl SAIFOUDINE | Nayl-git | C |
| Pierre BOUDRAA | PierreBOUDRAA | C |
| Noham SANTENAC | nohamsantenac | C |

| Session | Folder | Report | Results |
|---|---|---|---|
| TD 1, 21 October 2026 | [td1/](td1/README.md) | [reports/td1.md](reports/td1.md) | [prompts-en.md](prompts-en.md), [reference-td1.csv](reference-td1.csv), [traces-td1.csv](traces-td1.csv), [model-question-comparison-en.csv](model-question-comparison-en.csv), [five-model-summary-en.csv](five-model-summary-en.csv) |
| TD 2, 18 November 2026 | [td2/](td2/README.md) | [reports/td2.md](reports/td2.md), hand-in by 22 November | vote: [skeleton-multi-llm-en.py](skeleton-multi-llm-en.py), [tableau-vote.py](tableau-vote.py); wrong consensus: [td2/wrong-consensus-C09.md](td2/wrong-consensus-C09.md), [td2/wrong_consensus.py](td2/wrong_consensus.py); routing: [atelier-routage.py](atelier-routage.py), [routage-avant.jsonl](routage-avant.jsonl), [routage-apres.jsonl](routage-apres.jsonl) |
| TD 3, 11 December 2026 | [td3/](td3/README.md) | [reports/td3.md](reports/td3.md), hand-in by 13 December | configuration table: [td3/configuration-table.md](td3/configuration-table.md), [td3/configuration-calc.py](td3/configuration-calc.py); decision: [td3/decision.md](td3/decision.md); analysis: [td3/analysis.md](td3/analysis.md); slides: [td3/slides/td3-slides.pdf](td3/slides/td3-slides.pdf), oral deck (one slide per TD) [td3/slides/td3-slides-oral.pdf](td3/slides/td3-slides-oral.pdf); modified case: [td3/modified-case.md](td3/modified-case.md); sources of slide 3: [td3/slide3-sources.md](td3/slide3-sources.md); reviews: [A](td3/review-A.md), [B](td3/review-B.md), [C](td3/review-C.md) |

The kit scripts, the database and the TD 1 result files stay at the repository root: the scripts look for them there. Each `tdN/` folder holds the README that indexes that session.

### Environment and replay

- Database: `data/boutique.sqlite`, SHA-256 `0077e235adc2ca647b484e3083c98a6d7cae3ef3655ce366a299caf13398fec2` (from [data/manifest.json](data/manifest.json)), never modified; `python verify-data.py` checks it and the three CSV files (last object `"ok": true`).
- Python 3 (3.13 on the machine of the last check), standard library only; `python-pptx` only to rebuild the slides. API keys stay in environment variables of each member's machine ([guide-environnement-etudiant-en](guide-environnement-etudiant-en.md)), never in the repository; `.gitignore` is kept at the root.
- Models and call parameters are read from [modeles-autorises.json](modeles-autorises.json). The prompt, unchanged from the kit, is in [prompts-en.md](prompts-en.md).
- Only TD 1 made model calls (21 October 2026, 114 trace lines). TD 2 and TD 3 replay the stored traces; the TD 3 day model is a replay supplied with the data of the day.

Every command below runs from the root of a fresh clone, offline:

```
python verify-data.py                                         # database and CSV hashes
python td1/check_prompts.py                                   # every trace line was made with the prompt of prompts-en.md
python skeleton-multi-llm-en.py --rates --state traces-td1.jsonl   # TD 1: accuracy per model
python atelier-vote.py                                        # TD 2: the vote on the synthetic examples
python tableau-vote.py                                        # TD 2: the twenty decisions, 2-of-3 and 3-of-5
python td2/wrong_consensus.py                                 # TD 2: the wrong consensus of C09 and its check
python atelier-routage.py                                     # TD 2: the routing rule on the scenarios
python td3/configuration-calc.py                              # TD 3: the configuration table
python td3/outcomes.py                                        # TD 3: outcomes and total cost per question
python td3/analysis-calc.py                                   # TD 3: tipping point and intervals
python td3/modified-case-calc.py                              # TD 3: the modified case of the day
```

Open blocks: none at the hand-in. The limits of each session (twenty questions, real spend N/A on the Groq lines, the day model replayed) are written in each report.

## Before the first session

| File | Role |
|---|---|
| [guide-environnement-etudiant-en](guide-environnement-etudiant-en.html) | Install Python, create the two free accounts and the keys, then run `check_access.py`. |
| `check_access.py` | Checks your Python version, the hash of the database and the access to every authorised model; one OK or KO per line. |
| `modeles-autorises.json` | The authorised models: exact identifiers, call parameters and batch limits, read by `check_access.py` and by the skeleton. |
| `.gitignore` | Keeps environment files, keys, virtual environments and caches out of your public repository. Keep it at the root of the repository. |

## The three assignments

| File | Role |
|---|---|
| [enonce-td1-en](enonce-td1-en.html) | TD 1: compare the authorised models on the same twenty questions. |
| [enonce-td2-en](enonce-td2-en.html) | TD 2: the k-of-n vote, then the routing rule of your sub-group. |
| [enonce-td3-en](enonce-td3-en.html) | TD 3: quantify each configuration, choose one for a named use case, present it. |
| [consigne-etudiante-en](consigne-etudiante-en.html) | The protocol: task, schema, conventions, accounts, call rules, models, calls planned, offline fallback, hand-in, the twenty questions. |

## The case

| File | Role |
|---|---|
| `data/boutique.sqlite` | The database, identical for every sub-group. Never modify it. |
| `data/product.csv`, `data/customers.csv`, `data/orders.csv` | The same data as CSV files, for a spreadsheet or a check by hand. |
| `data/manifest.json` | SHA-256 hashes of the database and of the CSV files, row counts, integrity checks. |
| `schema.sql` | The three tables, sent to the models in the prompt. |
| [questions-td1-en](questions-td1-en.html) | The twenty questions, without answers. |
| `questions-td1.json` | The same questions, read by the skeleton. |
| `reference-td1.csv` | Template of step 1 of TD 1: your reference query and its value for each question. |

## The code

| File | Role |
|---|---|
| `skeleton-multi-llm-en.py` | The orchestrator skeleton: prompt, clients, sandboxed execution, verdict, trace table, rates. The k-of-n vote is yours to write in TD 2. |
| `sandbox_sqlite.py` | Read-only SQLite sandbox, used by the skeleton for every query a model returns. |
| `atelier-vote.py` | Runs your vote on four synthetic examples, then on the stored traces of one question. No network. |
| `atelier-routage.py` | Reads the decisions of a routing rule on seven scenarios with synthetic resources, then you adapt it to your own rule. No network. |

## Reading a portfolio and a cost

| File | Role |
|---|---|
| [portefeuille-modeles-en](portefeuille-modeles-en.html) | Sixty model and access pairs in five capability groups, with public index, prices and access routes. |
| `portefeuille-modeles-2026-09-28.csv` | The same table as a CSV file, for a spreadsheet. |
| [methode-cout-en](methode-cout-en.html) | The step-by-step method: read the tokens of a trace, choose a dated price, compute one call, one configuration, then an annual bill. |

## TD 1 summaries

| File | Role |
|---|---|
| `model-question-comparison-en.csv` | One final result per model/question, verdict, explanation and raw-trace pointer; display its pivot matrix. |
| `five-model-summary-en.csv` | Five models, documented index and prices, access and results by family. |
| [comparison-example-en](comparison-example-en.html) | Column definitions and a fictional presentation example, unrelated to lab answers. |

## Inventory

| File | Role |
|---|---|
| `manifest.json` | SHA-256 hash of every file of this kit. |

## Start

```bash
cd kit-td1
python3 check_access.py                       # Python, database hash, one probe per authorised model
python3 skeleton-multi-llm-en.py --demo       # the whole chain on three simulated models, no key, no network
python3 atelier-routage.py                    # the seven routing scenarios, no network
```

Then step 1 of [enonce-td1-en](enonce-td1-en.html): fill in `reference-td1.csv`. Step 2 uses the allocation and `--models` / `--cases` commands in the assignment. The base batch is 100 cells (60 Groq, 40 OpenRouter); controls and retries are separate, with at most one retry per cell. Each operator checks their own allowance. Keep the CSV and JSONL attempts.

The assessment sheet, the hand-in page and the hand-in templates are one folder above this runnable kit. [Before TD 1](../before-td1-en.html) gives the preparation steps to follow before the first session.
