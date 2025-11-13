"""
Data models for cloudscaf.
"""

from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class ServiceProfile:
    """Represents a cloud service profile with configuration templates."""

    name: str
    provider: str  # 'kubernetes', 'aws', 'gcp', 'azure', etc.
    description: str
    template_type: str  # 'deployment', 'service', 'ingress', etc.
    config: Dict[str, Any] = field(default_factory=dict)


@dataclass
class CloudSpec:
    """Represents a cloud service specification from user input."""

    name: str
    service_type: str
    provider: str = "kubernetes"
    replicas: int = 3
    port: int = 8080
    image: str = "nginx:latest"
    environment: Dict[str, str] = field(default_factory=dict)
    resources: Dict[str, Any] = field(default_factory=dict)
    labels: Dict[str, str] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CloudSpec":
        """Create a CloudSpec from a dictionary."""
        return cls(
            name=data.get("name", "my-service"),
            service_type=data.get("service_type", "web"),
            provider=data.get("provider", "kubernetes"),
            replicas=data.get("replicas", 3),
            port=data.get("port", 8080),
            image=data.get("image", "nginx:latest"),
            environment=data.get("environment", {}),
            resources=data.get("resources", {}),
            labels=data.get("labels", {}),
            metadata=data.get("metadata", {}),
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert CloudSpec to a dictionary."""
        return {
            "name": self.name,
            "service_type": self.service_type,
            "provider": self.provider,
            "replicas": self.replicas,
            "port": self.port,
            "image": self.image,
            "environment": self.environment,
            "resources": self.resources,
            "labels": self.labels,
            "metadata": self.metadata,
        }
