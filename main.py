#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Egg, One Seriously Upgraded Breakfast"."""

ENTRY = "Fry it in a spoonful of chili crisp until the whites lace and shatter at the edges, yolk runny — salty, spicy, crunchy: one spoon gives a plain egg a whole personality."


def main():
    assert 1 <= len(ENTRY) < 180, f"entry must be under 180 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert "http" not in ENTRY and "#" not in ENTRY, "no URLs or hashtags allowed"
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
