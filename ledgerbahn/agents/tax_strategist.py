"""tax_strategist agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class Tax_strategistAgent(BaseAgent):
    name = "tax_strategist"
    prompt_file = "tax_strategist.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute tax_strategist agent task."""
        raise NotImplementedError("TODO: implement tax_strategist agent logic")
