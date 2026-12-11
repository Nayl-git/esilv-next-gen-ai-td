#!/usr/bin/env python3
"""TD 3, Step 1 (Pair A): the configuration table on the data of the day.

Offline, standard library only, no network call. Reads:
    traces-td1.csv               our TD 1 traces (nature real)
    reference-td1.csv            the twenty reference values (compared AFTER each decision)
    td3/traces-day-model.csv     the twenty replay lines of the day model
    td3/day-prices.csv           the dated prices of the day (they replace the 05/10/2026 kit prices)
and uses Orchestrateur.vote_k_sur_n of skeleton-multi-llm-en.py for every quorum.

Writes td3/configuration-table.csv (columns of the template configuration-comparison-en.csv,
plus `coverage`) and td3/configuration-table.md.

    python3 td3/configuration-calc.py            # run from the repository root
"""
import csv
import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
TD3 = ROOT / "td3"
QUESTIONS = [f"C{i:02d}" for i in range(1, 21)]
N_QUESTIONS = 20

G120 = ("groq", "openai/gpt-oss-120b")
G20 = ("groq", "openai/gpt-oss-20b")
QWEN = ("groq", "qwen/qwen3.8-27b")
NORTH = ("openrouter", "cohere/north-mini-code:free")
DOTS = ("openrouter", "dots-studio/dots-3-note-preview:free")
DAY = ("openrouter", "inclusionai/ling-3.0-flash-sante:free")
P = [G120, G20, QWEN]  # panel P declared by the TD 2 routing rule

# TD 2 routing rule, families (td2/rates_by_family.py)
FAMILY = {}
for fam, cases in {
    "F1": ["C01", "C04", "C05", "C06", "C07", "C20"],
    "F2": ["C02", "C08", "C09", "C11"],
    "F2b": ["C10"],
    "F3": ["C03", "C12", "C13", "C14"],
    "F4": ["C15", "C16", "C17", "C18", "C19"],
}.items():
    for c in cases:
        FAMILY[c] = fam

TEMPLATE_COLUMNS = [
    "configuration", "panel", "threshold", "case_ids", "nature", "questions_submitted",
    "correct", "incorrect", "abstentions", "access_failures", "attempts",
    "known_usage_attempts", "costed_attempts", "input_tokens", "output_tokens",
    "elapsed_seconds", "actual_spend_usd_ex_tax", "actual_spend_evidence",
    "api_equivalent_usd_ex_tax", "known_subtotal_usd_ex_tax",
    "api_equivalent_per_question_usd_ex_tax", "price_date", "price_source",
    "trace_file", "limitations",
]
COLUMNS = TEMPLATE_COLUMNS + ["coverage"]


def short(member):
    return member[1].split("/")[-1].replace(":free", "").replace("-preview", "")


def usd(x):
    return "N/A" if x is None else f"{x:.8f}"


# ---------------------------------------------------------------- inputs
def load_prices():
    """model_id -> dict(input, output, date, source); input/output None when not documented."""
    prices = {}
    with (TD3 / "day-prices.csv").open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            def num(v):
                try:
                    return float(v)
                except (TypeError, ValueError):
                    return None
            prices[(r["provider"], r["model_id"])] = {
                "input": num(r["input_usd_per_million"]),
                "output": num(r["output_usd_per_million"]),
                "date": r["price_date"], "source": r["price_source"], "route": r["paid_route"],
            }
    return prices


def load_traces():
    rows = []
    with (ROOT / "traces-td1.csv").open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["nature"] == "real":
                r["_file"] = f"traces-td1.csv ({r['source_file']})"
                rows.append(r)
    with (TD3 / "traces-day-model.csv").open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            r["_file"] = "td3/traces-day-model.csv"
            rows.append(r)
    return rows


def load_reference():
    with (ROOT / "reference-td1.csv").open(newline="", encoding="utf-8") as fh:
        return {r["case_id"]: int(r["revenue_cents"]) for r in csv.DictReader(fh)}


