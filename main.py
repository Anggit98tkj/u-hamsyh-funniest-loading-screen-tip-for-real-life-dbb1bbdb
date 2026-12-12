import os
from pathlib import Path


ENTRY = (
    "Tip: Carry all grocery bags in one trip to unlock Numb Purple "
    "Fingers, then spend your saved eleven seconds shaking your hands awake."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
