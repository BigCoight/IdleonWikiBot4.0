"""``python -m idleonwikibot`` -- the entry point, with no install step behind it.

``-m`` puts the working directory on ``sys.path``, so running this from a fresh
clone needs no editable install, no build backend and no path shim. That is the
whole reason the code lives in one package at the repository root rather than
under ``src/`` (decision 102).
"""

from __future__ import annotations

from idleonwikibot.core.cli import main

raise SystemExit(main())
