"""A changelog page's row limit counts only rows that show a change."""

from __future__ import annotations

from idleonwikibot.core.diff.changelog.data_pages import data_pages
from idleonwikibot.core.diff.data import diff_keyed
from idleonwikibot.models._core.exported_data import ExportedRow

ITEMS = "Items/ItemRepo"


def _item(key: str, slab: int, misc: str = "") -> ExportedRow:
    return {"internalName": key, "displayName": key, "slabOrder": slab, "specific": {"misc1": misc}}


def _renumbered(count: int) -> tuple[dict[str, dict[str, ExportedRow]], dict[str, dict[str, ExportedRow]]]:
    """`count` items moved only in the hidden Picture Book position, then one whose stat text changed."""
    keys = [f"Item{i:04}" for i in range(count)]
    old: dict[str, ExportedRow] = {key: _item(key, i) for i, key in enumerate(keys)}
    new: dict[str, ExportedRow] = {key: _item(key, i + 1) for i, key in enumerate(keys)}
    old["Wreath"], new["Wreath"] = _item("Wreath", 0, "100% Total Damage"), _item("Wreath", 0, "100% Damage Bonus")
    return {ITEMS: old}, {ITEMS: new}


def test_rows_changed_only_in_hidden_fields_never_push_a_change_past_the_limit() -> None:
    page = data_pages(diff_keyed(*_renumbered(5)), limit=3)[0]
    assert [row.key for row in page.rows] == ["Wreath"]
    assert page.more == 0
    assert page.changed == 1


def test_a_page_drawn_without_a_limit_lists_every_row() -> None:
    old, new = _renumbered(0)
    for i in range(5):
        key = f"Stat{i}"
        old[ITEMS][key], new[ITEMS][key] = _item(key, 0, "1% Money"), _item(key, 0, "2% Money")
    page = data_pages(diff_keyed(old, new), limit=None)[0]
    assert len(page.rows) == 6
    assert page.more == 0
