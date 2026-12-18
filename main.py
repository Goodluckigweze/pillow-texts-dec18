"""Flip Me Back: a pillow texts at midnight."""
import os

ENTRY = "Flip me back. The cold side heard everything about Daniel."
CAP = 140


def main():
    assert ENTRY.isascii(), "entry must be ASCII"
    assert 1 <= len(ENTRY) <= CAP, f"text is {len(ENTRY)} chars, cap is {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as handle:
        handle.write(ENTRY)
    print(len(ENTRY.encode("ascii")))


if __name__ == "__main__":
    main()
