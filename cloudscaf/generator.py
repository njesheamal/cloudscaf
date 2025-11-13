"""
Functions to generate YAML configuration files from service configs.
"""

from typing import Dict, Any
import yaml
from cloudscaf.models import ServiceConfig


def generate_deployment(config: ServiceConfig) -> Dict[str, Any]:
    """
    Generate a Kubernetes deployment configuration.
    """
    deployment = {
        "apiVersion": "apps/v1",
        "kind": "Deployment",
        "metadata": {
            "name": config.name,
            "namespace": config.namespace,
            "labels": {
                "app": config.name,
                **config.labels,
            },
            "annotations": config.annotations,
        },
        "spec": {
            "replicas": config.replicas,
            "selector": {
                "matchLabels": {
                    "app": config.name,
                }
            },
            "template": {
                "metadata": {
                    "labels": {
                        "app": config.name,
                        **config.labels,
                    }
                },
                "spec": {
                    "containers": [
                        {
                            "name": config.name,
                            "image": f"{config.image}:{config.version}",
                            "ports": [
                                {
                                    "containerPort": config.port,
                                    "protocol": config.protocol,
                                }
                            ],
                            "env": [
                                {"name": k, "value": v}
                                for k, v in config.environment.items()
                            ],
                        }
                    ]
                },
            },
        },
    }
    
    # Add resource limits if specified
    container = deployment["spec"]["template"]["spec"]["containers"][0]
    if any([config.resources.cpu, config.resources.memory]):
        container["resources"] = {}
        if config.resources.cpu or config.resources.memory:
            container["resources"]["limits"] = {}
            if config.resources.cpu:
                container["resources"]["limits"]["cpu"] = config.resources.cpu
            if config.resources.memory:
                container["resources"]["limits"]["memory"] = config.resources.memory
    
    return deployment


def generate_service(config: ServiceConfig) -> Dict[str, Any]:
    """
    Generate a Kubernetes service configuration.
    """
    service = {
        "apiVersion": "v1",
        "kind": "Service",
        "metadata": {
            "name": config.name,
            "namespace": config.namespace,
            "labels": {
                "app": config.name,
                **config.labels,
            },
            "annotations": config.annotations,
        },
        "spec": {
            "selector": {
                "app": config.name,
            },
            "ports": [
                {
                    "port": config.port,
                    "targetPort": config.port,
                    "protocol": config.protocol,
                }
            ],
            "type": "ClusterIP",
        },
    }
    
    return service


def generate_metadata(config: ServiceConfig) -> Dict[str, Any]:
    """
    Generate metadata about the generated configuration.
    """
    metadata = {
        "name": config.name,
        "version": config.version,
        "namespace": config.namespace,
        "image": f"{config.image}:{config.version}",
        "replicas": config.replicas,
        "port": config.port,
        "protocol": config.protocol,
        "labels": config.labels,
        "annotations": config.annotations,
    }
    
    return metadata


def generate_yaml(config: ServiceConfig) -> Dict[str, str]:
    """
    Generate all YAML files for a service configuration.
    
    Returns a dictionary with keys: deployment, service, metadata
    and values as YAML strings.
    """
    deployment = generate_deployment(config)
    service = generate_service(config)
    metadata = generate_metadata(config)
    
    return {
        "deployment": yaml.dump(deployment, default_flow_style=False, sort_keys=False),
        "service": yaml.dump(service, default_flow_style=False, sort_keys=False),
        "metadata": yaml.dump(metadata, default_flow_style=False, sort_keys=False),
    }