def load_vote():
    spec = importlib.util.spec_from_file_location("student_skeleton", ROOT / "skeleton-multi-llm-en.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return lambda proposals, k: module.Orchestrateur.vote_k_sur_n(None, proposals, k)


# ---------------------------------------------------------------- one call
def call_kind(r):
    """'answer' (tokens known), 'refused' (HTTP status, no answer) or 'network' (no status)."""
    if r["http_status"] == "200" and r["tokens_prompt"] != "":
        return "answer"
    if r["http_status"] not in ("", "200"):
        return "refused"
    return "network"


def call_cost(r, prices):
    """API-equivalent cost of one call at the prices of the day, or None (N/A)."""
    kind = call_kind(r)
    if kind == "refused":
        return 0.0  # refused before any answer: costs 0, the HTTP status is the proof
    if kind == "network":
        return None
    p = prices.get((r["provider"], r["model_requested"]))
    if not p or p["input"] is None or p["output"] is None:
        return None  # no dated price of a paid route of the exact same model
    # tokens_completion already holds the reasoning tokens on the Groq routes: counted once
    return (int(r["tokens_prompt"]) * p["input"] + int(r["tokens_completion"]) * p["output"]) / 1_000_000


def actual_spend(r):
    """Real spend of one call, or None (N/A)."""
    if r["cost_native"] != "":
        return float(r["cost_native"])
    if call_kind(r) == "refused":
        return 0.0
    return None  # Groq gives no native cost and no proof of the free plan is stored


# ---------------------------------------------------------------- outcomes
def last_row(rows, member, case):
    """Last attempt of a cell: highest attempt number, ties broken by date_utc (review-A, finding 2).

    dots-3-note has two rows with attempts = 1 on C01 to C08 (HTTP 401 of state-E, answer of state-E2):
    the later date wins, whatever the order of the rows in the file. Same rule as outcomes.py.
    """
    cand = [r for r in rows
            if (r["provider"], r["model_requested"]) == member and r["case_id"] == case]
    return max(cand, key=lambda r: (int(r["attempts"] or 0), r.get("date_utc", ""))) if cand else None


def proposal(rows, member, case):
    r = last_row(rows, member, case) or {}
    value = r.get("value", "")
    valid = r.get("verdict") in {"correct", "incorrect"} and value not in (None, "")
    return SimpleNamespace(provider=member[0], model_requested=member[1],
                           value=int(value) if valid else None,
                           verdict="executed" if valid else "error")


def decide(rows, plan, case, vote):
    """plan = (members, k). k None: one model alone. Returns the delivered value or None."""
    members, k = plan
    if k is None:
        return proposal(rows, members[0], case).value
    d = vote([proposal(rows, m, case) for m in members], k)
    return d["value"] if d["consensus"] else None


# ---------------------------------------------------------------- one configuration
def configuration(name, threshold, plans, rows, prices, ref, vote, nature, limitations):
    """plans: case -> (members, k). Every call of every member called on a case is counted."""
    called = []
    for case in QUESTIONS:
        members, _ = plans[case]
        for m in members:
            called += [r for r in rows if (r["provider"], r["model_requested"]) == m and r["case_id"] == case]

    answers = [r for r in called if call_kind(r) == "answer"]
    refused = [r for r in called if call_kind(r) == "refused"]
    costs = [call_cost(r, prices) for r in called]
    costed = [r for r in answers if call_cost(r, prices) is not None]
    total = None if any(c is None for c in costs) else sum(costs)
    subtotal = sum(c for c in costs if c is not None)
    spends = [actual_spend(r) for r in called]
    spend = None if any(s is None for s in spends) else sum(spends)

    correct = incorrect = abstentions = 0
    per_case = {}
    for case in QUESTIONS:
        value = decide(rows, plans[case], case, vote)
        if value is None:
            abstentions += 1
            per_case[case] = "abstention"
        elif value == ref[case]:
            correct += 1
            per_case[case] = "correct"
        else:
            incorrect += 1
            per_case[case] = f"incorrect ({value})"
    assert correct + incorrect + abstentions == N_QUESTIONS

    models = []
    for case in QUESTIONS:
        for m in plans[case][0]:
            if m not in models:
                models.append(m)
    priced = [m for m in models if prices.get(m) and prices[m]["input"] is not None]
    unpriced = [m for m in models if m not in priced]
    price_date = "; ".join([f"{short(m)} {prices[m]['date']}" for m in priced]
                           + [f"{short(m)} N/A (no paid route of the same model, day-prices.csv)" for m in unpriced])
    price_source = "; ".join([f"{short(m)} {prices[m]['source']} ({prices[m]['route']})" for m in priced]
                             + [f"{short(m)} {prices[m]['source'] if m in prices else 'N/A'}" for m in unpriced])

    # evidence of the real spend
    ev = []
    native = [r for r in called if r["cost_native"] != ""]
    if native:
        ev.append(f"cost_native = {sum(float(r['cost_native']) for r in native):g} on {len(native)} OpenRouter calls")
    if refused:
        codes = sorted({r["http_status"] for r in refused})
        ev.append(f"{len(refused)} refused calls (HTTP {', '.join(codes)}) cost 0")
    no_proof = [r for r in called if actual_spend(r) is None]
    if no_proof:
        ev.append(f"{len(no_proof)} Groq calls: cost_native empty and no proof of the free plan stored, so N/A")
    if any(r["nature"] == "replay" for r in called):
        ev.append("day-model lines are a replay of 2026-09-25, not a consumption of the day")

    latencies = [float(r["latency_ms"]) for r in called if r["latency_ms"] not in ("", None)]
    files = sorted({r["_file"] for r in called})
    row = {
        "configuration": name,
        "panel": " + ".join(f"{m[0]}:{m[1]}" for m in models),
        "threshold": threshold,
        "case_ids": "C01-C20",
        "nature": nature,
        "questions_submitted": N_QUESTIONS,
        "correct": correct, "incorrect": incorrect, "abstentions": abstentions,
        "access_failures": len(refused),
        "attempts": len(called),
        "known_usage_attempts": len(answers),
        "costed_attempts": len(costed),
        "input_tokens": sum(int(r["tokens_prompt"]) for r in answers),
        "output_tokens": sum(int(r["tokens_completion"]) for r in answers),
        "elapsed_seconds": f"{sum(latencies) / 1000:.1f}",
        "actual_spend_usd_ex_tax": usd(spend),
        "actual_spend_evidence": "; ".join(ev),
        "api_equivalent_usd_ex_tax": usd(total),
        "known_subtotal_usd_ex_tax": usd(subtotal) if costed else "N/A",
        "api_equivalent_per_question_usd_ex_tax": usd(None if total is None else total / N_QUESTIONS),
        "price_date": price_date,
        "price_source": price_source,
        "trace_file": "; ".join(files),
        "limitations": limitations,
        "coverage": f"{len(costed)}/{len(answers)}",
    }
    return row, per_case


def build():
    prices, rows, ref, vote = load_prices(), load_traces(), load_reference(), load_vote()

    def alone(m):
        return {c: ([m], None) for c in QUESTIONS}

    def quorum(panel, k):
        return {c: (panel, k) for c in QUESTIONS}

    def routing(use):
        plans = {}
        for c in QUESTIONS:
            f = FAMILY[c]
            if use == "dashboard":
                if f in ("F1", "F3"):
                    plans[c] = ([G20], None)       # first model gpt-oss-20b, check none
                elif f == "F2":
                    plans[c] = ([G120], None)      # gpt-oss-120b + read-only execution + zero check (no model call)
                else:                              # F2b, F4: 2-of-3 on P
                    plans[c] = (P, 2)
            else:                                  # customer-facing figure: 2-of-3 on P for every family
                plans[c] = (P, 2)
        return plans

    groq_only = "Groq real spend N/A without a dated proof of the free plan."
    configs = [
        ("1 gpt-oss-20b alone", "1 of 1", alone(G20), "real",
         "One run per question (temperature 0 does not guarantee the same answer). " + groq_only),
        ("2 gpt-oss-120b alone", "1 of 1", alone(G120), "real",
         "One run per question; prices of 2026-12-02 applied to tokens of 2026-10-21. " + groq_only),
        ("3 day model alone (ling-3.0-flash-sante:free)", "1 of 1", alone(DAY), "replay",
         "Replay of 2026-09-25, not a consumption of the day. No endpoint serves this model today and no paid route "
         "of the same model has a price: API-equivalent cost N/A, coverage 0."),
        ("4 TD 2 quorum 2-of-3", "2 of 3", quorum([G120, NORTH, QWEN], 2), "real",
         "north-mini-code has no paid route of the same model: total N/A, known subtotal covers gpt-oss-120b and "
         "qwen3.8-27b only (not projected). Includes the 5 qwen HTTP 429 retries. " + groq_only),
        ("5 quorum 2-of-3 of the day", "2 of 3", quorum([G120, G20, DAY], 2), "real + replay",
         "Mixes real calls (2026-10-21) and the day-model replay (2026-09-25). Day model not costable: total N/A. "
         + groq_only),
        ("6a TD 2 routing rule, internal dashboard", "per family: 1 of 1 (F1, F3: 20b; F2: 120b) or 2 of 3 on P (F2b, F4)",
         routing("dashboard"), "real",
         "Rule applied to TD 1 traces; read-only execution and zero check add no model call and change no outcome here. "
         "Fallbacks never triggered (no model unavailable). Panel P chosen on these same 20 questions (in-sample). "
         + groq_only),
        ("6b TD 2 routing rule, customer-facing figure", "2 of 3 on P for every family (+ zero check on F2, F2b)",
         routing("customer"), "real",
         "Same calls as a 2-of-3 quorum on P (gpt-oss-120b, gpt-oss-20b, qwen3.8-27b); P chosen in-sample; "
         "two gpt-oss members of one family may be wrong together. " + groq_only),
        ("7 TD 2 quorum 3-of-5 (optional; model part of the payout branch)", "3 of 5",
         quorum([G120, NORTH, QWEN, G20, DOTS], 3), "real",
         "north-mini-code and dots-3-note have no paid route: total N/A. Includes the 8 dots HTTP 401 of the first run "
         "(state-E) and the 6 Groq HTTP 429. Its known subtotal equals line 6b's: the costable calls are the same "
         "Groq calls (gpt-oss-120b, gpt-oss-20b, qwen3.8-27b); this is not a copy error. "
         "Payout branch also needs recomputation and human review, not costed here. "
         + groq_only),
    ]
    table, details = [], {}
    for name, threshold, plans, nature, lim in configs:
        row, per_case = configuration(name, threshold, plans, rows, prices, ref, vote, nature, lim)
        table.append(row)
        details[name] = per_case
    return table, details


def write(table, details):
    with (TD3 / "configuration-table.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(table)

    md = ["# Configuration table, data of the day (11/12/2026)", "",
          "Generated by `python3 td3/configuration-calc.py` from the repository root. Full columns: "
          "[configuration-table.csv](configuration-table.csv). Costs in USD excluding tax, prices of "
          "[day-prices.csv](day-prices.csv) (2026-12-02). The API-equivalent cost and the real spend are never added.", "",
          "| Configuration | Nature | Attempts | Access failures | Known usage | Costed | Coverage | Input tokens | "
          "Output tokens | API-equivalent (USD) | Known subtotal (USD) | Per question (USD) | Real spend (USD) | "
          "Correct | Wrong | No answer |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in table:
        md.append("| " + " | ".join(str(r[c]) for c in [
            "configuration", "nature", "attempts", "access_failures", "known_usage_attempts", "costed_attempts",
            "coverage", "input_tokens", "output_tokens", "api_equivalent_usd_ex_tax", "known_subtotal_usd_ex_tax",
            "api_equivalent_per_question_usd_ex_tax", "actual_spend_usd_ex_tax", "correct", "incorrect",
            "abstentions"]) + " |")
    md += ["", "## Outcome per question", "",
           "| Question | " + " | ".join(r["configuration"].split(" ")[0] for r in table) + " |",
           "|---|" + "---|" * len(table)]
    for case in QUESTIONS:
        md.append(f"| {case} | " + " | ".join(details[r['configuration']][case] for r in table) + " |")
    md += ["", "## Limitations per line", ""]
    md += [f"- **{r['configuration']}**: {r['limitations']}" for r in table]
    (TD3 / "configuration-table.md").write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    t, d = build()
    write(t, d)
    for r in t:
        print(f"{r['configuration'][:48]:48} att={r['attempts']:>3} fail={r['access_failures']:>2} "
              f"known={r['known_usage_attempts']:>3} cov={r['coverage']:>6} api={r['api_equivalent_usd_ex_tax']:>10} "
              f"sub={r['known_subtotal_usd_ex_tax']:>10} perQ={r['api_equivalent_per_question_usd_ex_tax']:>10} "
              f"spend={r['actual_spend_usd_ex_tax']:>10} {r['correct']}/{r['incorrect']}/{r['abstentions']}")
