from collections.abc import Iterator
from pathlib import Path
import csv


def read_passwords(path: Path) -> Iterator[str]:
    """Yield passwords from a wordlist."""
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            password = line.rstrip("\n")
            if password: yield password


def read_masks(path: Path) -> Iterator[tuple[str, int]]:
    """Yield (mask, occurrence) pairs from a statsgen masks CSV."""
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for row in csv.reader(f):
            if len(row) != 2:
                continue
            mask, occurrence = row
            if mask and occurrence:
                yield mask, int(occurrence)


def read_masklist(path: Path) -> Iterator[str]:
    """Yield masks (one per line) from a Hashcat mask list."""
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            mask = line.strip()
            if mask:
                yield mask
