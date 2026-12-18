from collections.abc import Iterator
from pathlib import Path
import csv


def read_passwords(path: Path) -> Iterator[str]:
    """Yield passwords from a wordlist."""
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            password = line.rstrip("\n")
            if password: yield password


def read_masks(path: Path) -> Iterator[(str, int)]:
    """Yield mask from a statsgen file."""
    with path.open("r", encoding="utf-8", errors="replace") as f:
        reader_obj = csv.reader(f)
        for mask, occurence in reader_obj:
            if mask and occurence: yield (mask,int(occurence))
