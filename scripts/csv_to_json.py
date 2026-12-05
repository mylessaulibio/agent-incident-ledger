#!/usr/bin/env python3
"""Rebuild incidents.json from data/incidents.csv. Run from the repo root."""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
with open(ROOT / "data" / "incidents.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["sources"] = [u.strip() for u in r["sources"].split(";") if u.strip()]
(ROOT / "incidents.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote incidents.json with {len(rows)} incidents.")
