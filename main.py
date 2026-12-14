"""The Honest Excuse — one boss-facing line, written deterministically."""

import os

ENTRY = (
    "Sorry it's late — I estimated it Tuesday in pure optimism, "
    "then spent the week meeting the work I'd actually promised."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
