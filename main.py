"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I counted them. There were nine. Now there is one and a crumb I am calling evidence. Enjoy your cookie, detective."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
