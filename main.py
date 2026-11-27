# boss r2 — one-word gate, lookup + exceptions style
import json
import os

CEILING = 30


class Gatekeeper:
    def __init__(self, cap):
        self.cap = cap
        self.word = None

    def swallow(self, text):
        self.word = text.strip()

    def ruling(self):
        single = (self.word or "").split(" ")
        clean = len(self.word) <= self.cap and len(single) == 1 and bool(self.word)
        return {"word": self.word, "cap": self.cap, "single_token": len(single), "passes": clean}


def load(here):
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    g = Gatekeeper(CEILING)
    g.swallow(load(here))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(g.word)
    print(json.dumps(g.ruling()))


if __name__ == "__main__":
    main()
