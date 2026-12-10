"""One-line excuse for being late.

The joke needs its small story arc: a theft, a one-shoed chase,
a hollow victory, and a goat that somehow wins on presentation.
Kept to a single line inside the 200-character gate.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my neighbour's goat stole my other shoe, "
    "I chased it round the compound in one shoe, caught the goat, "
    "lost the shoe, and somehow the goat still arrived better dressed."
)


def check(line: str) -> str:
    """Guard the gate locally: one line, 1-200 characters, not blank."""
    if "\n" in line or not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError(f"excuse fails the gate: {len(line)} chars")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(EXCUSE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
