"""Write the entry's bug-report subject line."""

import os
from pathlib import Path


LINE = 'Laptop restarts every time I click "Update now"; I keep clicking because it says now.'


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
