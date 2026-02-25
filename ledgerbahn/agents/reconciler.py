"""reconciler agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class ReconcilerAgent(BaseAgent):
    name = "reconciler"
    prompt_file = "reconciler.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute reconciler agent task."""
        raise NotImplementedError("TODO: implement reconciler agent logic")
