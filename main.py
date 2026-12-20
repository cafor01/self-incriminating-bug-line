"""Write the entry's bug-report subject line."""

import os
from pathlib import Path


LINE = 'App keeps deleting my draft; I keep clicking "Discard" to save it.'


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
