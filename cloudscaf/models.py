"""
Data models for cloudscaf configuration.
"""

from dataclasses import dataclass, field
from typing import Optional, Dict, List, Any


@dataclass
class ResourceLimits:
    """Resource limits for a service."""
    cpu: Optional[str] = None
    memory: Optional[str] = None
    storage: Optional[str] = None


@dataclass
class ProfileConfig:
    """
    Configuration for an environment profile (dev, staging, prod).
    """
    name: str
    replicas: int = 1
    resources: ResourceLimits = field(default_factory=ResourceLimits)
    environment: Dict[str, str] = field(default_factory=dict)
    annotations: Dict[str, str] = field(default_factory=dict)
    labels: Dict[str, str] = field(default_factory=dict)


@dataclass
class ServiceConfig:
    """
    Configuration for a cloud service.
    """
    name: str
    image: str
    version: str = "latest"
    port: int = 8080
    protocol: str = "TCP"
    replicas: int = 1
    namespace: str = "default"
    
    # Resource configuration
    resources: ResourceLimits = field(default_factory=ResourceLimits)
    
    # Environment variables
    environment: Dict[str, str] = field(default_factory=dict)
    
    # Labels and annotations
    labels: Dict[str, str] = field(default_factory=dict)
    annotations: Dict[str, str] = field(default_factory=dict)
    
    # Additional configuration
    health_check: Optional[Dict[str, Any]] = None
    volumes: List[Dict[str, Any]] = field(default_factory=list)
    secrets: List[str] = field(default_factory=list)
    config_maps: List[str] = field(default_factory=list)

    def merge_profile(self, profile: ProfileConfig) -> "ServiceConfig":
        """
        Merge a profile configuration into this service config.
        Profile values override service values where specified.
        """
        self.replicas = profile.replicas or self.replicas
        
        if profile.resources.cpu:
            self.resources.cpu = profile.resources.cpu
        if profile.resources.memory:
            self.resources.memory = profile.resources.memory
        if profile.resources.storage:
            self.resources.storage = profile.resources.storage
        
        self.environment.update(profile.environment)
        self.labels.update(profile.labels)
        self.annotations.update(profile.annotations)
        
        return self
