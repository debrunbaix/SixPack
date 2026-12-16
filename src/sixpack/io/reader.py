from collections.abc import Iterator
from pathlib import Path


def read_passwords(path: Path) -> Iterator[str]:
    """Yield passwords from a wordlist."""
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            password = line.rstrip("\n")
            if password: yield password
