"""Write the one-line entry for the boss contest to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Congrats on discovering my idea live in the all-hands; next time "
    "I'll CC you on my own thoughts so the credit transfer is less "
    "awkward for everyone."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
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
