from datetime import timedelta
from pathlib import Path

from rich import box
from rich.panel import Panel
from rich.table import Table

from sixpack.core.mask import MasksResult
from sixpack.report import console


def human_time(seconds: float) -> str:
    if seconds >= 60 * 60 * 24 * 365:
        return "> 1 year"
    if seconds < 60:
        return f"{int(seconds)}s"
    return str(timedelta(seconds=int(seconds)))


def _mask_table(result: MasksResult, title: str) -> Table:
    table = Table(
        title=title,
        title_style="bold cyan",
        box=box.ROUNDED,
        header_style="bold",
        show_edge=True,
    )
    table.add_column("Length", style="white", justify="right")
    table.add_column("Mask", style="white")
    table.add_column("Share", style="green", justify="right")
    table.add_column("Count", style="dim", justify="right")
    table.add_column("Time", style="yellow", justify="right")

    for m in result.masks:
        pct = (m.occurrence * 100 // result.total) if result.total else 0
        table.add_row(str(m.length), m.mask, f"{pct}%", str(m.occurrence), human_time(m.time_seconds))
    return table


def _summary_panel(result: MasksResult, matched: bool) -> Panel:
    pct = int(result.coverage * 100)
    first = "Masks matched:  " if matched else "Masks generated: "
    body = (
        f"{first}[bold]{result.count}[/]\n"
        f"Masks coverage:   [green]{pct}%[/] ({result.covered}/{result.total})\n"
        f"Masks runtime:    [yellow]{human_time(result.total_time)}[/]"
    )
    return Panel(body, title="[bold cyan]Summary[/]", border_style="cyan", expand=False)


def render(result: MasksResult, file: Path, title: str, matched: bool = False) -> None:
    header = Panel(
        f"Mask analysis of [cyan]{file.name}[/]",
        border_style="cyan",
        expand=False,
    )
    console.print(header)
    console.print()
    console.print(_mask_table(result, title))
    console.print()
    console.print(_summary_panel(result, matched))
