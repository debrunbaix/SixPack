import csv
from collections import Counter
from collections.abc import Iterable
from pathlib import Path


def write_mask_csv(masks: Counter[str], output: Path) -> None:
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for mask, count in masks.most_common():
            writer.writerow([mask, count])


def write_masklist(masks: Iterable[str], output: Path) -> None:
    with output.open("w", encoding="utf-8") as f:
        for mask in masks:
            f.write(f"{mask}\n")
