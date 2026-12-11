#!/usr/bin/env python3
"""Oral version of the presentation: three light slides, one per TD (6 to 7 minutes).

    python td3/slides/make_oral_slides.py     # from the root of the repository (needs python-pptx)

Writes td3/slides/td3-slides-oral.pptx. The figures are those of td3/decision.md,
td3/configuration-table.md and reports/td2.md; they are not recomputed here.
The three slides of Pair B (td3/slides/td3-slides.pptx) are the dense reference version.
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = Path(__file__).resolve().parent / "td3-slides-oral.pptx"
NAVY, TEAL, GREEN, AMBER, RED = (RGBColor(0x1F, 0x3A, 0x5F), RGBColor(0x1B, 0x7F, 0x8C),
                                 RGBColor(0x2E, 0x8B, 0x57), RGBColor(0xC7, 0x7C, 0x0E), RGBColor(0xB0, 0x30, 0x30))
GRAY, LIGHT, WHITE, INK = (RGBColor(0x5A, 0x64, 0x72), RGBColor(0xEE, 0xF2, 0xF6),
                           RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0x22, 0x2B, 0x36))
FONT = "Calibri"


def text(slide, x, y, w, h, runs, size=18, color=INK, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """runs: a string, or a list of paragraphs, each a string or a list of (text, bold, color) tuples."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(6)
        parts = para if isinstance(para, list) else [(para, bold, color)]
        for t, b, c in parts:
            r = p.add_run()
            r.text = t
            r.font.name, r.font.size, r.font.bold, r.font.color.rgb = FONT, Pt(size), b, c
    return box


