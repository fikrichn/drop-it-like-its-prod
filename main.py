"""Drop It Like It's Prod entry.

Writes the one-line excuse to /output/entry.txt.
"""
import os
from pathlib import Path

ENTRY = "I did NOT drop prod. The database simply left. On its own. While I was watching. Fine — it was me, but it looked at me funny first."

out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
