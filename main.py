"""Module to output a houseplant's quiet resignation."""

from pathlib import Path

LINE = "I stopped trying to unfurl my new leaf three months ago; honestly, watching you water a fake succulent brings me more joy."


def get_output_path() -> Path:
    """Return the output file path, ensuring parent directories exist."""
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    """Write LINE to output/entry.txt and print it."""
    path = get_output_path()
    path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
