# cloudscaf

cloudscaf (Cloud Scaffold) - A Python CLI tool that generates opinionated, ready-to-edit config files for cloud services so developers don't have to think about boilerplate.

## Features

- 🚀 Generate Kubernetes deployment and service configurations instantly
- ✅ Built-in validation for common configuration errors
- 🎯 Opinionated defaults that follow best practices
- 📝 Easy-to-customize YAML specifications
- 🔧 Support for multiple cloud providers (Kubernetes, AWS, GCP, Azure)

## Installation

```bash
pip install -e .
```

## Quick Start

### 1. Initialize a sample specification

```bash
cloudscaf init -o my-service.yaml
```

This creates a sample YAML specification file with sensible defaults.

### 2. Customize your specification

Edit `my-service.yaml` to match your service requirements:

```yaml
name: my-web-app
service_type: web
provider: kubernetes
replicas: 3
port: 8080
image: nginx:1.21-alpine
environment:
  ENV: production
  LOG_LEVEL: info
resources:
  requests:
    memory: 128Mi
    cpu: 100m
  limits:
    memory: 256Mi
    cpu: 200m
labels:
  team: platform
  tier: frontend
```

### 3. Generate configuration files

```bash
cloudscaf generate my-service.yaml -o ./output
```

This generates ready-to-use configuration files:
- `deployment.yaml` - Kubernetes Deployment configuration
- `service.yaml` - Kubernetes Service configuration
- `metadata.yaml` - Service metadata and summary

## Usage

### Commands

**`cloudscaf init`** - Create a sample specification file

```bash
cloudscaf init -o my-spec.yaml
```

**`cloudscaf generate`** - Generate config files from a specification

```bash
cloudscaf generate my-spec.yaml -o ./output
```

Options:
- `-o, --output` - Output directory for generated files (default: ./output)
- `--validate-only` - Only validate the spec without generating files

### Validation

cloudscaf validates your specifications before generating configs:

```bash
cloudscaf generate my-spec.yaml --validate-only
```

Validates:
- Service names (DNS-1123 subdomain format)
- Port numbers (1-65535)
- Replica counts (positive integers)
- Image names (non-empty)
- Provider support

## Project Structure

```
cloudscaf/
  README.md
  pyproject.toml
  .gitignore
  
  cloudscaf/
    __init__.py       # Package initialization
    cli.py            # CLI interface
    models.py         # Data models
    generator.py      # Config file generator
    validators.py     # Input validation
    profiles.py       # Cloud service profiles
    templates/
      README.md       # Template documentation
  
  examples/
    sample_spec.yaml           # Example input
    sample_output/
      deployment.yaml          # Generated deployment
      service.yaml             # Generated service
      metadata.yaml            # Generated metadata
```

## Examples

See the `examples/` directory for sample specifications and generated outputs.

## Development

### Install development dependencies

```bash
pip install -e ".[dev]"
```

### Run tests

```bash
pytest
```

## License

MIT
