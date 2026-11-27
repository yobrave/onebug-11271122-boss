# boss word pipeline r45 — namedtuple style
import collections
import hashlib
import json
import os
from pathlib import Path

Receipt = collections.namedtuple("Receipt", "stamp chars dest")
_src = Path(__file__).resolve().parent / "entry.txt"
_word = _src.read_text(encoding="utf-8")
_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
_dir.mkdir(parents=True, exist_ok=True)
(_dir / "entry.txt").write_text(_word, encoding="utf-8")
print(json.dumps(Receipt(hashlib.sha256(_word.encode()).hexdigest()[:10], len(_word), str(_dir))._asdict()))
