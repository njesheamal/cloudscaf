"""
Config file generator for cloudscaf.
"""

import yaml
from pathlib import Path
from typing import Dict, Any, List
from cloudscaf.models import CloudSpec
from cloudscaf.profiles import get_profiles_for_spec


class ConfigGenerator:
    """Generates cloud service configuration files."""

    def __init__(self, spec: CloudSpec):
        self.spec = spec

    def generate(self, output_dir: str) -> List[str]:
        """
        Generate configuration files from the spec.
        Returns a list of generated file paths.
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        generated_files = []
        profiles = get_profiles_for_spec(self.spec.to_dict())

        for profile_type, profile in profiles.items():
            filename = f"{profile_type}.yaml"
            filepath = output_path / filename

            with open(filepath, "w") as f:
                yaml.dump(
                    profile.config,
                    f,
                    default_flow_style=False,
                    sort_keys=False,
                    allow_unicode=True,
                )

            generated_files.append(str(filepath))

        return generated_files

    @staticmethod
    def from_yaml_file(filepath: str) -> "ConfigGenerator":
        """Create a ConfigGenerator from a YAML specification file."""
        with open(filepath, "r") as f:
            spec_dict = yaml.safe_load(f)

        spec = CloudSpec.from_dict(spec_dict)
        return ConfigGenerator(spec)

    @staticmethod
    def from_dict(spec_dict: Dict[str, Any]) -> "ConfigGenerator":
        """Create a ConfigGenerator from a dictionary."""
        spec = CloudSpec.from_dict(spec_dict)
        return ConfigGenerator(spec)
