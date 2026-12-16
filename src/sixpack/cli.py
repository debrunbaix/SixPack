import typer

from sixpack import __version__
from sixpack.commands.statsgen import statsgen


app = typer.Typer(
    help="A statistical password analysis toolkit in Python (modern version of PACK).",
    no_args_is_help=True,
    add_completion=False,
)

app.command()(statsgen)


@app.command()
def version() -> None:
    """Show version."""
    typer.echo(f"SixPack {__version__}")


def main() -> None:
    app()
