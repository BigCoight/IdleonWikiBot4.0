"""What Pylance sees: basedpyright in strict mode (`[tool.basedpyright]`), held per file and per rule.

Strict pyright reports what mypy lets through: members, variables, arguments and lambdas of
unknown type, and private names used across modules. Today's errors per file and per rule are
``tests/pyright_cases.toml`` and only fall; one rule cannot pay for another, and a file not
listed holds none. The commit gate checks the staged files; the ``guards`` workflow checks the
whole package (about 45 seconds).
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from idleonwikibot.core.tools.checks import held_counts
from idleonwikibot.paths import REPO_ROOT

CASES = REPO_ROOT / "tests" / "pyright_cases.toml"


def counted(files: list[str]) -> Counter[tuple[str, str]]:
    """Each file's strict errors, by its path under the repository (forward slashes) and rule."""
    # The interpreter running the check is the one whose packages the code imports: a worktree has no `.venv` of its own.
    done = subprocess.run([sys.executable, "-m", "basedpyright", "--outputjson", "--pythonpath", sys.executable, *files],
                          cwd=REPO_ROOT, capture_output=True, text=True)
    report: dict[str, list[dict[str, str]]] = json.loads(done.stdout or "{}")
    found: Counter[tuple[str, str]] = Counter()
    for one in report.get("generalDiagnostics", []):
        if one.get("severity") == "error":
            path = Path(one["file"]).resolve().relative_to(REPO_ROOT).as_posix()
            found[(path, one.get("rule", "error"))] += 1
    return found


def main() -> int:
    """Check the files named, or the whole package, against the list."""
    return held_counts.run(counted, CASES, "Pylance would flag")


if __name__ == "__main__":
    raise SystemExit(main())
