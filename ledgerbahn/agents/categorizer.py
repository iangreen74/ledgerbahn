"""categorizer agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class CategorizerAgent(BaseAgent):
    name = "categorizer"
    prompt_file = "categorizer.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute categorizer agent task."""
        raise NotImplementedError("TODO: implement categorizer agent logic")
