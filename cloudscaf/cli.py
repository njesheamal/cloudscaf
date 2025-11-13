"""
Command-line interface for cloudscaf.
"""

import sys
import click
import yaml
from pathlib import Path
from cloudscaf.generator import ConfigGenerator
from cloudscaf.validators import validate_spec


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """
    cloudscaf - Cloud Scaffold

    Generate opinionated, ready-to-edit config files for cloud services.
    """
    pass


@cli.command()
@click.argument("spec_file", type=click.Path(exists=True))
@click.option(
    "-o",
    "--output",
    default="./output",
    help="Output directory for generated files",
    type=click.Path(),
)
@click.option(
    "--validate-only",
    is_flag=True,
    help="Only validate the spec file without generating configs",
)
def generate(spec_file, output, validate_only):
    """Generate cloud config files from a YAML specification."""
    try:
        # Load and validate the spec
        with open(spec_file, "r") as f:
            spec_dict = yaml.safe_load(f)

        is_valid, errors = validate_spec(spec_dict)

        if not is_valid:
            click.echo("❌ Validation failed:", err=True)
            for error in errors:
                click.echo(f"  - {error}", err=True)
            sys.exit(1)

        if validate_only:
            click.echo("✓ Specification is valid")
            return

        # Generate config files
        generator = ConfigGenerator.from_dict(spec_dict)
        generated_files = generator.generate(output)

        click.echo(f"✓ Generated {len(generated_files)} configuration file(s):")
        for filepath in generated_files:
            click.echo(f"  - {filepath}")

    except FileNotFoundError:
        click.echo(f"❌ Error: Spec file '{spec_file}' not found", err=True)
        sys.exit(1)
    except yaml.YAMLError as e:
        click.echo(f"❌ Error parsing YAML: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option(
    "-o",
    "--output",
    default="./sample_spec.yaml",
    help="Output path for the sample spec file",
    type=click.Path(),
)
def init(output):
    """Create a sample specification file to get started."""
    sample_spec = {
        "name": "my-service",
        "service_type": "web",
        "provider": "kubernetes",
        "replicas": 3,
        "port": 8080,
        "image": "nginx:latest",
        "environment": {
            "ENV": "production",
            "LOG_LEVEL": "info",
        },
        "resources": {
            "requests": {
                "memory": "128Mi",
                "cpu": "100m",
            },
            "limits": {
                "memory": "256Mi",
                "cpu": "200m",
            },
        },
        "labels": {
            "team": "platform",
            "tier": "frontend",
        },
        "metadata": {
            "description": "Sample web service",
            "version": "1.0.0",
        },
    }

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w") as f:
        yaml.dump(sample_spec, f, default_flow_style=False, sort_keys=False)

    click.echo(f"✓ Created sample specification at: {output}")
    click.echo("\nNext steps:")
    click.echo(f"  1. Edit {output} to customize your service")
    click.echo(f"  2. Run: cloudscaf generate {output}")


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == "__main__":
    main()
