"""A build's changelog page moved between whole and split, and the pages refused before a send that would not render.

The build's page is created once (``Ownership.CREATED``): an editor may add notes
around its module call. Its one call still follows the drawing, whole
(:func:`titles.page_text`) or split by area (:func:`titles.split_text`), because the
whole call of a split build overruns the wiki's include and Lua limits and renders
blank. So that call alone is moved, and the rest of the page kept.
"""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.wiki import changes, upload
from idleonwikibot.core.wiki.changelog_page.titles import (
    MODULE,
    data_title,
    former_name,
    page_text,
    split_text,
)
from idleonwikibot.core.wiki.client import INCLUDE_CAP, Wiki


def ownership(title: str, label: str) -> upload.Ownership:
    """How much of a changelog tree's page this project claims: the build's page is
    created once, a JSON page is data, the rest owned."""
    if title == changes.hub_title(label):
        return upload.Ownership.CREATED
    if title == data_title(label) or title.endswith(".json"):
        return upload.Ownership.DATA
    return upload.Ownership.OWNED


def switched(current: str, label: str, text: str) -> str | None:
    """``current`` with its whole or split call replaced by ``text``'s, everything else
    kept; None where it holds neither call once, or already ``text``'s. A page moved
    to its build's name still holds the call under the build's former one."""
    wanted = text.strip()
    calls = [page_text(label), split_text(label)]
    if was := former_name(label):
        calls += [page_text(was), split_text(was)]
    for other in (one.strip() for one in calls):
        if other != wanted and current.count(other) == 1 and wanted not in current:
            return current.replace(other, wanted)
    return None


def switch_plan(title: str, text: str, current: str | None, label: str) -> upload.Plan | None:
    """An edit moving the build's page between whole and split, where it is this
    project's page and holds the other call; None otherwise."""
    if current is None or title != changes.hub_title(label) or not upload.is_ours(current):
        return None
    moved = switched(current, label, text)
    if moved is None:
        return None
    return upload.Plan(title, upload.Action.EDIT, delta=len(moved) - len(current), text=moved, current=current)


def oversized(wiki: Wiki, label: str, pages: Sequence[tuple[str, str]]) -> list[str]:
    """Each page drawing the build's data that would render past the include cap or
    with a Lua error, with the data page being sent in place of the live one.
    Saves nothing; empty where the data page is not among ``pages``."""
    data = dict(pages).get(data_title(label))
    if data is None:
        return []
    call = f"#invoke:{MODULE}|build|"
    refused: list[str] = []
    for title, text in pages:
        if call not in text:
            continue
        size = wiki.include_size(title, text, data_title(label), data, "json")
        html = wiki.rendered_with(title, text, data_title(label), data, "json")
        failed = "scribunto-error" in html
        # The parser stops expanding at the cap, so an overrun reads as exactly the cap or as a template left out.
        if size >= INCLUDE_CAP or "template omitted" in html or failed:
            said = f"{size:,} bytes post-expand" + (", with a Lua error" if failed else "")
            refused.append(f"{title}: {said}")
    return refused
