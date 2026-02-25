"""ingester agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class IngesterAgent(BaseAgent):
    name = "ingester"
    prompt_file = "ingester.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute ingester agent task."""
        raise NotImplementedError("TODO: implement ingester agent logic")
