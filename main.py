#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text from a desk mug begging for a refill."""
import json
import os
from pathlib import Path

ENTRY = (
    "hey. it's me, your mug. empty since the 10am standup, running on "
    "fumes and spite. refill me before your 3pm slump and i'll keep "
    "every secret till friday."
)
TITLE = "Empty Mug, 3 PM: One Text, 160 Characters"


def output_dirs():
    here = Path(__file__).resolve().parent
    dirs = [here / "output"]
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        base = Path(configured)
        dirs = [base, base / "output", *dirs]
    seen, unique = set(), []
    for d in dirs:
        key = str(d)
        if key not in seen:
            seen.add(key)
            unique.append(d)
    return unique


def main():
    assert len(ENTRY) <= 160, len(ENTRY)
    for folder in output_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
            dossier = {"entry": ENTRY, "title": TITLE, "chars": len(ENTRY)}
            (folder / "dossier.json").write_text(
                json.dumps(dossier, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except OSError:
            continue
    print(ENTRY)


if __name__ == "__main__":
    main()
