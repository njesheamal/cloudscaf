# Templates

This directory contains template resources for cloudscaf.

## Template Types

Currently supported templates:

- **Kubernetes Deployment**: Standard deployment configuration with opinionated defaults
- **Kubernetes Service**: Service configuration for exposing deployments
- **Metadata**: Service metadata and configuration summary

## Adding Custom Templates

Templates are generated programmatically based on service profiles defined in `profiles.py`.
To add new templates:

1. Define a new profile function in `cloudscaf/profiles.py`
2. Return a `ServiceProfile` with the appropriate configuration
3. Update `get_profiles_for_spec()` to include your new profile

## Template Features

- Opinionated defaults for common use cases
- Resource limits and requests
- Environment variable configuration
- Label management
- Multi-provider support (Kubernetes, AWS, GCP, Azure)
