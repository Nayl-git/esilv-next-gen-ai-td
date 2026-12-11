"""Check that every trace line was produced by the prompt of prompts-en.md.

Run from the repository root, standard library only, no network:

    python td1/check_prompts.py

It rebuilds the prompt of each question with build_prompt() of skeleton-multi-llm-en.py
(SYSTEM_PROMPT + "\n" + USER_PROMPT_TEMPLATE filled with schema.sql and the question of
questions-td1.json), hashes it with SHA-256, and compares the hash with the prompt_sha256 column
of traces-td1.csv and td3/traces-day-model.csv. Expected: every line matches, one hash per question.
"""
import csv
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location("skeleton", ROOT / "skeleton-multi-llm-en.py")
skeleton = importlib.util.module_from_spec(spec)
sys.modules["skeleton"] = skeleton
spec.loader.exec_module(skeleton)

schema = (ROOT / "schema.sql").read_text(encoding="utf-8")
questions = json.loads((ROOT / "questions-td1.json").read_text(encoding="utf-8"))
if isinstance(questions, dict):
    questions = questions.get("questions", questions.get("cases"))
expected = {q.get("case_id", q.get("id")): skeleton.build_prompt(schema, q["question"])[2] for q in questions}

ok_all = True
for name in ("traces-td1.csv", "td3/traces-day-model.csv"):
    with (ROOT / name).open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    match = sum(1 for r in rows if r["prompt_sha256"] == expected.get(r["case_id"]))
    per_case = max(len({r["prompt_sha256"] for r in rows if r["case_id"] == c}) for c in expected)
    ok = match == len(rows) and per_case == 1
    ok_all &= ok
    print(json.dumps({"file": name, "lines": len(rows), "prompt_sha256_match": match,
                      "max_distinct_hashes_per_question": per_case, "ok": ok}))
print(json.dumps({"ok": ok_all}))
sys.exit(0 if ok_all else 1)
