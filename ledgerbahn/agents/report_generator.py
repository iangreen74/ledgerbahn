"""report_generator agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class Report_generatorAgent(BaseAgent):
    name = "report_generator"
    prompt_file = "report_generator.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute report_generator agent task."""
        raise NotImplementedError("TODO: implement report_generator agent logic")
