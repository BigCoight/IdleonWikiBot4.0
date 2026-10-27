"""The hard items: the items a Pack Mule Crafter list is chosen without.

The list is the wiki's, kept by hand on ``Data:Pack Mule Hard Items``: one item's name to a line,
written ``* Name`` (a link, ``* [[Name]]``, reads the same). The bot reads the live page when it
generates the data and falls back to the copy under ``wiki/`` where the wiki cannot be reached; the
fallback is recorded as a problem, since a list built from it may be out of date.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path

from idleonwikibot.core.wiki.errors import WikiError
from idleonwikibot.paths import REPO_ROOT

PAGE = "Data:Pack Mule Hard Items"
LOCAL = REPO_ROOT / "wiki" / "Data_Pack_Mule_Hard_Items.wiki"

_LINE = re.compile(r"^\*\s*(?:\[\[([^\]|]+)(?:\|[^\]]*)?\]\]|([^\[\n]+?))\s*$")


def parse(text: str) -> frozenset[str]:
    """The item names a page lists, one to a ``*`` line."""
    names = set()
    for line in text.splitlines():
        found = _LINE.match(line.strip())
        if found:
            names.add((found.group(1) or found.group(2)).strip())
    return frozenset(names)


def read(fetch: Callable[[str], str | None], local: Path = LOCAL) -> tuple[frozenset[str], str | None]:
    """The hard items from the wiki through ``fetch`` (a title to its text), else from ``local``.

    Returns:
        The names, and a problem to record where the local copy had to be used.
    """
    try:
        text = fetch(PAGE)
    except (OSError, WikiError) as error:
        text, why = None, f"{PAGE} could not be read from the wiki ({error})"
    else:
        why = f"{PAGE} is not on the wiki"
    if text:
        return parse(text), None
    if local.is_file():
        return parse(local.read_text(encoding="utf8")), f"{why}; the copy under wiki/ was used"
    return frozenset(), f"{why}, and there is no copy under wiki/: no item is hard"
