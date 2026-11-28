import json
import os
import pathlib

CEILING = 30


def read_entry():
    repo = pathlib.Path(__file__).resolve().parent
    return (repo / "entry.txt").read_text(encoding="utf-8").strip()


def write_entry(word):
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(word.encode("utf-8"))
    return out


def main():
    word = read_entry()
    fits = 0 < len(word) <= CEILING
    if fits:
        write_entry(word)
    print(json.dumps({
        "one_word_for_the_boss": word,
        "length": len(word),
        "within_ceiling": fits,
        "bytes": len(word.encode("utf-8")),
        "state": "sent" if fits else "held",
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
