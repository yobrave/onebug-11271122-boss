import json, os, pathlib

BOSS_MAX = 30
root = pathlib.Path(__file__).resolve().parent
word = (root / "entry.txt").read_text(encoding="utf-8").strip()
report = {"one_word": word, "reviewed": len(word) <= BOSS_MAX and bool(word)}
dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
dest.mkdir(parents=True, exist_ok=True)
if report["reviewed"]:
    (dest / "entry.txt").write_bytes(word.encode("utf-8"))
report["verdict"] = "filed" if report["reviewed"] else "rejected"
report["bytes"] = len(word.encode("utf-8"))
print(json.dumps(report))
