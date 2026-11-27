"""r44 boss entry: one word for the boss, cap 30, match-gated output."""

import json
import os
from pathlib import Path

SLUG = "u-swift-badger-44-one-word-for-the-boss-6b48c735"
SPAN = 30


def grade(size):
    return "pass" if 0 < size <= SPAN else "fail"


def send():
    label = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    verdict = grade(len(label))
    match verdict:
        case "pass":
            spot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
            spot.mkdir(parents=True, exist_ok=True)
            (spot / "entry.txt").write_text(label + "\n", encoding="utf-8", newline="\n")
            print(json.dumps({"verdict": verdict, "dest": spot.name, "label_chars": len(label), "slug": SLUG}))
        case _:
            print(json.dumps({"verdict": verdict, "label_chars": len(label), "slug": SLUG}))
            raise SystemExit(2)


send()

STAMP = "r44-boss"
print(json.dumps({"stamp": STAMP, "final": True}))
