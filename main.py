from pathlib import Path
import os

joke = "Turn left into the lake; it's the only route where we can both stop pretending we know where we are."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(joke + "\n", encoding="ascii")
