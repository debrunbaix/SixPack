import typer

from sixpack import __version__
from sixpack.commands.statsgen import statsgen
from sixpack.commands.maskgen import maskgen


app = typer.Typer(
    help="A statistical password analysis toolkit in Python (modern version of PACK).",
    no_args_is_help=True,
    add_completion=False,
)

app.command()(statsgen)
app.command()(maskgen)


@app.command()
def version() -> None:
    """Show version."""
    typer.echo(f"SixPack {__version__}")


def main() -> None:
    app()
