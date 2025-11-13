"""
Validation logic for service configurations.
"""

from typing import List, Optional
from cloudscaf.models import ServiceConfig


class ValidationError(Exception):
    """Exception raised when validation fails."""
    pass


def validate_name(name: str) -> List[str]:
    """Validate service name follows Kubernetes naming conventions."""
    errors = []
    
    if not name:
        errors.append("Service name cannot be empty")
        return errors
    
    if len(name) > 63:
        errors.append("Service name must be 63 characters or less")
    
    if not name[0].isalnum():
        errors.append("Service name must start with an alphanumeric character")
    
    if not name[-1].isalnum():
        errors.append("Service name must end with an alphanumeric character")
    
    # Check for valid characters (lowercase alphanumeric and hyphens)
    for char in name:
        if not (char.isalnum() or char == "-"):
            errors.append(f"Service name contains invalid character: '{char}'")
            break
    
    return errors


def validate_image(image: str) -> List[str]:
    """Validate container image name."""
    errors = []
    
    if not image:
        errors.append("Image name cannot be empty")
        return errors
    
    # Basic validation - image should have at least a name
    if "/" in image:
        parts = image.split("/")
        if len(parts) > 3:
            errors.append("Image name has invalid format")
    
    return errors


def validate_port(port: int) -> List[str]:
    """Validate port number."""
    errors = []
    
    if port < 1 or port > 65535:
        errors.append(f"Port must be between 1 and 65535, got {port}")
    
    return errors


def validate_replicas(replicas: int) -> List[str]:
    """Validate replica count."""
    errors = []
    
    if replicas < 0:
        errors.append(f"Replicas must be non-negative, got {replicas}")
    
    return errors


def validate_namespace(namespace: str) -> List[str]:
    """Validate Kubernetes namespace name."""
    errors = []
    
    if not namespace:
        errors.append("Namespace cannot be empty")
        return errors
    
    if len(namespace) > 63:
        errors.append("Namespace must be 63 characters or less")
    
    # Namespace follows similar rules as service name
    if not namespace[0].isalnum():
        errors.append("Namespace must start with an alphanumeric character")
    
    if not namespace[-1].isalnum():
        errors.append("Namespace must end with an alphanumeric character")
    
    return errors


def validate_config(config: ServiceConfig) -> List[str]:
    """
    Validate a complete service configuration.
    
    Returns a list of validation error messages. Empty list means valid.
    """
    errors = []
    
    # Validate individual fields
    errors.extend(validate_name(config.name))
    errors.extend(validate_image(config.image))
    errors.extend(validate_port(config.port))
    errors.extend(validate_replicas(config.replicas))
    errors.extend(validate_namespace(config.namespace))
    
    # Validate protocol
    valid_protocols = ["TCP", "UDP", "SCTP"]
    if config.protocol not in valid_protocols:
        errors.append(f"Protocol must be one of {valid_protocols}, got '{config.protocol}'")
    
    return errors
