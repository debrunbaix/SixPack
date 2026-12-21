from pathlib import Path
from typing import Annotated, Literal

import typer

from sixpack.core.mask import MaskGen
from sixpack.io.reader import read_masklist, read_masks
from sixpack.io.writer import write_masklist
from sixpack.report import console
from sixpack.report.masks import render


SortMode = Literal["optindex", "occurrence", "complexity"]


def maskgen(
    file: Annotated[Path, typer.Argument(exists=True, dir_okay=False, readable=True, help="Masks CSV from statsgen.")],
    output_masks: Annotated[Path | None, typer.Option("--output-masks", "-o", help="Save the mask list (one mask per line).")] = None,
    minlength: Annotated[int | None, typer.Option(help="Minimum mask length.")] = None,
    maxlength: Annotated[int | None, typer.Option(help="Maximum mask length.")] = None,
    minoccurrence: Annotated[int | None, typer.Option(help="Minimum mask occurrence.")] = None,
    maxoccurrence: Annotated[int | None, typer.Option(help="Maximum mask occurrence.")] = None,
    mincomplexity: Annotated[int | None, typer.Option(help="Minimum mask complexity.")] = None,
    maxcomplexity: Annotated[int | None, typer.Option(help="Maximum mask complexity.")] = None,
    mintime: Annotated[float | None, typer.Option(help="Minimum mask runtime (seconds).")] = None,
    maxtime: Annotated[float | None, typer.Option(help="Maximum mask runtime (seconds).")] = None,
    target_time: Annotated[float | None, typer.Option("--target-time", "-t", help="Stop once the total runtime exceeds this (seconds).")] = None,
    sort: Annotated[SortMode, typer.Option(help="Sort mode (default: optindex).")] = "optindex",
    checkmasks: Annotated[str | None, typer.Option(help="Comma-separated masks to check the coverage of.")] = None,
    checkmasks_file: Annotated[Path | None, typer.Option("--checkmasks-file", exists=True, dir_okay=False, readable=True, help="File with masks to check the coverage of (one mask per line).")] = None,
    pps: Annotated[int, typer.Option(help="Cracking speed in passwords per second.")] = 1_000_000_000,
    custom_charset1_len: Annotated[int | None, typer.Option(help="Size of custom charset 1 (?1).")] = None,
    custom_charset2_len: Annotated[int | None, typer.Option(help="Size of custom charset 2 (?2).")] = None,
    custom_charset3_len: Annotated[int | None, typer.Option(help="Size of custom charset 3 (?3).")] = None,
    custom_charset4_len: Annotated[int | None, typer.Option(help="Size of custom charset 4 (?4).")] = None,
) -> None:
    """Generate an optimized Hashcat mask list from a statsgen masks CSV."""
    custom_lens = {
        "1": custom_charset1_len,
        "2": custom_charset2_len,
        "3": custom_charset3_len,
        "4": custom_charset4_len,
    }
    custom_lens = {k: v for k, v in custom_lens.items() if v is not None}

    gen = MaskGen(pps=pps, custom_lens=custom_lens or None, target_time=target_time)
    for m, occ in read_masks(file):
        gen.add(m, occ)

    if checkmasks is not None:
        to_check = [m.strip() for m in checkmasks.split(",") if m.strip()]
        result = gen.check(to_check)
        title = "Mask coverage"
    elif checkmasks_file is not None:
        result = gen.check(read_masklist(checkmasks_file))
        title = "Mask coverage"
    else:
        result = gen.generate(
            sort,
            minlength=minlength,
            maxlength=maxlength,
            minoccurrence=minoccurrence,
            maxoccurrence=maxoccurrence,
            mincomplexity=mincomplexity,
            maxcomplexity=maxcomplexity,
            mintime=mintime,
            maxtime=maxtime,
        )
        title = "Mask list"

    render(result, file, title=title, matched=checkmasks is not None or checkmasks_file is not None)

    if output_masks is not None:
        write_masklist((m.mask for m in result.masks), output_masks)
        console.print(f"[dim][i][/] Saved [bold]{result.count}[/] masks to [cyan]{output_masks}[/]")
