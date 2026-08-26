"""``python -m cli`` -- what makes the package callable without an install step."""

from __future__ import annotations

from cli import main

raise SystemExit(main())
