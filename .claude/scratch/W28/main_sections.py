"""A pytest plugin: this worktree's tests read the main checkout's generated sections.

A worktree holds no `generated/`, so every test that names a build skips there.
Loaded before the conftest (`-p main_sections`), this points the sections root
at the main checkout's, so those tests run on the build they name. Reads only.

    PYTHONPATH=.;.claude/scratch/W28 python -m pytest -p main_sections -q <files>
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot import paths

paths.SECTIONS_ROOT = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
