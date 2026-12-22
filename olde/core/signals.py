"""Control-flow signals shared by Runtime (OldeFunction.call) and Interpreter (visit_return_stmt)."""
from __future__ import annotations

from typing import Any


class ReturnSignal(Exception):
    """Raised by `render`; caught by OldeFunction.call. Never shown to the user."""

    def __init__(self, value: Any = None):
        super().__init__()
        self.value = value
