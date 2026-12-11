"""Write the entry: one brutally honest 'Restart Required' popup line."""

import os

LINE = "Restart required. Those 40 unsaved tabs? Gone. That document you haven't saved since lunch? Also gone. Restarting anyway."

OUTPUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
