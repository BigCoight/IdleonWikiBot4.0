"""Every expression typed: mypy with ``Any`` refused, held per file.

``strict`` lets ``Any`` in through inference and untyped libraries. These flags refuse it
wherever it appears; today's counts per file are ``tests/any_type_cases.toml`` and only fall,
and a file not listed holds none. The commit gate checks the staged files; the ``guards``
workflow checks the whole package (about 30 seconds).
"""

from __future__ import annotations

import re
import subprocess
import sys
from collections import Counter

from idleonwikibot.core.tools.checks import held_counts
from idleonwikibot.paths import REPO_ROOT

#: The flags beyond ``strict`` that refuse ``Any`` in every form.
FLAGS = ("--disallow-any-expr", "--disallow-any-explicit", "--disallow-any-decorated", "--disallow-any-unimported")
CASES = REPO_ROOT / "tests" / "any_type_cases.toml"
_ERROR = re.compile(r"^(?P<path>[^:]+\.py):\d+: error:.*\[(?P<code>[a-z-]+)\]$")


def counted(files: list[str]) -> Counter[tuple[str, str]]:
    """Each file's errors under the flags, by its path under the repository (forward slashes) and error code."""
    done = subprocess.run([sys.executable, "-m", "mypy", *FLAGS, "--no-error-summary", *files],
                          cwd=REPO_ROOT, capture_output=True, text=True)
    found: Counter[tuple[str, str]] = Counter()
    for line in done.stdout.splitlines():
        match = _ERROR.match(line)
        if match:
            found[(match["path"].replace("\\", "/"), match["code"])] += 1
    return found


def main() -> int:
    """Check the files named, or the whole package, against the list."""
    return held_counts.run(counted, CASES, "Any where a type belongs")


if __name__ == "__main__":
    raise SystemExit(main())
