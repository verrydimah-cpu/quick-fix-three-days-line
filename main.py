"""Quick Fix, Three Days Later — one status line for make.fun."""

LINE = (
    "Day 3 status: ✅ Quick fix shipped! The one-line fix is live — "
    "the other 12,847 lines I rewrote, plus the new database, were just "
    "supporting cast. No further questions at this time. 🎉"
)

assert 1 <= len(LINE) <= 280, f"LINE must be 1-280 chars, got {len(LINE)}"


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
