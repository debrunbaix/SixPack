from sixpack.core.stats import StatSummary
from sixpack.core.charset import CharType
from collections import Counter
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box


console = Console()


_LABELS = {
    CharType.DIGIT: "digit",
    CharType.LOWER: "lower",
    CharType.UPPER: "upper",
    CharType.SPECIAL: "special",
}


def _frequency_table(title: str, counter: Counter, total: int, key_label: str) -> Table:
    table = Table(
        title=title,
        title_style="bold cyan",
        box=box.ROUNDED,
        header_style="bold",
        show_edge=True,
    )
    table.add_column(key_label, style="white", justify="right")
    table.add_column("Share",   style="green", justify="right")
    table.add_column("Count",   style="dim",   justify="right")

    for key, count in counter.most_common():
        pct = count * 100 // total
        table.add_row(str(key), f"{pct}%", str(count))
    return table


def _complexity_table(min_counts, max_counts) -> Table:
    table = Table(
        title="Password complexity",
        title_style="bold cyan",
        box=box.ROUNDED,
        header_style="bold",
    )
    table.add_column("Class", style="white", justify="right")
    table.add_column("Min",   style="yellow", justify="right")
    table.add_column("Max",   style="yellow", justify="right")

    for ct, label in _LABELS.items():
        table.add_row(label, str(min_counts.get(ct, 0)), str(max_counts.get(ct, 0)))
    return table


def render(summary: StatSummary, file: Path, analyzed: int | None = None) -> None:
    header = Panel(
        f"[bold]{summary.total}[/] passwords analyzed from [cyan]{file.name}[/]",
        border_style="cyan",
        expand=False,
    )
    console.print(header)
    console.print()

    console.print(_frequency_table("Length", summary.lengths, summary.total, "Length"))
    console.print()
    console.print(_frequency_table("Character set", summary.charsets, summary.total, "Set"))
    console.print()
    console.print(_complexity_table(summary.min_counts, summary.max_counts))
    console.print()
    console.print(_frequency_table("Simple masks", summary.masks, summary.total, "Mask"))
