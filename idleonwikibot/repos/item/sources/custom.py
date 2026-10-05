"""Sources written down by hand, because the game does not say:
`overrides/tables/custom_sources.toml`.

Not a repository, and said so plainly: a reader tracing a wrong source has to
know whether to open a table or the file somebody wrote by hand, so every
source here carries the file's path as its ``origin``.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.item.item_source import ItemSource
from idleonwikibot.repos.overrides import load

if TYPE_CHECKING:
    from collections.abc import Callable

    from idleonwikibot.repos.item.sources import Found

#: What a hand-written source names as its origin.
CUSTOM_ORIGIN = "overrides/tables/custom_sources.toml"


def custom(problem: Callable[[str], None], found: Found) -> None:
    """Everything written down by hand, each under the kind its entry names.

    An entry's ``kind`` is the way the item is got -- a quest's reward, a drop,
    a bundle -- so the source reads like the game's own of that kind; without
    one, or with one that is no `SourceKind`, it is `SourceKind.Custom`, and
    the second is reported. An empty file is reported through ``problem``,
    never passed over: every source the game holds nowhere would be missing at
    once.
    """
    entries = load("custom_sources").get("source", [])
    if not entries:
        problem(
            "overrides/tables/custom_sources.toml holds no sources, so every event "
            "box, dungeon shop and contest prize is missing"
        )
    for entry in entries:
        try:
            kind = SourceKind(str(entry.get("kind", SourceKind.Custom)))
        except ValueError:
            problem(f"{CUSTOM_ORIGIN}: {entry['name']!r} names no source kind {entry['kind']!r}")
            kind = SourceKind.Custom
        for item in entry["items"]:
            found[str(item)].append(
                ItemSource(
                    kind=kind,
                    origin=CUSTOM_ORIGIN,
                    name=str(entry["name"]),
                    named_by=SourceNamedBy.Written,
                    page=str(entry.get("page", "")),
                )
            )
