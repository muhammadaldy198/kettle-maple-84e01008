import os
from pathlib import Path

ENTRY = (
    "I argued with my GPS for ten minutes, took a wrong turn just "
    "to spite it, and arrived late, perfectly vindicated."
)


def main() -> None:
    path = Path(os.environ.get("ENTRY_PATH", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
