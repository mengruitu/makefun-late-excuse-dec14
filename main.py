import os
from pathlib import Path


ENTRY = (
    "I'm late because I honked at a goose, it honked back, "
    "and three green lights later I still didn't know how to end the date."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
