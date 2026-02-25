"""cfo_advisor agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class Cfo_advisorAgent(BaseAgent):
    name = "cfo_advisor"
    prompt_file = "cfo_advisor.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute cfo_advisor agent task."""
        raise NotImplementedError("TODO: implement cfo_advisor agent logic")
