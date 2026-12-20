"""Write the entry's bug-report subject line."""

import os
from pathlib import Path


LINE = 'Laptop keeps restarting during my presentation; I clicked "Update now" at the podium.'


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
