# TD 3, Step 6: sources of slide 3

Slide 3 is built by [slides/make_slides.py](slides/make_slides.py) (section "Slide 3") into
[slides/td3-slides.pptx](slides/td3-slides.pptx) and its PDF. One line per figure of the slide: its value, the
evidence (a file of the repository with its line number or question identifier, or the command that prints it,
run from the root of the repository) and, for a cost, the inputs that produce it.

Line numbers are those of the file as committed (a CSV row whose SQL spans several lines starts at the line
given). `python td3/outcomes.py` prints the outcomes and the total cost per question;
`python td3/configuration-calc.py` rebuilds the configuration table; `python td3/analysis-calc.py` prints the
tipping point and the intervals.

## Use case and prices (subtitle)

| Figure on the slide | Value | Evidence | Inputs |
|---|---|---|---|
| Cost of an error | 200 USD | [decision.md](decision.md), lines 37-38; first line printed by `python td3/outcomes.py` | hypothesis: value of the worked example of Lecture 3, slide 33 |
| Cost of an abstention | 2 USD | [decision.md](decision.md), line 39; first line printed by `python td3/outcomes.py` | same hypothesis |
| Date of the prices | 2026-12-02 | [day-prices.csv](day-prices.csv), lines 2-4, column `price_date` | source column `price_source`: Groq console, models page |
| Number of questions | 20 | [../reference-td1.csv](../reference-td1.csv), C01 to C20 | |

## The table of slide 3

| Figure on the slide | Value | Evidence | Inputs |
|---|---|---|---|
| Line 1 gpt-oss-20b alone, right / wrong / none | 18 / 2 / 0 | [configuration-table.md](configuration-table.md), line 7; `python td3/outcomes.py`, row "1 gpt-oss-20b alone" | the 2 wrong: [../traces-td1.csv](../traces-td1.csv) line 124 (C02, value 0, reference 590 320) and line 173 (C11, value 322 160, reference 446 690) |
| Line 1, API-equivalent per question | 0.000198 USD (0.00019847) | [configuration-table.md](configuration-table.md), line 7, column "Per question" | 20 answered calls of gpt-oss-20b in [../traces-td1.csv](../traces-td1.csv), lines 119, 124, 129, 135, 140, 145, 150, 155, 161, 167, 173, 179, 183, 189, 195, 202, 209, 218, 235, 244: 12 814 input and 4 975 output tokens. Price line [day-prices.csv](day-prices.csv) line 3 (0.17 / 0.36 USD per million, 2026-12-02). (12 814 x 0.17 + 4 975 x 0.36) / 1e6 = 0.00396938 USD, / 20 = 0.00019847. The refused call of line 234 (C19, HTTP 429) has no token and costs 0 |
| Line 1, actual spend | N/A (Groq, no proof) | [../traces-td1.csv](../traces-td1.csv), column `cost_native`: empty on all 66 Groq rows; [configuration-table.md](configuration-table.md), line 7, column "Real spend" | no dated proof of the Groq free plan is stored, so the real spend is N/A, not 0 |
| Line 1, total cost per question | 20.000198 USD | `python td3/outcomes.py`, row "1 gpt-oss-20b alone", last column | 0.00019847 + 2/20 x 200 + 0/20 x 2 |
| Line 2 gpt-oss-120b alone, right / wrong / none | 20 / 0 / 0 | [configuration-table.md](configuration-table.md), line 8; `python td3/outcomes.py`, row "2 gpt-oss-120b alone" | |
| **Line 2, API-equivalent per question (cost traced to the tokens)** | **0.000397 USD (0.00039738)** | [configuration-table.md](configuration-table.md), line 8, column "Per question" | the 20 calls of gpt-oss-120b in [../traces-td1.csv](../traces-td1.csv), one per question, all HTTP 200: lines 2 (C01), 12 (C02), 6 (C03), 18 (C04), 22 (C05), 26 (C06), 30 (C07), 34 (C08), 40 (C09), 46 (C10), 52 (C11), 58 (C12), 62 (C13), 68 (C14), 74 (C15), 81 (C16), 88 (C17), 98 (C18), 106 (C19), 115 (C20); columns `tokens_prompt` and `tokens_completion` add up to 12 814 input and 5 238 output tokens. Price line [day-prices.csv](day-prices.csv) line 2: gpt-oss-120b, 0.33 USD input and 0.71 USD output per million tokens, dated 2026-12-02. (12 814 x 0.33 + 5 238 x 0.71) / 1e6 = (4 228.62 + 3 718.98) / 1e6 = 0.0079476 USD for 20 questions, / 20 = 0.00039738 USD per question |
| Line 2, actual spend | N/A (Groq, no proof) | as line 1 | |
| Line 2, total cost per question | 0.000397 USD | `python td3/outcomes.py`, row "2 gpt-oss-120b alone", last column | 0.00039738 + 0/20 x 200 + 0/20 x 2 |
| Line 5 2-of-3 of the day, right / wrong / none | 20 / 0 / 0 | [configuration-table.md](configuration-table.md), line 11; `python td3/outcomes.py`, row "5 2-of-3 of the day" | the day model is the replay of [traces-day-model.csv](traces-day-model.csv) |
| Line 5, API-equivalent | N/A (day model) | [day-prices.csv](day-prices.csv), line 7: `inclusionai/ling-3.0-flash-sante:free`, "none: no endpoint serves this model", 2026-12-02 | coverage 40/60 in [configuration-table.md](configuration-table.md), line 11 |
| Line 5, actual spend | N/A (Groq calls) | as line 1 | |
| Line 5, total cost per question | N/A | `python td3/outcomes.py`, row "5 2-of-3 of the day" | a N/A call cost gives a N/A total |
| Line 6b routing rule, right / wrong / none | 20 / 0 / 0 | [configuration-table.md](configuration-table.md), line 13; `python td3/outcomes.py`, row "6b routing rule" | the rule: [../reports/td2.md](../reports/td2.md), lines 190-196 (column "Customer-facing figure") and line 225 (panel P); in the script: [outcomes.py](outcomes.py), line 105 |
| Line 6b, API-equivalent per question | 0.001673 USD (0.00167337) | [configuration-table.md](configuration-table.md), line 13, column "Per question" | the 66 rows of gpt-oss-120b, gpt-oss-20b and qwen3.8-27b in [../traces-td1.csv](../traces-td1.csv) (60 answered, 6 refused at cost 0): 38 226 input and 13 081 output tokens; price lines 2, 3 and 4 of [day-prices.csv](day-prices.csv) (2026-12-02). 0.0079476 (120b) + 0.00396938 (20b) + 0.0215504 (qwen, 12 598 x 0.80 + 2 868 x 4.00) = 0.03346738 USD, / 20 = 0.00167337 |
| Line 6b, actual spend | N/A (Groq, no proof) | as line 1 | |
| Line 6b, total cost per question | 0.001673 USD | `python td3/outcomes.py`, row "6b routing rule", last column | 0.00167337 + 0/20 x 200 + 0/20 x 2 |

