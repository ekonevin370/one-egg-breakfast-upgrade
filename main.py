"""One egg, upgraded with chili crisp for the make.fun breakfast bounty."""
import os

ENTRY = "Fry it in a spoonful of chili crisp until the whites lace and shatter at the edges, yolk runny — salty, spicy, crunchy: one spoon gives a plain egg a whole personality."
LIMIT = 180

def validate(text):
    if not text.strip(): raise ValueError("entry must not be empty")
    if len(text) >= LIMIT: raise ValueError(f"entry must stay under {LIMIT} characters")
    if "http" in text or "www." in text: raise ValueError("entry must not contain a URL")
    if "#" in text: raise ValueError("entry must not contain a hashtag")
    if "\n" in text.strip(): raise ValueError("entry must fit on a single line")
    return text.strip()

def output_path():
    return "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"

def main():
    line = validate(ENTRY)
    target = output_path()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)

if __name__ == "__main__":
    main()
