from pathlib import Path

LINE = "It's 5 a.m. Your bed just texted me too, and honestly, it makes a very convincing case for staying."


def main():
    assert len(LINE) <= 140 and LINE.endswith(".")
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
