import os
from pathlib import Path

ENTRY = "I agreed to hold a stranger's place in line at 9:58; by 10:40 I was 3rd, 11th, and 27th."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
