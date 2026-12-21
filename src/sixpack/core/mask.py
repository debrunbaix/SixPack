from sixpack.core.charset import CharType, classify
from dataclasses import dataclass
from collections import Counter
from collections.abc import Iterable


_TOKEN = {
    CharType.LOWER: "?l",
    CharType.UPPER: "?u",
    CharType.DIGIT: "?d",
    CharType.SPECIAL: "?s",
}


_COMPLEXITY = {
    "l": 26,
    "u": 26,
    "d": 10,
    "s": 33,
    "a": 95,
    "b": 256,
    "h": 16,
    "H": 16,
}


@dataclass(frozen=True)
class Mask:
    mask: str
    length: int
    occurrence: int
    complexity: int
    time_seconds: float
    optindex: float


@dataclass(frozen=True)
class MasksResult:
    masks: tuple[Mask, ...]
    covered: int
    total: int
    total_time: float

    @property
    def count(self) -> int:
        return len(self.masks)

    @property
    def coverage(self) -> float:
        if self.total == 0:
            return 0.0
        return self.covered / self.total


def mask(password: str) -> str:
    mask = "".join(_TOKEN[classify(c)] for c in password)
    #TODO: hybrid mask
    return mask


def complexity(mask: str, custom_lens: dict[str, int] | None = None) -> int:
    lens = _COMPLEXITY | custom_lens if custom_lens else _COMPLEXITY
    mask = mask.replace('?', '')
    result = 1
    for c in mask:
        result *= lens[c]
    return result


def len_mask(mask: str) -> int:
    return len(mask)//2


def time_seconds_get(c: int, pps: int) -> float:
    return c / pps


def optindex_get(c: int, occurrence: int) -> float:
    return 1 - c / occurrence


def make_mask(mask: str, occurrence: int, pps: int, custom_lens: dict[str, int] | None = None) -> Mask:
    c = complexity(mask, custom_lens)
    return Mask(
        mask=mask,
        length=len_mask(mask),
        occurrence=occurrence,
        complexity=c,
        time_seconds=time_seconds_get(c, pps),
        optindex=optindex_get(c, occurrence),
    )


_KEYS = {
    "optindex": lambda m: m.optindex,
    "occurrence": lambda m: m.occurrence,
    "complexity": lambda m: -m.complexity,
}


class MaskGen:
    def __init__(self, pps: int, custom_lens: dict[str, int] | None = None, target_time: float | None = None):
        self.pps = pps
        self.custom_lens = custom_lens
        self.target_time = target_time
        self._occ: Counter[str] = Counter()

    def add(self, mask: str, occurrence: int) -> None:
        self._occ[mask] += occurrence

    @property
    def total_occurrence(self) -> int:
        return sum(self._occ.values())

    @staticmethod
    def _keep(mask: Mask, minlength, maxlength, minoccurrence, maxoccurrence,
              mincomplexity, maxcomplexity, mintime, maxtime) -> bool:
        if minlength is not None and mask.length < minlength: return False
        if maxlength is not None and mask.length > maxlength: return False
        if minoccurrence is not None and mask.occurrence < minoccurrence: return False
        if maxoccurrence is not None and mask.occurrence > maxoccurrence: return False
        if mincomplexity is not None and mask.complexity < mincomplexity: return False
        if maxcomplexity is not None and mask.complexity > maxcomplexity: return False
        if mintime is not None and mask.time_seconds < mintime: return False
        if maxtime is not None and mask.time_seconds > maxtime: return False
        return True

    def generate(self, sorting: str = "optindex", *,
                 minlength=None, maxlength=None,
                 minoccurrence=None, maxoccurrence=None,
                 mincomplexity=None, maxcomplexity=None,
                 mintime=None, maxtime=None) -> MasksResult:
        masks = [make_mask(m, o, self.pps, self.custom_lens) for m, o in self._occ.items()]
        kept = [
            m for m in masks
            if self._keep(m, minlength, maxlength, minoccurrence, maxoccurrence,
                          mincomplexity, maxcomplexity, mintime, maxtime)
        ]
        kept.sort(key=_KEYS[sorting], reverse=True)
        return self._collect(kept)

    def check(self, masks: Iterable[str]) -> MasksResult:
        selected = [
            make_mask(m.strip(), self._occ[m.strip()], self.pps, self.custom_lens)
            for m in masks
            if m.strip() in self._occ
        ]
        return self._collect(selected)

    def _collect(self, masks: list[Mask]) -> MasksResult:
        out: list[Mask] = []
        covered = 0
        total_time = 0.0
        for m in masks:
            out.append(m)
            covered += m.occurrence
            total_time += m.time_seconds
            if self.target_time is not None and total_time > self.target_time:
                break
        return MasksResult(masks=tuple(out), covered=covered, total=self.total_occurrence, total_time=total_time)
