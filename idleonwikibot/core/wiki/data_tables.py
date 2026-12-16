"""Which Cargo tables a data page fills, followed through the wiki's own pages.

A data page is read by a module, the module calls store templates, and each
store template declares a table. **Derived, not typed**: the documented list of
data pages and the purge a run makes both follow that chain, so a list kept
beside it would be a second place to remember a subject's tables.
"""

from __future__ import annotations

import re

from idleonwikibot.core.wiki import handover

#: A store template a module calls. Matched by name alone rather than by
#: `{{Name`, because a module may build the call rather than write it out:
#: `Module:ItemExtras` keeps its seven in a table of blocks and concatenates
#: the braces on. A false match costs nothing -- every name is looked up among
#: the templates that actually declare a table, and anything else is dropped.
#: Not one named by `note=`: `{{TableNotes|note=ItemWrittenSourceStore}}` names the
#: template the page's note is written with, and is no call of it.
CALLS = re.compile(r"(?<!note=)\b(\w+Store)\b")

#: `#cargo_declare:_table=Companions` -- a store template declaring its table.
DECLARES = re.compile(r"#cargo_declare:\s*_table\s*=\s*(\w+)")


def tables_by_store() -> dict[str, str]:
    """Which table each store template declares."""
    found: dict[str, str] = {}
    for page in handover.read():
        if not page.title.startswith("Template:"):
            continue
        for table in DECLARES.findall(page.text):
            found[page.title.split(":", 1)[1]] = table
    return found


def filled_by_data_page() -> dict[str, set[str]]:
    """Which Cargo tables each data page fills, followed through its module.

    Only the modules kept in `wiki/` that call a store template appear; a
    subject whose module only draws fills nothing and is absent, and so is a
    module that reads no data page of its own (one whose stores the item pages
    fill, a call per source).
    """
    by_store = tables_by_store()
    found: dict[str, set[str]] = {}
    for page in handover.read():
        # A module's subpages -- its /doc, a JSON page -- are not the module.
        if not page.title.startswith("Module:") or "/" in page.title:
            continue
        stores = set(CALLS.findall(page.text))
        if not stores:
            continue
        subject = page.title.split(":", 1)[1]
        if not _reads_its_data_page(page.text, subject):
            continue
        found[f"Module:{subject}/data.json"] = {
            by_store[one] for one in stores if one in by_store
        }
    return found


def _reads_its_data_page(text: str, subject: str) -> bool:
    """Whether a module's source loads ``Module:<subject>/data.json``: by its title, or by the subject's name
    handed to ``Module:GameTable`` (``T.rows('Talent', ...)``)."""
    return f"{subject}/data.json" in text or re.search(rf"""T\.\w+\(\s*['"]{re.escape(subject)}['"]""", text) is not None
