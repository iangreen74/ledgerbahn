"""Settings for the autonomous organization."""

from __future__ import annotations

from dataclasses import dataclass

from bahn.config import Settings as BahnSettings


@dataclass
class Settings(BahnSettings):
    """Domain-specific settings. Inherits all bahn engine settings."""
    pass
