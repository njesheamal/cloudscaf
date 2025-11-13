"""
Default profile settings for different environments (dev, staging, prod).
"""

from typing import Dict, Optional
from cloudscaf.models import ProfileConfig, ResourceLimits


# Default profile configurations
DEFAULT_PROFILES: Dict[str, ProfileConfig] = {
    "dev": ProfileConfig(
        name="dev",
        replicas=1,
        resources=ResourceLimits(
            cpu="100m",
            memory="128Mi",
        ),
        environment={
            "ENV": "development",
            "LOG_LEVEL": "debug",
        },
        labels={
            "environment": "dev",
        },
        annotations={
            "cloudscaf.io/profile": "dev",
        },
    ),
    "staging": ProfileConfig(
        name="staging",
        replicas=2,
        resources=ResourceLimits(
            cpu="250m",
            memory="256Mi",
        ),
        environment={
            "ENV": "staging",
            "LOG_LEVEL": "info",
        },
        labels={
            "environment": "staging",
        },
        annotations={
            "cloudscaf.io/profile": "staging",
        },
    ),
    "prod": ProfileConfig(
        name="prod",
        replicas=3,
        resources=ResourceLimits(
            cpu="500m",
            memory="512Mi",
        ),
        environment={
            "ENV": "production",
            "LOG_LEVEL": "warn",
        },
        labels={
            "environment": "prod",
        },
        annotations={
            "cloudscaf.io/profile": "prod",
        },
    ),
}


def get_profile(name: str) -> Optional[ProfileConfig]:
    """
    Get a profile configuration by name.
    
    Args:
        name: The profile name (dev, staging, prod)
    
    Returns:
        ProfileConfig if found, None otherwise
    """
    return DEFAULT_PROFILES.get(name.lower())


def list_profiles() -> list[str]:
    """
    List all available profile names.
    
    Returns:
        List of profile names
    """
    return list(DEFAULT_PROFILES.keys())


def create_custom_profile(
    name: str,
    replicas: int = 1,
    cpu: Optional[str] = None,
    memory: Optional[str] = None,
    environment: Optional[Dict[str, str]] = None,
) -> ProfileConfig:
    """
    Create a custom profile configuration.
    
    Args:
        name: Profile name
        replicas: Number of replicas
        cpu: CPU limit
        memory: Memory limit
        environment: Environment variables
    
    Returns:
        A new ProfileConfig instance
    """
    return ProfileConfig(
        name=name,
        replicas=replicas,
        resources=ResourceLimits(cpu=cpu, memory=memory),
        environment=environment or {},
        labels={"environment": name},
        annotations={"cloudscaf.io/profile": name},
    )
