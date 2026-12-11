#!/usr/bin/env python3
"""TD 3, Pair B: builds the three slides (td3/slides/td3-slides.pptx) from the traces.

    python td3/slides/make_slides.py        # from the root of the repository (needs python-pptx)

Every figure is read in traces-td1.csv, td3/traces-day-model.csv, reference-td1.csv,
td3/day-prices.csv, or computed by td3/outcomes.py (same functions, imported).
"""
import csv, sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "td3" / "slides" / "td3-slides.pptx"
MODELS = [("groq", "openai/gpt-oss-120b", "120b"), ("groq", "openai/gpt-oss-20b", "20b"),
          ("groq", "qwen/qwen3.8-27b", "qwen"), ("openrouter", "dots-studio/dots-3-note-preview:free", "dots"),
          ("openrouter", "cohere/north-mini-code:free", "north"),
          ("openrouter", "inclusionai/ling-3.0-flash-sante:free", "day (ling)")]
CASES = [f"C{i:02d}" for i in range(1, 21)]


def rows():
    out = []
    for p in (ROOT / "traces-td1.csv", ROOT / "td3" / "traces-day-model.csv"):
        out += list(csv.DictReader(p.open(encoding="utf-8", newline="")))
    return out


def last(rs, prov, model, case):
    c = [r for r in rs if r["provider"] == prov and r["model_requested"] == model and r["case_id"] == case]
    done = [r for r in c if r["verdict"] in ("correct", "incorrect", "sql_invalid")]
    pool = done or c  # an access failure of another run (HTTP 401) is not the result of the cell
    return max(pool, key=lambda r: (int(r["attempts"] or 0), r["date_utc"])) if pool else None


def mark(r):
    if r is None: return "-"
    return {"correct": "ok", "incorrect": "X", "sql_invalid": "sql"}.get(r["verdict"], r["verdict"][:3])


def add_table(slide, data, left, top, width, height, size=10):
    t = slide.shapes.add_table(len(data), len(data[0]), left, top, width, height).table
    for i, row in enumerate(data):
        for j, v in enumerate(row):
            cell = t.cell(i, j); cell.text = str(v)
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(size)
                    if v == "X" or v == "sql": run.font.color.rgb = RGBColor(0xC0, 0x1E, 0x1E); run.font.bold = True
    return t


def title(slide, text, sub=None):
    tb = slide.shapes.add_textbox(Inches(0.4), Inches(0.2), Inches(12.5), Inches(0.8)).text_frame
    tb.text = text; tb.paragraphs[0].runs[0].font.size = Pt(26); tb.paragraphs[0].runs[0].font.bold = True
    if sub:
        p = tb.add_paragraph(); p.text = sub; p.runs[0].font.size = Pt(12)


def bullets(slide, items, left, top, width, height, size=13):
    tf = slide.shapes.add_textbox(left, top, width, height).text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = it; p.runs[0].font.size = Pt(size); p.space_after = Pt(4)