## The bullets of slide 3

| Figure on the slide | Value | Evidence | Inputs |
|---|---|---|---|
| Tipping point, line 6b against line 1 | E = 0.01475 USD (0.014749) | [analysis.md](analysis.md), line 14; second line printed by `python td3/analysis-calc.py` | 0.00167337 = 0.00019847 + 2/20 x E, both call costs from [configuration-table.md](configuration-table.md), lines 7 and 13 |
| Interval for 0 wrong of 20 | 0 % to 16.1 % (Wilson, 95 %) | [analysis.md](analysis.md), line 26; `python td3/analysis-calc.py`, line "0 wrong of 20" | n = 20, z = 1.96, 0 wrong for line 6b ([configuration-table.md](configuration-table.md), line 13) |
| Line 5, known subtotal | 0.01191698 USD | [configuration-table.md](configuration-table.md), line 11, column "Known subtotal"; [decision.md](decision.md), line 55 | 0.0079476 (gpt-oss-120b, see line 2) + 0.00396938 (gpt-oss-20b, see line 1); the 20 calls of the day model have no price |
| Number of questions in the limits | 20 | [../reference-td1.csv](../reference-td1.csv) | |

## Check by another pair

Three links followed by Enki MILLET (Pair B) on 11/12/2026, from the files as committed:

1. [configuration-table.md](configuration-table.md), line 13: the column "Per question" of line 6b reads 0.00167337, the slide shows 0.001673 USD. Found.
2. [analysis.md](analysis.md), line 26: "0 | 0.0 % to 16.1 %", the slide shows 0 % to 16.1 %. Found.
3. [../traces-td1.csv](../traces-td1.csv), line 124 (gpt-oss-20b, C02): value 0, reference 590 320, verdict incorrect, one of the 2 wrong of line 1. Found.

The cost traced to the tokens (line 2) was also recomputed from the 20 trace lines and the price line: 0.00039738 USD per question, equal to the table.
