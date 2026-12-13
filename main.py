"""Boss line entry: the unsendable one-liner, to /output/entry.txt."""
from pathlib import Path

# 138 chars; the bounty caps entries at 200 characters.
MAX_CHARS = 200
MAX_WORDS = 40
ENTRY = "You renamed deck_FINAL2 to deck_FINAL3 at 11:48pm, presented my chart as yours at 9, and still called me 'not a team player' for noticing."

def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("entry must stay a single punchy line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line:
        raise RuntimeError("entry.txt does not match the entry line")
    print(f"wrote {len(written)} chars to {target}")


if __name__ == "__main__":
    main()
