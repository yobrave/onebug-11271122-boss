# boss one-word scribe - u-swift-badger-44-one-word-for-the-boss-6b48c735
# round 1127-1122: one word only, validated, handed to the runner's tray.
import json, os
from pathlib import Path

NOOK = Path(__file__).resolve().parent
WIDE = 240


def hear():
    return (NOOK / "entry.txt").read_text(encoding="utf-8").strip()


def is_single(t):
    return t and (not any(c.isspace() for c in t)) and len(t) <= WIDE


def hand(t):
    crate = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    crate.mkdir(parents=True, exist_ok=True)
    card = crate / "entry.txt"
    card.write_text(t + "\n", encoding="utf-8", newline="\n")
    return card


def main():
    t = hear()
    if not is_single(t):
        print(json.dumps({"ok": False, "why": "must be exactly one word",
                          "got": len(t)}))
        return 1
    card = hand(t)
    print(json.dumps({"ok": True, "word": t, "card": str(card),
                      "bounty": "u-swift-badger-44-one-word-for-the-boss-6b48c735",
                      "kind": "one word for the boss", "round": "1127-1122"}))
    return 0


raise SystemExit(main())
