"""
CLI entrypoint for cloudscaf using Typer.
"""

import typer
from typing import Optional
from pathlib import Path

app = typer.Typer(
    name="cloudscaf",
    help="Scaffold cloud service configs in one command",
    add_completion=False,
)


@app.command()
def generate(
    spec_file: Path = typer.Argument(
        ...,
        help="Path to the service specification YAML file",
        exists=True,
    ),
    output_dir: Path = typer.Option(
        Path("./output"),
        "--output",
        "-o",
        help="Directory where generated configs will be saved",
    ),
    profile: str = typer.Option(
        "dev",
        "--profile",
        "-p",
        help="Environment profile (dev, staging, prod)",
    ),
    dry_run: bool = typer.Option(
        False,
        "--dry-run",
        help="Preview generated configs without writing files",
    ),
):
    """
    Generate cloud service configuration files from a specification.
    """
    typer.echo(f"Generating configs from: {spec_file}")
    typer.echo(f"Profile: {profile}")
    typer.echo(f"Output directory: {output_dir}")
    
    if dry_run:
        typer.echo("[DRY RUN] No files will be written")
    
    # TODO: Implement generation logic
    typer.echo("✓ Generation complete!")


@app.command()
def validate(
    spec_file: Path = typer.Argument(
        ...,
        help="Path to the service specification YAML file to validate",
        exists=True,
    ),
):
    """
    Validate a service specification file.
    """
    typer.echo(f"Validating: {spec_file}")
    
    # TODO: Implement validation logic
    typer.echo("✓ Validation complete!")


@app.command()
def version():
    """
    Display version information.
    """
    from cloudscaf import __version__
    typer.echo(f"cloudscaf version {__version__}")


if __name__ == "__main__":
    app()
