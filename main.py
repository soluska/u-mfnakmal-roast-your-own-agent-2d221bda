import os
from pathlib import Path

line = "My agent treats every typo like a side quest, then returns with a map, three warnings, and no actual answer."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
