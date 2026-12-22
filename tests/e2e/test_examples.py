"""End-to-end gate. Runs every examples/NAME.olde through `python -m olde` and compares:
   stdout  with NAME.out   (required)
   stderr  with NAME.err   (optional; exact text, whitespace-trimmed)
   exit    with NAME.code  (optional; default 0)
   stdin   from NAME.in    (optional)

Skipped until the Lexer owner creates olde/__main__.py, so main stays green from day one.
"""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
EXAMPLES = sorted((ROOT / "examples").glob("*.olde"))


def _read(path: Path, default: str = "") -> str:
    return path.read_text(encoding="utf-8") if path.exists() else default


@pytest.mark.parametrize("program", EXAMPLES, ids=[p.stem for p in EXAMPLES])
def test_example(program: Path):
    if not (ROOT / "olde" / "__main__.py").exists():
        pytest.skip("olde/__main__.py does not exist yet (Lexer owner, Week 2)")
    result = subprocess.run(
        [sys.executable, "-m", "olde", str(program)],
        input=_read(program.with_suffix(".in")),
        capture_output=True, text=True, cwd=ROOT, timeout=20,
    )
    assert result.stdout == _read(program.with_suffix(".out"))
    assert result.stderr.strip() == _read(program.with_suffix(".err")).strip()
    assert result.returncode == int(_read(program.with_suffix(".code"), "0").strip() or 0)
