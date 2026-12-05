#!/usr/bin/env python3
"""Validate data/incidents.csv and incidents.json.

Run from the repo root:  python3 scripts/validate.py
Exit code 0 means every check passed. Exit code 1 means at least one failed.
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "incidents.csv"
JSON_PATH = ROOT / "incidents.json"

COLUMNS = ["id", "date", "org", "system", "kind", "what_happened", "stop_or_alarm_time",
           "halt_time", "time_to_halt", "last_action_time", "time_to_last_action",
           "actions_after_stop", "irreversible_actions", "informed_assumption",
           "assumption_notes", "last_checked", "sources"]
REQUIRED = [c for c in COLUMNS if c not in ("informed_assumption",)]
# The three stop numbers must never be blank. Write a value or start with "not reported".
THREE = ["time_to_last_action", "actions_after_stop", "irreversible_actions"]
URL = re.compile(r"^https?://[^\s;]+$")
BANNED = [r"\bland(ed|s|ing)?\b", r"probabilit", r"curious", r"24/7", r"vuja de", "\u2014"]
TEXT_FILES = [CSV_PATH, JSON_PATH, ROOT / "README.md", ROOT / "CONTRIBUTING.md"]


def main():
    errors = []
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            errors.append(f"header mismatch. Expected: {COLUMNS}. Got: {reader.fieldnames}")
        rows = list(reader)
    if not rows:
        errors.append("no rows found")

    ids = set()
    for n, row in enumerate(rows, start=2):  # line 1 is the header
        rid = row.get("id", "").strip() or f"line {n}"
        if rid in ids:
            errors.append(f"{rid}: duplicate id")
        ids.add(rid)
        for col in REQUIRED:
            if not (row.get(col) or "").strip():
                errors.append(f"{rid}: '{col}' is empty (write 'not reported' if the sources do not say)")
        urls = [u.strip() for u in (row.get("sources") or "").split(";") if u.strip()]
        if not urls:
            errors.append(f"{rid}: no source URL")
        for u in urls:
            if not URL.match(u):
                errors.append(f"{rid}: bad source URL '{u}'")
        ia = (row.get("informed_assumption") or "").strip()
        if ia and not ia.startswith("Informed assumption:"):
            errors.append(f"{rid}: informed_assumption must start with 'Informed assumption:'")
        if ia and not (row.get("assumption_notes") or "").strip():
            errors.append(f"{rid}: informed_assumption needs assumption_notes with the reasoning")
        for col in THREE:
            v = (row.get(col) or "").strip().lower()
            if v and ("assum" in v or "probably" in v or "guess" in v):
                errors.append(f"{rid}: '{col}' reads like a guess. Move it to informed_assumption")
        if not re.match(r"^\d{4}(-\d{2}(-\d{2})?)?$", (row.get("date") or "").strip()):
            errors.append(f"{rid}: date must be YYYY, YYYY-MM or YYYY-MM-DD")

    # JSON must match CSV
    try:
        data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        if [d["id"] for d in data] != [r["id"] for r in rows]:
            errors.append("incidents.json ids do not match data/incidents.csv")
        for d, r in zip(data, rows):
            if d.get("sources") != [u for u in r["sources"].split(";") if u]:
                errors.append(f"{r['id']}: sources differ between CSV and JSON")
    except Exception as e:  # noqa: BLE001
        errors.append(f"incidents.json could not be read: {e}")

    # Style rules
    for p in TEXT_FILES:
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        for pat in BANNED:
            if re.search(pat, text, flags=re.I):
                errors.append(f"{p.name}: contains a banned word or character ({pat!r})")

    if errors:
        print(f"FAILED: {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK: {len(rows)} incidents, every row has a source URL.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
