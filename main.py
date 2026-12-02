import json
import os
import pathlib
import sys

LIMIT = 180
ROOT = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ROOT / "out")
OUT.mkdir(parents=True, exist_ok=True)

text = (ROOT / "entry.txt").read_text(encoding="utf-8")
line = " ".join(text.split())
valid = bool(line) and len(line) <= LIMIT

(OUT / "entry.txt").write_text(line, encoding="utf-8")

receipt = {
    "gate": "dinner-table-argument-line",
    "chars": len(line),
    "limit": LIMIT,
    "valid": valid,
    "entry": line,
    "output": str(OUT / "entry.txt"),
}
print(json.dumps(receipt, indent=2))
sys.exit(0 if valid else 1)
