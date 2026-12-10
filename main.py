from pathlib import Path
ENTRY = 'Day 23 without water: I have dropped one leaf on your keyboard as a calendar reminder; the next one goes in your coffee.'
LIMIT = 220
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
if __name__ == "__main__":
    main()
