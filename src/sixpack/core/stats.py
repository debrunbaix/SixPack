from sixpack.core.charset import CharType, classify
from sixpack.core.mask import mask
from collections import Counter
from dataclasses import dataclass, field


_CHARSET_NAMES: dict[frozenset[CharType], str] = {
    frozenset({CharType.LOWER}): "loweralpha",
    frozenset({CharType.UPPER}): "upperalpha",
    frozenset({CharType.DIGIT}): "numeric",
    frozenset({CharType.SPECIAL}): "special",
    frozenset({CharType.LOWER, CharType.UPPER}): "mixedalpha",
    frozenset({CharType.LOWER, CharType.DIGIT}): "loweralphanum",
    frozenset({CharType.UPPER, CharType.DIGIT}): "upperalphanum",
    frozenset({CharType.LOWER, CharType.SPECIAL}): "loweralphaspecial",
    frozenset({CharType.UPPER, CharType.SPECIAL}): "upperalphaspecial",
    frozenset({CharType.SPECIAL, CharType.DIGIT}): "specialnum",
    frozenset({CharType.LOWER, CharType.UPPER, CharType.DIGIT}): "mixedalphanum",
    frozenset({CharType.LOWER, CharType.UPPER, CharType.SPECIAL}): "mixedalphaspecial",
    frozenset({CharType.LOWER, CharType.SPECIAL, CharType.DIGIT}): "loweralphaspecialnum",
    frozenset({CharType.UPPER, CharType.SPECIAL, CharType.DIGIT}): "upperalphaspecialnum",
    frozenset({CharType.LOWER, CharType.UPPER, CharType.SPECIAL, CharType.DIGIT}): "mixedalphaspecialnum",
}


@dataclass(frozen=True)
class StatSummary:
    total: int
    lengths: Counter[int]
    charsets: Counter[str]
    masks: Counter[str]
    min_counts: dict[CharType, int]
    max_counts: dict[CharType, int]


@dataclass
class StatsAggregator:
    total: int = 0
    lengths: Counter[int] = field(default_factory=Counter)
    charsets: Counter[str] = field(default_factory=Counter)
    min_counts: dict[CharType, int] = field(default_factory=dict)
    max_counts: dict[CharType, int] = field(default_factory=dict)
    masks: Counter[str] = field(default_factory=Counter)

    def record(self, password: str) -> None:
        self.total += 1
        self.lengths[len(password)] += 1
        self.charsets[charset(password)] += 1
        self.masks[mask(password)] += 1

        counts = count_classes(password)
        for ct, n in counts.items():
            if ct not in self.min_counts or n < self.min_counts[ct]:
                self.min_counts[ct] = n
            if ct not in self.max_counts or n > self.max_counts[ct]:
                self.max_counts[ct] = n

    def summary(self) -> StatSummary:
        return StatSummary(
            total = self.total,
            lengths = Counter(self.lengths),
            charsets = Counter(self.charsets),
            masks = Counter(self.masks),
            min_counts = Counter(self.min_counts),
            max_counts = Counter(self.max_counts),
        )


def charset(password: str) -> str:
    if not password: raise ValueError("charset() requires a non-empty password")
    classes = frozenset(classify(c) for c in password)
    return _CHARSET_NAMES[classes]


def count_classes(password: str) -> dict[CharType, int]:
    counts = {
        CharType.LOWER: 0,
        CharType.UPPER: 0,
        CharType.DIGIT: 0,
        CharType.SPECIAL: 0,
    }
    for c in password:
        counts[classify(c)] += 1
    return counts
