"""Write the one-line entry for the boss contest to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Congrats on discovering my idea live in the all-hands; next time "
    "I'll CC you on my own thoughts so the credit transfer is less "
    "awkward for everyone."
)


def validate(line: str) -> str:
    """Gate: one non-blank line of 1..200 characters, exactly as judged."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate is 1..200")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    validate(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
