"""email_reports connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class Email_reportsConnector(BaseConnector):
    name = "email_reports"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement email_reports pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement email_reports push")
