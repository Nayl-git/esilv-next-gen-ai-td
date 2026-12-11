#!/usr/bin/env python3
"""TD 3, Step 2 (Pair B): right / wrong / no answer of each configuration, and the
total cost per question for the named use case. Offline, standard library only.

    python td3/outcomes.py                      # from the root of the repository
    python td3/outcomes.py --modified           # modified case of the day: gpt-oss-120b withdrawn

The vote is the group's Orchestrateur.vote_k_sur_n (skeleton-multi-llm-en.py).
The reference is compared only AFTER each decision.
"""
import argparse, csv, importlib.util, sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
G120, G20, QWEN = ("groq", "openai/gpt-oss-120b"), ("groq", "openai/gpt-oss-20b"), ("groq", "qwen/qwen3.8-27b")
NORTH = ("openrouter", "cohere/north-mini-code:free")
DAY = ("openrouter", "inclusionai/ling-3.0-flash-sante:free")
# Routing rule of TD 2 (reports/td2.md, Step 3, "The rule"): for a customer-facing figure, every
# family goes to the 2-of-3 quorum on the declared panel P (+ zero check on F2, F2b, no model call).
P = [G120, G20, QWEN]
CASES = [f"C{i:02d}" for i in range(1, 21)]

# Named use case (see td3/decision.md): a figure shown to the customer.
ERROR_COST = 200.0       # USD per wrong figure shown to a customer
ABSTENTION_COST = 2.0    # USD: a person answers the question by hand


def load_vote():
    spec = importlib.util.spec_from_file_location("skel", ROOT / "skeleton-multi-llm-en.py")
    mod = importlib.util.module_from_spec(spec); sys.modules[spec.name] = mod; spec.loader.exec_module(mod)
    return lambda props, k: mod.Orchestrateur.vote_k_sur_n(None, props, k)


def load_rows():
    rows = []
    for path in (ROOT / "traces-td1.csv", ROOT / "td3" / "traces-day-model.csv"):
        with path.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                r["_file"] = str(path.relative_to(ROOT)); rows.append(r)
    return rows


def load_prices():
    prices = {}
    with (ROOT / "td3" / "day-prices.csv").open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            try:
                prices[(r["provider"], r["model_id"])] = (float(r["input_usd_per_million"]), float(r["output_usd_per_million"]), r["price_date"])
            except ValueError:
                prices[(r["provider"], r["model_id"])] = None
    return prices


def last_row(rows, model, case, withdrawn):
    if model == withdrawn:
        return None  # HTTP 404, no value, no token
    cand = [r for r in rows if (r["provider"], r["model_requested"]) == model and r["case_id"] == case]
    return max(cand, key=lambda r: (int(r["attempts"] or 0), r["date_utc"])) if cand else None


def value_of(row):
    if row and row["verdict"] in ("correct", "incorrect") and row["value"] not in ("", None):
        return int(row["value"])
    return None


def calls(rows, model, case, withdrawn):
    """All the calls to `model` on `case` (retries included)."""
    if model == withdrawn:
        return [{"http_status": "404", "tokens_prompt": "", "tokens_completion": ""}]
    return [r for r in rows if (r["provider"], r["model_requested"]) == model and r["case_id"] == case]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--modified", action="store_true"); a = ap.parse_args()
    withdrawn = G120 if a.modified else None
    rows, prices, vote = load_rows(), load_prices(), load_vote()
    ref = {}
    with (ROOT / "reference-td1.csv").open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            ref[r["case_id"]] = int(r["revenue_cents"])

    def single(model):
        out, used = [], []
        for c in CASES:
            out.append((c, value_of(last_row(rows, model, c, withdrawn)))); used.append((model, c))
        return out, used

    def quorum(panel, k=2):
        out, used = [], []
        for c in CASES:
            props = [SimpleNamespace(provider=p, model_requested=m, value=v, verdict="executed" if v is not None else "error")
                     for (p, m) in panel for v in [value_of(last_row(rows, (p, m), c, withdrawn))]]
            d = vote(props, k)
            out.append((c, d["value"] if d["consensus"] else None)); used += [(m, c) for m in panel]
        return out, used

    configs = [
        ("1 gpt-oss-20b alone", *single(G20)),
        ("2 gpt-oss-120b alone", *single(G120)),
        ("3 day model alone (ling-3.0-flash-sante:free)", *single(DAY)),
        ("4 2-of-3 TD 2 {120b, north-mini, qwen}", *quorum([G120, NORTH, QWEN])),
        ("5 2-of-3 of the day {120b, 20b, ling}", *quorum([G120, G20, DAY])),
        ("6b routing rule of TD 2, customer-facing figure (2-of-3 on P, every family)", *quorum(P)),
    ]

    print(f"Use case: figure shown to the customer; error {ERROR_COST} USD, abstention {ABSTENTION_COST} USD"
          + ("; MODIFIED CASE: gpt-oss-120b withdrawn (HTTP 404)" if a.modified else ""))
    print("| Configuration | Right | Wrong | No answer | Wrong / no-answer questions | Calls cost / question (USD) | Errors part | Abstentions part | Total / question (USD) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for name, out, used in configs:
        right = sum(1 for c, v in out if v is not None and v == ref[c])
        wrong = [c for c, v in out if v is not None and v != ref[c]]
        none = [c for c, v in out if v is None]
        assert right + len(wrong) + len(none) == 20
        cost, na = 0.0, False
        for model, c in used:
            for call in calls(rows, model, c, withdrawn):
                if not call["tokens_prompt"]:
                    continue  # refused before any answer: costs 0
                p = prices.get(model)
                if p is None:
                    na = True; continue
                cost += (int(call["tokens_prompt"]) * p[0] + int(call["tokens_completion"]) * p[1]) / 1e6
        per_q = None if na else cost / 20
        err = len(wrong) / 20 * ERROR_COST; abst = len(none) / 20 * ABSTENTION_COST
        total = "N/A" if per_q is None else f"{per_q + err + abst:.6f}"
        print(f"| {name} | {right} of 20 | {len(wrong)} of 20 | {len(none)} of 20 | wrong: {','.join(wrong) or '-'}; none: {','.join(none) or '-'} | "
              f"{'N/A' if per_q is None else f'{per_q:.6f}'} | {err:.2f} | {abst:.2f} | {total} |")


if __name__ == "__main__":
    main()
