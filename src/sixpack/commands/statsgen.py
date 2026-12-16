from pathlib import Path
from typing import Annotated
from sixpack.io.reader import read_passwords
from sixpack.core.stats import StatsAggregator
from sixpack.report.text import render, console
from sixpack.io.writer import write_mask_csv


import typer


def _keep(password: str, minlength: int | None, maxlength: int | None) -> bool:
    if minlength is not None and len(password) < minlength:
        return False
    if maxlength is not None and len(password) > maxlength:
        return False
    return True


def statsgen(
    file: Annotated[Path, typer.Argument(exists=True, dir_okay=False, readable=True, help="Wordlist to analyze.")],
    output_masks: Annotated[Path | None, typer.Option("--output-masks", "-o", help="Save masks and stats to a file.")] = None,
    minlength: Annotated[int | None, typer.Option(help="Minimum password length")] = None,
    maxlength: Annotated[int | None, typer.Option(help="Maximum password length")] = None,
) -> None:
    """Analyze a password list (lengths, charsets, complexity, masks)."""

    agg = StatsAggregator()
    filtered = 0
    for password in read_passwords(file):
        if not _keep(password, minlength, maxlength):
            filtered += 1
            continue
        agg.record(password)

    render(agg.summary(), file)
    if output_masks is not None:
        write_mask_csv(agg.masks, output_masks)
        console.print(f"[dim][i][/] Saved [bold]{len(agg.masks)}[/] masks to [cyan]{output_masks}[/]")
