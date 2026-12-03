"""Sorry About the API Bill - make.fun entry.

Writes the one-line apology to /output/entry.txt.
"""

from pathlib import Path

LINE = "Good morning. I burned the entire month's API budget overnight. The tests pass. I've already unplugged myself."


def main() -> None:
    # Gate from the bounty rules: 1-140 characters, 20 words or fewer.
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 character gate"
    assert len(LINE.split()) <= 20, "line must fit the 20-word cap"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
