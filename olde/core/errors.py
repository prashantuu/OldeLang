"""Error contract: everybody raises or reports these. SHARED FILE.

Write messages WITHOUT a trailing full stop and WITHOUT the prefix; report() adds both
the voice prefix and the line:  "Alas! <message> (line N)."
"""
from __future__ import annotations


class OldeError(Exception):
    kind = "error"
    prefix = "Alas!"

    def __init__(self, message: str, line: int):
        super().__init__(message)
        self.message = message
        self.line = line

    def report(self) -> str:
        return f"{self.prefix} {self.message} (line {self.line})."


class LexError(OldeError):            # raised/reported by the scanner
    kind = "lex"
    prefix = "Hark!"


class ParseError(OldeError):          # raised/reported by the parser
    kind = "parse"
    prefix = "Forsooth!"


class OldeRuntimeError(OldeError):    # raised by runtime + interpreter
    kind = "runtime"
    prefix = "Alas!"


class ErrorCollector:
    """Passed into Scanner, Parser and Interpreter so each stage can report many errors."""

    def __init__(self) -> None:
        self.errors: list[OldeError] = []

    def report(self, error: OldeError) -> None:
        self.errors.append(error)

    @property
    def had_syntax_error(self) -> bool:      # lex or parse errors -> exit code 65
        return any(e.kind in ("lex", "parse") for e in self.errors)

    @property
    def had_runtime_error(self) -> bool:     # -> exit code 70
        return any(e.kind == "runtime" for e in self.errors)

    def clear(self) -> None:                 # the REPL calls this between lines
        self.errors.clear()
