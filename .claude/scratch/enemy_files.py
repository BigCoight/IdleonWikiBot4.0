"""Plan, and with --upload send, the pictures the enemy pages lack. Read the plan first.

    python .claude/scratch/enemy_files.py <args.json> [--upload]

`args.json` holds `files` (names wiki-files matches to one exported asset) and
`generated` (one manifest per sprite animation). wiki-files checks every file's
SHA-1 against the wiki, skips embargoed assets, and replaces nothing.
"""

from __future__ import annotations

import json
import subprocess
import sys

given = json.loads(open(sys.argv[1], encoding="utf-8").read())
command = [sys.executable, "-m", "idleonwikibot", "wiki-files", "--version", "1.22",
           "--exported-root", "generated/exported", "--file", *given["files"], "--generated", *given["generated"]]
if "--upload" in sys.argv:
    command.append("--upload")
raise SystemExit(subprocess.run(command, check=False).returncode)
