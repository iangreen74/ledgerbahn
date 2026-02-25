"""plaid connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class PlaidConnector(BaseConnector):
    name = "plaid"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement plaid pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement plaid push")
