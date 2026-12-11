# TD 3, Step 3: oral presentation, three slides, 6 to 7 minutes

Status: plan used for the oral of 11/12/2026.

Format: three slides, one per TD (TD 1, TD 2, TD 3), each presented by one member, about 2 minutes each, plus about 30 seconds of margin: 6 to 7 minutes in all. The deck is [slides/td3-slides-oral.pptx](slides/td3-slides-oral.pptx) (PDF: [slides/td3-slides-oral.pdf](slides/td3-slides-oral.pdf)); the three slides of the assignment, [slides/td3-slides.pptx](slides/td3-slides.pptx), hold the detailed tables. The panel's questions refer back to the traces: where this figure comes from, which line shows it.

Note: the local copy of the assignment ([../enonce-td3-en.md](../enonce-td3-en.md)) is an older version (20 minutes per sub-group, a demonstration video); the final assignment online (pack 2026-12-11-students-8) sets an oral of 5 to 7 minutes and asks for no video.

## Slide 1, TD 1: the models compared (member 1, about 2 min)

- The reference: `reference-td1.csv`, 20 questions; one example, C01 (792 800 cents).
- The traces: `traces-td1.csv`, 114 rows, 5 models; the day model is replayed (`td3/traces-day-model.csv`).
- The table of 20 questions x 6 models: gpt-oss-120b 20 of 20, gpt-oss-20b 18, day model 18, qwen 14, dots 14, north-mini 11.
- The cause of the failures: every wrong value involves the age condition.
- Long notes: [oral-part1.md](oral-part1.md) (reference, traces, how a trace line is read).

## Slide 2, TD 2: the quorum and the wrong consensus (member 3, about 2 min, plus 20 s for the repository)

- The vote: fixed 2-of-3 panel, 15 correct, 5 abstentions, 0 wrong; 3-of-5, 16 / 4 / 0; C19 is the only change (1 990, after a retry).
- The wrong consensus: C09, qwen and dots both return 0 for 487 980, with two different SQL errors.
- What detects it: the zero check and the deterministic recomputation (`td2/recompute.py`).
- The repository opens without sign-in.
- Long notes: [oral-part1.md](oral-part1.md), sections vote and wrong consensus.

## Slide 3, TD 3: the recommendation (member 2, about 2.5 min)

- The use case: a figure shown to the customer; an error 200 USD, an abstention 2 USD (hypotheses, Lecture 3 slide 33).
- The configurations: two cost columns, API-equivalent and real spend, never added; real spend N/A on Groq lines.
- The decision: line 6b, the 2-of-3 quorum on P plus the zero check; total 0.001673 USD per question, against 0.000397 for gpt-oss-120b alone.
- The tipping point 0.01475 USD per error and the Wilson interval 0 % to 16.1 %.
- The limits: 20 questions, one run per cell, day model replayed.
- Long notes: [oral-part2.md](oral-part2.md).

## Before the oral

- Each member rehearses their slide aloud with a timer: 2 minutes, not more.
- Each member can point to the line that proves each figure of their slide.
- Slide 3 refers to `td3/analysis.md` and `td3/slide3-sources.md`: both must contain something before the oral.
- Confirm the names and the assignment of the three slides.
