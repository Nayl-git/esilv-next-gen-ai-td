#!/usr/bin/env python3
"""TD 3, Step 3 (Pair C): the figures of td3/analysis.md, computed from the configuration table.

    python td3/analysis-calc.py        # from the root of the repository, standard library only

Reads td3/configuration-table.csv (column api_equivalent_per_question_usd_ex_tax and the counts
of wrong figures). The cost of an error (200 USD) and of an abstention (2 USD) are the
hypotheses of td3/decision.md.
"""
import csv
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N, Z = 20, 1.96
ERROR_USD = 200.0


def table():
    with (ROOT / "td3" / "configuration-table.csv").open(encoding="utf-8", newline="") as f:
        return {r["configuration"].split()[0]: r for r in csv.DictReader(f)}


def wilson(k, n=N, z=Z):
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, centre - half), min(1.0, centre + half)


def main():
    t = table()
    c6b = float(t["6b"]["api_equivalent_per_question_usd_ex_tax"]); w6b = int(t["6b"]["incorrect"])
    c1 = float(t["1"]["api_equivalent_per_question_usd_ex_tax"]); w1 = int(t["1"]["incorrect"])
    c2 = float(t["2"]["api_equivalent_per_question_usd_ex_tax"]); w2 = int(t["2"]["incorrect"])
    print(f"line 6b: calls {c6b} USD, wrong {w6b} of {N}; line 1: calls {c1} USD, wrong {w1} of {N}; line 2: calls {c2} USD, wrong {w2} of {N}")
    e = (c6b - c1) / (w1 / N - w6b / N)
    print(f"tipping point 6b vs 1: E = ({c6b} - {c1}) / ({w1}/{N} - {w6b}/{N}) = {e:.6f} USD; use case {ERROR_USD:.0f} USD is {ERROR_USD / e:.0f} times higher")
    rate = (c6b - c2) / ERROR_USD
    print(f"break-even 6b vs 2 at E = {ERROR_USD:.0f}: wrong rate of line 2 = ({c6b} - {c2}) / {ERROR_USD:.0f} = {rate:.8f} = {rate * 100:.5f} %")
    print("Wilson 95 %, n = 20:")
    for k in range(4):
        lo, hi = wilson(k)
        print(f"  {k} wrong of {N}: {lo * 100:.1f} % to {hi * 100:.1f} %   (upper bound x {ERROR_USD:.0f} USD = {hi * ERROR_USD:.2f} USD per question)")
    lo, hi = wilson(w6b)
    print(f"line 6b read at the upper bound ({hi * 100:.1f} %): {c6b} + {hi:.4f} x {ERROR_USD:.0f} = {c6b + hi * ERROR_USD:.2f} USD per question")
    lo1, hi1 = wilson(w1)
    print(f"line 1 observed: {c1} + {w1}/{N} x {ERROR_USD:.0f} = {c1 + w1 / N * ERROR_USD:.2f} USD per question; at its upper bound ({hi1 * 100:.1f} %): {c1 + hi1 * ERROR_USD:.2f} USD")


if __name__ == "__main__":
    main()
