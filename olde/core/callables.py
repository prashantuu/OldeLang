"""Callable contract: the Interpreter calls anything that is an OldeCallable. SHARED FILE.

Runtime (Module 3) provides OldeFunction (user ordains) and NativeFunction (built-ins).
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class OldeCallable(ABC):
    @abstractmethod
    def arity(self) -> int:
        """Number of arguments this callable expects."""

    @abstractmethod
    def call(self, interpreter, arguments: list[Any]) -> Any:
        """Run with already-evaluated arguments; return an OldeLang value (None for naught)."""
