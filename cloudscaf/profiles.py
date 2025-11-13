"""
Cloud service profiles for cloudscaf.
"""

from typing import Dict, Any
from cloudscaf.models import ServiceProfile


def get_kubernetes_deployment_profile(spec: Dict[str, Any]) -> ServiceProfile:
    """Generate a Kubernetes deployment profile."""
    return ServiceProfile(
        name=f"{spec['name']}-deployment",
        provider="kubernetes",
        description="Kubernetes Deployment configuration",
        template_type="deployment",
        config={
            "apiVersion": "apps/v1",
            "kind": "Deployment",
            "metadata": {
                "name": spec["name"],
                "labels": {
                    "app": spec["name"],
                    **spec.get("labels", {}),
                },
            },
            "spec": {
                "replicas": spec.get("replicas", 3),
                "selector": {
                    "matchLabels": {
                        "app": spec["name"],
                    },
                },
                "template": {
                    "metadata": {
                        "labels": {
                            "app": spec["name"],
                            **spec.get("labels", {}),
                        },
                    },
                    "spec": {
                        "containers": [
                            {
                                "name": spec["name"],
                                "image": spec.get("image", "nginx:latest"),
                                "ports": [
                                    {
                                        "containerPort": spec.get("port", 8080),
                                    },
                                ],
                                "env": [
                                    {"name": k, "value": v}
                                    for k, v in spec.get("environment", {}).items()
                                ],
                                "resources": spec.get(
                                    "resources",
                                    {
                                        "requests": {
                                            "memory": "128Mi",
                                            "cpu": "100m",
                                        },
                                        "limits": {
                                            "memory": "256Mi",
                                            "cpu": "200m",
                                        },
                                    },
                                ),
                            }
                        ],
                    },
                },
            },
        },
    )


def get_kubernetes_service_profile(spec: Dict[str, Any]) -> ServiceProfile:
    """Generate a Kubernetes service profile."""
    return ServiceProfile(
        name=f"{spec['name']}-service",
        provider="kubernetes",
        description="Kubernetes Service configuration",
        template_type="service",
        config={
            "apiVersion": "v1",
            "kind": "Service",
            "metadata": {
                "name": spec["name"],
                "labels": {
                    "app": spec["name"],
                    **spec.get("labels", {}),
                },
            },
            "spec": {
                "type": "ClusterIP",
                "selector": {
                    "app": spec["name"],
                },
                "ports": [
                    {
                        "protocol": "TCP",
                        "port": spec.get("port", 8080),
                        "targetPort": spec.get("port", 8080),
                    },
                ],
            },
        },
    )


def get_metadata_profile(spec: Dict[str, Any]) -> ServiceProfile:
    """Generate a metadata profile."""
    return ServiceProfile(
        name=f"{spec['name']}-metadata",
        provider=spec.get("provider", "kubernetes"),
        description="Service metadata and configuration summary",
        template_type="metadata",
        config={
            "name": spec["name"],
            "service_type": spec.get("service_type", "web"),
            "provider": spec.get("provider", "kubernetes"),
            "created_by": "cloudscaf",
            "version": "0.1.0",
            "configuration": {
                "replicas": spec.get("replicas", 3),
                "port": spec.get("port", 8080),
                "image": spec.get("image", "nginx:latest"),
            },
            "metadata": spec.get("metadata", {}),
        },
    )


def get_profiles_for_spec(spec: Dict[str, Any]) -> Dict[str, ServiceProfile]:
    """
    Get all relevant profiles for a given spec.
    Returns a dictionary mapping profile types to ServiceProfile objects.
    """
    provider = spec.get("provider", "kubernetes").lower()

    if provider == "kubernetes":
        return {
            "deployment": get_kubernetes_deployment_profile(spec),
            "service": get_kubernetes_service_profile(spec),
            "metadata": get_metadata_profile(spec),
        }
    else:
        # For other providers, just return metadata for now
        return {
            "metadata": get_metadata_profile(spec),
        }