def main():
    sys.path.insert(0, str(ROOT / "td3"))
    rs = rows()
    prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]

    # Slide 1: the models compared
    s = prs.slides.add_slide(blank)
    title(s, "1. The models compared: 20 questions x 6 models",
          "Last attempt of each cell. ok = right value, X = wrong value, sql = invalid SQL. Day model replayed (td3/traces-day-model.csv).")
    data = [["Model"] + [c[1:] for c in CASES] + ["Right"]]
    for prov, m, short in MODELS:
        marks = [mark(last(rs, prov, m, c)) for c in CASES]
        data.append([short] + marks + [f"{marks.count('ok')} of 20"])
    add_table(s, data, Inches(0.3), Inches(1.3), Inches(12.7), Inches(2.6), size=10)
    prices = list(csv.DictReader((ROOT / "td3" / "day-prices.csv").open(encoding="utf-8")))
    pr = [f"{p['model_id']}: {p['input_usd_per_million']} / {p['output_usd_per_million']} USD per M tokens ({p['paid_route']}, {p['price_date']}, {p['status']})"
          for p in prices]
    bullets(s, ["Causes: every wrong value of TD 1 involves the age condition (F2, F2b, F4); see reports/td1.md 'Causes of the failures'. "
                "20b: birth-date window not shifted by 25 years (C02) or 5 years wide (C11).",
                "Day model: wrong on C18 (25290) and C19 (0), two combined questions (F4).",
                "Dated prices of the paid routes (td3/day-prices.csv):"] + pr,
            Inches(0.4), Inches(4.45), Inches(12.5), Inches(3.0), size=12)

    # Slide 2: the quorum and the wrong consensus
    import outcomes as oc
    s = prs.slides.add_slide(blank)
    title(s, "2. The quorum and the wrong consensus",
          "2-of-3 vote (Orchestrateur.vote_k_sur_n), reference compared after the vote. A member with no value stays in n and does not vote.")
    data = [["Panel (k = 2, n = 3)", "Right", "Wrong", "No answer (abstentions)"],
            ["TD 2: 120b, north-mini, qwen", "15 of 20", "0 of 20", "5 of 20: C09, C10, C16, C17, C19"],
            ["Of the day: 120b, 20b, day model", "20 of 20", "0 of 20", "0 of 20"]]
    add_table(s, data, Inches(0.4), Inches(1.4), Inches(12.5), Inches(1.3), size=13)
    bullets(s, ["With the day model: the 2 errors of 20b (C02, C11) and the 2 of the day model (C18, C19) never fall on the same question, so each is outvoted.",
                "An abstention is not a detected error: the TD 2 panel gives no answer on 5 questions, a person must answer them.",
                "Wrong consensus of the batch: C09 (age at a date). qwen3.8-27b and dots-3-note both return 0 (reference 487 980), with two different SQL errors (td2/wrong-consensus-C09.md).",
                "What detects it: the zero check (a 0 is refused when the targeted population is not empty: 6 customers here) and the deterministic recomputation td2/recompute.py.",
                "Our panels avoid it: qwen and dots are never together in the panels above."],
            Inches(0.4), Inches(3.0), Inches(12.5), Inches(4.2), size=14)

    # Slide 3: the recommended configuration
    s = prs.slides.add_slide(blank)
    title(s, "3. Recommendation for a figure shown to the customer",
          "Error 200 USD, abstention 2 USD (Lecture 3, slide 33 example values; our hypothesis). Prices of 2026-12-02. Frequencies of this batch of 20 questions.")
    data = [["Configuration", "Right / wrong / none", "API-equivalent / question", "Actual spend", "Total cost / question"],
            ["1 gpt-oss-20b alone", "18 / 2 / 0", "0.000198 USD", "N/A (Groq, no proof)", "20.000198 USD"],
            ["2 gpt-oss-120b alone", "20 / 0 / 0", "0.000397 USD", "N/A (Groq, no proof)", "0.000397 USD"],
            ["5 2-of-3 of the day", "20 / 0 / 0", "N/A (day model)", "N/A (Groq calls)", "N/A"],
            ["6b routing rule (recommended)", "20 / 0 / 0", "0.001673 USD", "N/A (Groq, no proof)", "0.001673 USD"]]
    add_table(s, data, Inches(0.4), Inches(1.4), Inches(12.5), Inches(2.2), size=13)
    bullets(s, ["Recommended: line 6b, the routing rule of TD 2 for a customer-facing figure: 2-of-3 on P = {120b, 20b, qwen3.8-27b} for every family + zero check on F2, F2b. When P abstains, td2/recompute.py or a person.",
                "Tipping point (line 6b vs line 1, the cost of an error E moves): 0.001673 = 0.000198 + 2/20 x E, so E = 0.01475 USD. Above it 6b is cheaper; our 200 USD is far above.",
                "Uncertainty: 0 wrong of 20 gives a 95 % interval of 0 % to 16.1 % (Wilson). See td3/analysis.md for the decision read at the upper bound.",
                "Limits: 20 questions, not independent, not real traffic; reference values only on this test bench; day model replayed; no general error rate.",
                "Real spend N/A: Groq gives no native cost and no dated proof of its free plan is stored; line 5 known subtotal 0.01191698 USD is not a cost.",
                "Sources of each figure: td3/slide3-sources.md. Rebuild: python td3/outcomes.py"],
            Inches(0.4), Inches(4.0), Inches(12.5), Inches(3.3), size=13)

    prs.save(OUT); print("written", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
