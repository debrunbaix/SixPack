from enum import Enum, auto


_LOWER = set("abcdefghijklmnopqrstuvwxyz")
_UPPER = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
_DIGIT = set("0123456789")


class CharType(Enum):
    LOWER   = auto()
    UPPER   = auto()
    DIGIT   = auto()
    SPECIAL = auto()


def classify(char: str) -> CharType:
    if len(char) != 1: raise ValueError(f"classify expects a single character, got {char!r} (length {len(char)})")
    if char in _LOWER: return CharType.LOWER
    if char in _UPPER: return CharType.UPPER
    if char in _DIGIT: return CharType.DIGIT
    return CharType.SPECIAL
