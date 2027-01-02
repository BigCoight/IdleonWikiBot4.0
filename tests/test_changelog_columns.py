"""What a changed row draws of its columns: none a reader cannot follow, and none another table says."""

from __future__ import annotations

import re
from collections.abc import Iterator

from idleonwikibot.core.diff.changelog.pages import FieldLine
from idleonwikibot.core.diff.presentation.model_style import styles
from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.changelog_page.cells import Cells
from idleonwikibot.core.wiki.changelog_page.marking import gameplay, marking
from idleonwikibot.core.wiki.changelog_page.restated import without_restated
from idleonwikibot.core.wiki.changelog_page.rows import real_name
from idleonwikibot.core.wiki.history.shapes import Entry, objects
from idleonwikibot.models.overrides.layout.changelog_systems import ChangelogSystemsFile
from idleonwikibot.repos._core.overrides.files import override_file

#: A label that says where a thing is kept or drawn, not what it is.
RAW = re.compile(r"(?i)(?:^|\s)(?:index|frame|hue|sprite|node|filler|placeholder|unused|unread|offset|[xy])$")


def _drawn(repository: str, style: RowStyle) -> Iterator[str]:
    """The labels a repository's rows draw, at every depth."""
    for key in style.order:
        label = style.labels.get(key, key)
        if key in style.hidden or marking().hides(repository, label):
            continue
        yield label
        if key in style.nested:
            yield from _drawn(repository, style.nested[key])


def test_no_published_table_draws_a_raw_column() -> None:
    known = styles()
    raw = {f"{name}: {label}" for name in gameplay() if name in known for label in _drawn(name, known[name])
           if RAW.search(label) and not re.match(r"(?:Qty|Exp|Shiny) x$", label)}
    assert not raw, "hide it (changelog_systems.toml), or give it a reader's label"


def test_every_table_a_row_is_left_to_is_published() -> None:
    rules = override_file(ChangelogSystemsFile).readable
    unknown = {f"{name}: {other}" for name, rule in rules.items() for other in rule.said_by if other not in gameplay()}
    assert not unknown


def _table(repository: str, *names: str) -> Entry:
    return {"repository": repository, "new": [{"name": name, "key": name, "fields": []} for name in names]}


def test_a_row_another_table_says_is_left_to_it() -> None:
    kept = without_restated([_table("TaskShopUpgradeRepo", "+{5 per level} Talent Points for", "Only here"),
                             _table("TaskShopListingRepo", "+x Talent Points for Tab 5")])
    assert [[row["name"] for row in objects(one.get("new"))] for one in kept] == [["Only here"], ["+x Talent Points for Tab 5"]]


def test_a_table_whose_other_is_not_drawn_keeps_its_rows() -> None:
    alone = [_table("TaskShopUpgradeRepo", "Something")]
    assert without_restated(alone) == alone


def test_a_place_counted_from_zero_is_named_from_one() -> None:
    row: Json = {"floor": 0}
    assert real_name("SneakingFloorRepo", "0", row, {}) == "Floor 1"


def test_an_item_no_build_names_is_not_drawn_by_its_id() -> None:
    line = FieldLine("Item", "--", "NoSuchItem19")
    assert Cells("GemShopListingRepo").side("NoSuchItem19", line, 1, {}) == ""
