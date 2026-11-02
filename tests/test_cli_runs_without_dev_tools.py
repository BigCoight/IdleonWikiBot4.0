"""The commands load where only the runtime is installed.

The scheduled workflows install `requirements.txt` alone; a command module that imports a
development tool at its top (pytest, ruff, mypy) stops every command there, since the CLI
loads them all. A tool a command runs is run as its own process.
"""

from __future__ import annotations

import subprocess
import sys

import pytest

from idleonwikibot.paths import REPO_ROOT

pytestmark = pytest.mark.guard

#: Installed by `requirements-dev.txt` only.
DEV_TOOLS = ("pytest", "_pytest", "ruff", "mypy", "xdist")

LOAD = f"""
import builtins
real = builtins.__import__
def refuse(name, *args, **kwargs):
    if name.split(".")[0] in {DEV_TOOLS!r}:
        raise ModuleNotFoundError(name + " is a development tool")
    return real(name, *args, **kwargs)
builtins.__import__ = refuse
import idleonwikibot.core.cli
"""


@pytest.mark.scan
def test_the_cli_loads_without_the_development_tools() -> None:
    done = subprocess.run([sys.executable, "-c", LOAD], cwd=REPO_ROOT, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr[-2000:]
