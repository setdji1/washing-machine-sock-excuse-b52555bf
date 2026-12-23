"""Write the washing machine's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I kept your left grey sock because your jeans pockets keep feeding "
    "me coins at 1,200 rpm, and even I need a hostage for negotiations."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
