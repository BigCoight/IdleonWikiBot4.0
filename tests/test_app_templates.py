"""Every page template compiles, so no page answers a request by crashing."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.app import server

TEMPLATES = sorted((Path(server.__file__).parent / "templates").glob("*.html"))


@pytest.mark.parametrize("path", TEMPLATES, ids=[path.name for path in TEMPLATES])
def test_the_template_compiles(path: Path) -> None:
    server._env.get_template(path.name)
