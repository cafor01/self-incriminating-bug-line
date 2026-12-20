"""Write the entry's bug-report subject line."""

import os
from pathlib import Path


LINE = 'App keeps deleting my draft; I keep clicking "Discard" to save it.'


def resolve_output_dir() -> Path:
    return Path(os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
