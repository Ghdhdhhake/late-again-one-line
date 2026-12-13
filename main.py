"""One line: the funniest excuse for being late.

Writes the excuse to /output/entry.txt for the make.fun judge
and echoes it to stdout so a local run shows exactly what
will be judged.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late, I followed a duck for six blocks because "
    "it walked like it knew a shortcut; it did not."
)


def check(line: str) -> str:
    """Hold the line to the gate: one line, 1 to 200 characters."""
    if "\n" in line or not 1 <= len(line) <= 200:
        raise ValueError(f"excuse breaks the gate: {len(line)} characters")
    return line


def main() -> None:
    excuse = check(EXCUSE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
