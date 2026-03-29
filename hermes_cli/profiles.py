"""
Profile management utilities for Hermes Agent.

Provides functions for discovering and managing Hermes profiles under
~/.hermes/profiles/<name>/.

Each profile has its own HERMES_HOME, config.yaml, .env, and gateway.pid file.
"""

import os
from pathlib import Path
from typing import List, Optional


def get_profiles_root() -> Path:
    """
    Get the root directory where profiles are stored.

    Returns:
        Path to the profiles root directory (~/.hermes/profiles/)
    """
    hermes_home = Path(os.path.expanduser("~/.hermes"))
    return hermes_home / "profiles"


def list_profiles() -> List[str]:
    """
    Discover all available profiles.

    Returns:
        Sorted list of profile names.
    """
    profiles_root = get_profiles_root()
    if not profiles_root.exists():
        return []

    profiles = []
    for item in profiles_root.iterdir():
        if item.is_dir():
            profiles.append(item.name)

    return sorted(profiles)


def profile_exists(profile_name: str) -> bool:
    """
    Check if a profile exists.

    Args:
        profile_name: Name of the profile to check

    Returns:
        True if the profile directory exists, False otherwise.
    """
    profile_path = get_profile_path(profile_name)
    if profile_path is None:
        return False
    return profile_path.exists() and profile_path.is_dir()


def get_profile_path(profile_name: str) -> Optional[Path]:
    """
    Get the HERMES_HOME path for a given profile.

    Args:
        profile_name: Name of the profile directory

    Returns:
        Path to the profile's HERMES_HOME, or None if invalid name.
    """
    if not profile_name or not isinstance(profile_name, str):
        return None

    # Prevent directory traversal
    if "/" in profile_name or "\\" in profile_name or ".." in profile_name:
        return None

    profiles_root = get_profiles_root()
    return profiles_root / profile_name


def get_current_profile() -> Optional[str]:
    """
    Get the name of the currently active profile from HERMES_HOME.

    Returns:
        Profile name if HERMES_HOME is set to a profile directory,
        None if using default hermes home.
    """
    hermes_home = Path(os.environ.get("HERMES_HOME", os.path.expanduser("~/.hermes")))
    profiles_root = get_profiles_root()

    # Check if current HERMES_HOME is within profiles directory
    try:
        relative = hermes_home.relative_to(profiles_root)
        # First component is the profile name
        return relative.parts[0] if relative.parts else None
    except ValueError:
        # Not within profiles directory (using default hermes home)
        return None
