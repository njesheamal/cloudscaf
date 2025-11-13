"""
cloudscaf - Cloud Scaffold

Scaffold cloud service configs in one command.
"""

__version__ = "0.1.0"

from cloudscaf.models import ServiceConfig, ProfileConfig
from cloudscaf.generator import generate_yaml
from cloudscaf.validators import validate_config
from cloudscaf.profiles import get_profile

__all__ = [
    "ServiceConfig",
    "ProfileConfig",
    "generate_yaml",
    "validate_config",
    "get_profile",
]
