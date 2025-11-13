"""
cloudscaf - Cloud Scaffold

A Python CLI tool that generates opinionated, ready-to-edit config files for cloud services.
"""

__version__ = "0.1.0"
__author__ = "cloudscaf contributors"

from cloudscaf.models import CloudSpec, ServiceProfile
from cloudscaf.generator import ConfigGenerator

__all__ = ["CloudSpec", "ServiceProfile", "ConfigGenerator"]
