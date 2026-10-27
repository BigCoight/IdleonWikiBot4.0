"""Helpers the wiki-subject tests share."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version


def page_of(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    """The JSON a subject's page builder writes for a build, parsed."""
    page: dict[str, Any] = json.loads(builder(Source.for_version(version), version.version).text)
    return page
