"""
Validators for cloudscaf input.
"""

import re
from typing import Any, Dict, List


def validate_name(name: str) -> bool:
    """
    Validate that a name follows DNS-1123 subdomain format.
    Used for Kubernetes resource names.
    """
    if not name or len(name) > 253:
        return False
    # DNS-1123 subdomain: lowercase alphanumeric, '-', and '.'
    pattern = r"^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$"
    return bool(re.match(pattern, name))


def validate_port(port: int) -> bool:
    """Validate that port is in valid range."""
    return 1 <= port <= 65535


def validate_replicas(replicas: int) -> bool:
    """Validate that replicas is a positive number."""
    return replicas > 0


def validate_image(image: str) -> bool:
    """Validate that image string is not empty."""
    return bool(image and image.strip())


def validate_provider(provider: str) -> bool:
    """Validate that provider is supported."""
    supported_providers = ["kubernetes", "aws", "gcp", "azure"]
    return provider.lower() in supported_providers


def validate_spec(spec_dict: Dict[str, Any]) -> tuple[bool, List[str]]:
    """
    Validate a complete spec dictionary.
    Returns (is_valid, list_of_errors).
    """
    errors = []

    name = spec_dict.get("name", "")
    if not validate_name(name):
        errors.append(
            f"Invalid name '{name}'. Must be a valid DNS-1123 subdomain "
            "(lowercase alphanumeric, '-', and '.')"
        )

    port = spec_dict.get("port", 8080)
    if not validate_port(port):
        errors.append(f"Invalid port {port}. Must be between 1 and 65535")

    replicas = spec_dict.get("replicas", 3)
    if not validate_replicas(replicas):
        errors.append(f"Invalid replicas {replicas}. Must be a positive number")

    image = spec_dict.get("image", "")
    if not validate_image(image):
        errors.append("Image cannot be empty")

    provider = spec_dict.get("provider", "kubernetes")
    if not validate_provider(provider):
        errors.append(f"Invalid provider '{provider}'. Supported: kubernetes, aws, gcp, azure")

    return len(errors) == 0, errors
