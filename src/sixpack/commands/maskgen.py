from sixpack.io.reader import read_masks
from sixpack.core.mask import complexity
from pathlib import Path
from typing import Annotated
import typer


def _keep(mask: str, minlength: int | None, maxlength: int | None) -> bool:
    if minlength is not None and len(mask)//2 < minlength:
        return False
    if maxlength is not None and len(mask)//2 > maxlength:
        return False
    return True


def maskgen(
    file: Annotated[Path, typer.Argument(exists=True, dir_okay=False, readable=True, help="statsgen's file to analyze.")],
    output_masks: Annotated[Path | None, typer.Option("--output-masks", "-o", help="Save masklist to a file.")] = None,
    minlength: Annotated[int | None, typer.Option(help="Minimum mask length")] = None,
    maxlength: Annotated[int | None, typer.Option(help="Maximum mask length")] = None,
    pps: Annotated[int, typer.Option(help="Cracking speed in Password Per Second. (default: 1e9)")] = 1e9
) -> None:
    """Analyze a statsgen output to create masklist."""
    for mask, occurence in read_masks(file):
