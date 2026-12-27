from pathlib import Path

ENTRY = "I covered a hundred polite drizzles without complaint, so folding backward over a crosswalk puddle before your 9 a.m. pitch was me setting a healthy boundary."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)


if __name__ == "__main__":
    main()