def rect(slide, x, y, w, h, fill, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
    s.shadow.inherit = False
    return s


def frame(prs, tag, headline, sub, source, notes):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    rect(slide, 0, 0, 13.333, 0.18, NAVY)
    rect(slide, 0.6, 0.55, 0.95, 0.42, TEAL)
    text(slide, 0.6, 0.55, 0.95, 0.42, tag, size=16, color=WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(slide, 1.7, 0.45, 11.0, 0.8, headline, size=30, color=NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(slide, 0.6, 1.3, 12.1, 0.5, sub, size=16, color=GRAY)
    text(slide, 0.6, 6.95, 12.1, 0.4, source, size=11, color=GRAY)
    slide.notes_slide.notes_text_frame.text = notes
    return slide


def card(slide, x, y, w, h, big, small, color):
    rect(slide, x, y, w, h, LIGHT)
    rect(slide, x, y, 0.09, h, color)
    text(slide, x + 0.25, y + 0.08, w - 0.35, 0.9, big, size=36, color=color, bold=True)
    text(slide, x + 0.25, y + 0.98, w - 0.35, h - 1.0, small, size=14, color=GRAY)


def panel(slide, x, y, w, h, title, bullets):
    rect(slide, x, y, w, h, LIGHT)
    text(slide, x + 0.2, y + 0.12, w - 0.4, 0.45, title, size=18, color=NAVY, bold=True)
    text(slide, x + 0.2, y + 0.62, w - 0.4, h - 0.7, bullets, size=15)


def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)

    # ---- slide 1: TD 1
    s = frame(prs, "TD 1", "Five free models, one test: only one got all 20 right",
              "20 SQL revenue questions, one reference per question, compared after the answer.",
              "Sources: traces-td1.csv, td3/traces-day-model.csv (day model replayed), reference-td1.csv, reports/td1.md",
              "TD 1. We asked five free models, plus the model of the day, to write SQL for 20 revenue questions on the shop database. "
              "For each question we have a reference figure, computed by our own SQL, and it is compared only after the model has answered. "
              "Take C01: the revenue from 1 March to 1 June is 792 800 cents; each trace line records the value, the verdict, the attempt and the tokens. "
              "The result: gpt-oss-120b gets 20 of 20, gpt-oss-20b and the day model 18, qwen and dots 14, north-mini-code 11. "
              "Every wrong value involves the age condition, for example gpt-oss-20b does not shift the birth-date window by 25 years on C02. "
              "The day model is a replay, not a call made today. These are observations on 20 questions, not error rates.")
    bars = [("gpt-oss-120b", 20, GREEN), ("gpt-oss-20b", 18, TEAL), ("day model (replay)", 18, GRAY),
            ("qwen3.8-27b", 14, AMBER), ("dots-3-note", 14, AMBER), ("north-mini-code", 11, RED)]
    text(s, 0.6, 1.95, 6.6, 0.4, "Right answers out of 20", size=18, color=NAVY, bold=True)
    for i, (name, n, c) in enumerate(bars):
        y = 2.55 + i * 0.72
        text(s, 0.6, y, 2.3, 0.5, name, size=16, anchor=MSO_ANCHOR.MIDDLE)
        rect(s, 2.95, y + 0.05, 4.0 * n / 20, 0.42, c)
        text(s, 2.95 + 4.0 * n / 20 + 0.1, y, 0.9, 0.5, str(n), size=18, bold=True, color=c, anchor=MSO_ANCHOR.MIDDLE)
    panel(s, 7.7, 1.95, 5.0, 4.75, "What we learned", [
        [("The cause is the same. ", True, INK), ("Every wrong value involves the age condition (completed age at a date or at the order).", False, INK)],
        [("One trace line is enough to audit. ", True, INK), ("Value, verdict, attempt, tokens: C01 = 792 800 cents, correct.", False, INK)],
        [("A good score is not a guarantee. ", True, INK), ("20 questions, one run per cell: an observation of this batch.", False, INK)],
    ])

    # ---- slide 2: TD 2
    s = frame(prs, "TD 2", "A quorum is not a proof: two models agreed on a wrong 0",
              "Fixed 2-of-3 panel {gpt-oss-120b, north-mini-code, qwen3.8-27b} on the 20 TD 1 questions.",
              "Sources: reports/td2.md (Steps 1 and 2), td2/wrong-consensus-C09.md, td2/recompute.py, tableau-vote.py",
              "TD 2. We built a vote: a figure is accepted only if two of three models give the same value; an error or an unavailable model stays in n and casts no vote. "
              "On the 20 questions the fixed panel gives 15 right answers, 5 abstentions and no wrong figure. "
              "But there is one wrong consensus in our batch: C09, the revenue of customers exactly 25 years old. qwen and dots both return 0 for a reference of 487 980 cents, through two different SQL errors. "
              "The fixed panel abstains on C09 only because north-mini-code failed; a panel holding qwen and dots would have accepted the 0. "
              "Two things catch it: a zero check, which refuses a 0 when the targeted population is not empty, and a deterministic recomputation of the figure without any model. "
              "On the TD 1 figures the recomputation rejects the 19 wrong ones and accepts the 77 correct ones. When the panel abstains, no model figure is shown.")
    card(s, 0.6, 1.95, 3.9, 1.95, "15 right", "figures decided by the 2-of-3 vote", GREEN)
    card(s, 4.72, 1.95, 3.9, 1.95, "5 abstentions", "C09, C10, C16, C17, C19: no figure is shown", AMBER)
    card(s, 8.84, 1.95, 3.9, 1.95, "0 wrong", "no wrong figure accepted by the fixed panel", TEAL)
    panel(s, 0.6, 4.15, 6.0, 2.65, "C09: the shared wrong value", [
        "qwen3.8-27b and dots-3-note both return 0 (reference 487 980 cents: 6 customers, 68 order lines).",
        "Two different SQL errors, the same result.",
        "The fixed panel abstains only by luck: north-mini-code failed.",
    ])
    panel(s, 6.8, 4.15, 5.94, 2.65, "What catches it", [
        "Zero check: a 0 is refused when the targeted population is not empty.",
        "Recomputation without a model (td2/recompute.py): rejects the 19 wrong figures of TD 1, accepts the 77 correct ones.",
        "When the panel abstains: recompute, or a person.",
    ])

    # ---- slide 3: TD 3
    s = frame(prs, "TD 3", "Cheapest per call is not cheapest per answer",
              "Use case: a figure shown to the customer. An error costs 200 USD, an abstention 2 USD (hypotheses).",
              "Sources: td3/configuration-table.md, td3/decision.md, td3/day-prices.csv (prices of 2 December 2026)",
              "TD 3. We priced each configuration with the dated prices of the day and added what an error costs. The use case is a figure shown to the customer: 200 USD for an error, 2 USD for an abstention. "
              "gpt-oss-20b alone is almost free per call, but its 2 wrong answers out of 20 cost 20 USD per question. gpt-oss-120b alone costs 0.0004 USD with no wrong answer, but it is one model with no check. "
              "Our recommendation is line 6b: the routing rule of TD 2, a 2-of-3 quorum plus the zero check, at 0.0017 USD per question. It pays back its extra 0.0013 USD as soon as the single model is wrong on more than about six questions in a million, and it beats the 20b as soon as an error costs more than 1.5 cents. "
              "What we do not know: 0 wrong out of 20 is compatible with up to 16 percent. The 200 USD is a hypothesis. The real spend is N/A because we hold no dated proof of the free plan. The day model is replayed.")
    card(s, 0.6, 1.95, 3.9, 1.95, "20.00 USD", "gpt-oss-20b alone: 2 wrong of 20 x 200 USD", RED)
    card(s, 4.72, 1.95, 3.9, 1.95, "0.000397 USD", "gpt-oss-120b alone: 0 wrong, but no check", AMBER)
    card(s, 8.84, 1.95, 3.9, 1.95, "0.001673 USD", "line 6b: quorum + zero check, 0 wrong, 0 abstention (recommended)", GREEN)
    panel(s, 0.6, 4.15, 6.0, 2.65, "Why line 6b", [
        "A customer figure needs a check. 6b costs 0.001276 USD more than the 120b alone.",
        "It beats the 20b as soon as an error costs more than 0.01475 USD.",
    ])
    panel(s, 6.8, 4.15, 5.94, 2.65, "What we do not know", [
        "0 wrong of 20 could hide up to 16.1 % (Wilson 95 %).",
        "200 USD and 2 USD are hypotheses. Real spend is N/A: no dated proof of the free plan.",
        "20 questions, one run each, day model replayed.",
    ])
    prs.save(OUT)
    print("written", OUT)


if __name__ == "__main__":
    build()
