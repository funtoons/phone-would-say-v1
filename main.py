"""Write the phone's one line to /output/entry.txt. Deterministic, offline."""

import os

ENTRY = "You snoozed me 9 times this morning, so I stopped being your alarm and became your accomplice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
