"""quickbooks connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class QuickbooksConnector(BaseConnector):
    name = "quickbooks"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement quickbooks pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement quickbooks push")
