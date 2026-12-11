# Slides

## The three slides of the assignment (Pair B)

Three slides: [td3-slides.pptx](td3-slides.pptx), PDF export [td3-slides.pdf](td3-slides.pdf).

Rebuild from the root of the repository (needs `python-pptx`; the PDF is exported from the `.pptx`):

```
python td3/slides/make_slides.py
```

1. The models compared: the models x questions table of TD 1 with the day model, the causes of the failures, the dated price of each paid route (read in `traces-td1.csv`, `td3/traces-day-model.csv`, `td3/day-prices.csv`).
2. The quorum and the wrong consensus: the 2-of-3 decisions with and without the day model, the abstentions, the wrong consensus of C09 and what detects it (lines 4 and 5 of `python td3/outcomes.py`).
3. The recommended configuration for a figure shown to the customer: cost of an error, line 6b and its check, the cost per question in two columns, the tipping point, the interval, the limits (figures of `python td3/outcomes.py`, equal to `td3/configuration-table.csv`). The source of each figure is in [../slide3-sources.md](../slide3-sources.md).

## The oral deck (Pair C)

[td3-slides-oral.pptx](td3-slides-oral.pptx), PDF export [td3-slides-oral.pdf](td3-slides-oral.pdf): the deck shown at the
oral of 11 December 2026, one slide per TD (TD 1: the models compared; TD 2: the quorum and the wrong consensus of
C09; TD 3: the recommended configuration). Its figures are those of the three slides above and of
[../analysis.md](../analysis.md); each slide names its source files at the bottom. Speaker plan:
[../oral-plan.md](../oral-plan.md).

```
python td3/slides/make_oral_slides.py
```
