#!/usr/bin/env python3
"""Check the data files for missing fields, unknown tags, and duplicate links.

Run from the repository root:  python3 scripts/validate.py
Exits with an error code if something is wrong, so GitHub can block a broken change.
"""
import datetime
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data"
REQUIRED = ["title", "url", "description", "level", "tags", "added"]
LEVELS = {"intro", "intermediate", "advanced"}
MAX_DESCRIPTION_WORDS = 80

tags = set(yaml.safe_load((DATA / "tags.yml").read_text()) or {})
categories = yaml.safe_load((DATA / "categories.yml").read_text())
errors, warnings, seen_urls = [], [], {}
today = datetime.date.today()

for cat in categories:
    path = DATA / f"{cat['data']}.yml"
    items = yaml.safe_load(path.read_text()) or []
    for i, item in enumerate(items, 1):
        where = f"{path.name} #{i} ({item.get('title', 'no title')})"
        for field in REQUIRED:
            if not item.get(field):
                errors.append(f"{where}: missing '{field}'")
        if item.get("level") and item["level"] not in LEVELS:
            errors.append(f"{where}: level must be one of {sorted(LEVELS)}")
        for t in item.get("tags") or []:
            if t not in tags:
                errors.append(f"{where}: unknown tag '{t}' (add it to _data/tags.yml first)")
        url = str(item.get("url", "")).rstrip("/")
        if url and not url.startswith("https://"):
            warnings.append(f"{where}: link does not start with https://")
        if url in seen_urls:
            errors.append(f"{where}: same link as {seen_urls[url]}")
        seen_urls[url] = where
        words = len(str(item.get("description", "")).split())
        if words > MAX_DESCRIPTION_WORDS:
            warnings.append(f"{where}: description has {words} words (aim for under {MAX_DESCRIPTION_WORDS})")
        checked = item.get("checked")
        if isinstance(checked, datetime.date) and (today - checked).days > 365:
            warnings.append(f"{where}: last checked {checked}, over a year ago")

for w in warnings:
    print("WARNING:", w)
for e in errors:
    print("ERROR:", e)
print(f"Checked {len(seen_urls)} entries: {len(errors)} errors, {len(warnings)} warnings.")
sys.exit(1 if errors else 0)
