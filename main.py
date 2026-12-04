"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes the single-line changelog entry to /output/entry.txt.
Pure Python stdlib, deterministic, no network.
"""

from pathlib import Path

ENTRY = "v2.0: Fixed \u2014 rain now falls on crops, not weddings. Regression \u2014 Mondays still ship weekly. Known issue \u2014 Wi-Fi remains unavailable in the ocean."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate check: 1-180 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 180) or not ENTRY.strip():
        raise ValueError("entry must be 1-180 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
