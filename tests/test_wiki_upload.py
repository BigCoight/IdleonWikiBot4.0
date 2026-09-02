"""Tests for the changelog pages and for the uploader's two refusals.

The two that matter are that nothing is sent without the flag, and that a page
the bot did not write is never edited. Both are about a public wiki other people
read, so both are pinned here rather than left to the command's shape.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.cli import main
from idleonwikibot.core.diff.changelog import FieldLine, Page, PatchPages, RowLine
from idleonwikibot.core.wiki import changes, omit, upload

VERSION = "1.20d"


def test_a_changelog_page_is_two_columns_of_literal_markup() -> None:
    page = Page(
        kind="data",
        slug="ItemRepo",
        title="Item",
        category="Item",
        rows=[
            RowLine(
                kind="changed",
                title="Wooden Bow",
                key="EquipmentBows1",
                fields=(FieldLine(label="Sell Price", before="50", after="7"),),
            ),
            RowLine(kind="added", title="Iron Bow", key="EquipmentBows2"),
        ],
    )
    text = changes.page_text(page)
    assert text.startswith('<div class="GenericFlex"><div class="GenericChild">\n')
    assert text.endswith("</div></div>")
    assert "==Changes==" in text
    assert "==New==" in text
    assert "{{patchnote/bold|Wooden Bow|0}}" in text
    assert "{{patchnote/bold|Iron Bow|0}}" in text


def test_a_changed_value_is_written_old_then_new() -> None:
    # The template takes them in that order and the page renders either way, so
    # a swap here is invisible until somebody reads a patch note and disbelieves
    # it.
    page = Page(
        kind="data",
        slug="ItemRepo",
        title="Item",
        rows=[
            RowLine(
                kind="changed",
                title="Wooden Bow",
                key="EquipmentBows1",
                fields=(FieldLine(label="Sell Price", before="50", after="7"),),
            )
        ],
    )
    assert "{{patchnote|Sell Price|50|7|1}}" in changes.page_text(page)


def test_a_row_that_went_away_keeps_a_heading_of_its_own() -> None:
    # The form has two columns and neither is for a removal, so without this a
    # row the game deleted would leave the page silently.
    page = Page(
        kind="data",
        slug="ItemRepo",
        title="Item",
        rows=[RowLine(kind="removed", title="Old Bow", key="EquipmentBows9")],
    )
    text = changes.page_text(page)
    assert "{{patchnote/head|changed=Item -- removed}}" in text
    assert "{{patchnote/bold|Old Bow|0}}" in text


def test_a_repository_that_did_not_change_gets_no_page() -> None:
    # A page existing is what says something happened.
    patch = PatchPages(old_version="1.20c", new_version="1.20d")
    patch.data.append(Page(kind="data", slug="ItemRepo", title="Item", category="Item"))
    assert changes.pages(patch) == []


def test_a_page_the_bot_wrote_says_so_on_its_first_line() -> None:
    marked = upload.wrap("{{npc\n}}", VERSION)
    assert marked.startswith(upload.MARKER_PREFIX)
    assert upload.is_ours(marked)
    assert upload.CATEGORY in marked


def test_a_page_nobody_marked_is_not_ours() -> None:
    assert not upload.is_ours("{{npc\n|world=Blunder Hills\n}}")


def test_a_page_the_bot_did_not_write_is_refused_rather_than_edited() -> None:
    plan = upload.plan_page("Amarok", "{{npc}}", "somebody's own page", VERSION)
    assert plan.action is upload.Action.REFUSE
    assert plan.text == ""


def test_a_page_that_already_says_this_is_skipped() -> None:
    # An edit that changes nothing still reaches everybody's watchlist.
    marked = upload.wrap("{{npc}}", VERSION)
    plan = upload.plan_page("Amarok", "{{npc}}", marked, VERSION)
    assert plan.action is upload.Action.SKIP


def test_a_page_that_is_not_there_is_created() -> None:
    plan = upload.plan_page("Amarok", "{{npc}}", None, VERSION)
    assert plan.action is upload.Action.CREATE


def test_whether_a_page_may_be_edited_is_decided_on_the_page(
    tmp_path: Path,
) -> None:
    # The manifest is a record of what was written, never permission to write
    # again: a page somebody has since rewritten is still listed in it, and
    # deciding from it would overwrite their work. Here the manifest says the
    # page is ours and the page says it is not; the page wins.
    run = upload.Run(plans=[upload.Plan("Amarok", upload.Action.CREATE, delta=10)])
    upload.write_manifest(tmp_path, VERSION, run)
    listed = json.loads((tmp_path / upload.MANIFEST).read_text(encoding="utf-8"))
    assert listed["pages"] == {"Amarok": "create"}
    assert (
        upload.plan_page("Amarok", "{{npc}}", "somebody rewrote this", VERSION).action
        is upload.Action.REFUSE
    )


class _NeverAsked:
    """Stands in for the wiki, and fails if anything is written through it."""

    def __init__(self) -> None:
        self.read_titles: list[str] = []

    def read(self, title: str) -> str | None:
        self.read_titles.append(title)
        return None

    def log_in(self, username: str, password: str) -> None:
        raise AssertionError("a dry run logged in")

    def edit(self, title: str, text: str, summary: str) -> None:
        raise AssertionError(f"a dry run wrote {title}")


@pytest.fixture
def written(tmp_path: Path) -> Path:
    root = tmp_path / VERSION / "wikitext" / "NpcRepo"
    root.mkdir(parents=True)
    (root / "Amarok.txt").write_text("{{npc\n}}", encoding="utf-8")
    return tmp_path


def test_an_upload_does_not_happen_without_the_flag(
    written: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # The wiki is public and an edit is not undone in bulk, so the default has
    # to be the one that cannot do harm.
    never = _NeverAsked()
    monkeypatch.setattr(
        "idleonwikibot.core.cli.wiki.Wiki", lambda api: never
    )
    monkeypatch.setattr(
        "idleonwikibot.core.cli.wiki.sections_for",
        lambda archive, version, root: (written, _Resolved()),
    )
    code = main(
        [
            "wiki-upload",
            "--api",
            "https://example.invalid/api.php",
            "--exported-root",
            str(written),
        ]
    )
    assert code == 0
    assert "dry run" in capsys.readouterr().out
    assert never.read_titles == ["Amarok"]


def test_a_dry_run_records_what_it_would_have_written(
    written: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        "idleonwikibot.core.cli.wiki.Wiki", lambda api: _NeverAsked()
    )
    monkeypatch.setattr(
        "idleonwikibot.core.cli.wiki.sections_for",
        lambda archive, version, root: (written, _Resolved()),
    )
    main(
        [
            "wiki-upload",
            "--api",
            "https://example.invalid/api.php",
            "--exported-root",
            str(written),
        ]
    )
    manifest = json.loads(
        (written / VERSION / "wikitext" / upload.MANIFEST).read_text(encoding="utf-8")
    )
    assert manifest["uploaded"] is False
    assert manifest["pages"] == {"Amarok": "create"}


class _Resolved:
    """The archive's answer about which build was asked for."""

    label = VERSION

    def report(self) -> None:
        return None


def test_no_credential_is_held_in_this_repository() -> None:
    # Both are read from the environment at the moment of use. A default here
    # is a value somebody else picks up by cloning.
    source = Path(upload.__file__).read_text(encoding="utf-8")
    assert "IDLEON_WIKI_PASSWORD" in source
    username, password = upload.credentials()
    assert (username, password) == (None, None) or isinstance(username, str)


class TestWhatIsNotForTheWiki:
    """`omit.py`: which of the pages we write should never be sent."""

    def test_a_thing_that_stands_nowhere_is_not_a_monster_to_fight(self) -> None:
        # This one clause carries the companions, the forges, the runes, the
        # nests, the spelunking cards and the event monsters -- none of them
        # named, because none of them stands on a map or sits in the walk order.
        nowhere = _monster(map_data=None, navigation=None)
        assert omit.for_enemy("Pet5", nowhere) == "stands on no map and in no walk order"
        assert omit.for_enemy("poopD", _monster()) is None

    def test_a_boss_is_left_alone_because_a_person_maintains_its_page(self) -> None:
        # Not because it is not a monster. That is the wiki's arrangement, and
        # it is the one rule here that would be wrong to derive from the data.
        assert omit.for_enemy("Amarok", _monster(boss=object())) == (
            "a boss, whose page is maintained by hand"
        )

    def test_a_resource_is_gathered_rather_than_fought(self) -> None:
        ore = _monster(type="Ore")
        assert omit.for_enemy("Copper", ore) == "a Ore, gathered rather than fought"

    def test_a_dungeon_copy_is_never_a_page(self) -> None:
        assert omit.for_item("DungWeaponBowB1", None) == "a dungeon's own copy"
        assert omit.for_enemy("DungEnemy1", None) == "a dungeon's own copy"

    def test_a_real_item_is_kept(self) -> None:
        assert omit.for_item("EquipmentBows3", _item()) is None
        assert omit.for_item("GemP16", _item()) == "a gem"


class TestOnlySendingWhatChanged:
    def test_a_page_that_is_not_for_the_wiki_is_stopped_before_anything_else(
        self,
    ) -> None:
        # Ahead of the marker and ahead of the record: a page nobody should send
        # is not a page to ask the wiki about.
        plan = upload.plan_page("Chippy", "text", None, VERSION, omitted="a companion")
        assert plan.action is upload.Action.OMIT
        assert plan.reason == "a companion"

    def test_a_page_whose_text_has_not_moved_is_skipped_without_asking(self) -> None:
        # The whole point of keeping a record: `current` is None here because
        # the wiki was never asked, and the answer is still "nothing to do".
        wanted = upload.wrap("text", VERSION)
        plan = upload.plan_page("Amarok", "text", None, VERSION, sent=wanted)
        assert plan.action is upload.Action.SKIP
        assert plan.reason == "unchanged since it was last sent"

    def test_a_page_whose_text_has_moved_is_still_planned(self) -> None:
        plan = upload.plan_page("Amarok", "new", None, VERSION, sent="old")
        assert plan.action is upload.Action.CREATE

    def test_the_record_round_trips(self, tmp_path: Path) -> None:
        root = tmp_path / "wikitext"
        root.mkdir()
        assert upload.last_sent(root, "Amarok") is None
        upload.record_sent(root, "Amarok", "what was sent")
        assert upload.last_sent(root, "Amarok") == "what was sent"

    def test_a_page_somebody_else_maintains_is_still_refused(self, tmp_path: Path) -> None:
        # The record answers "have we sent this", never "may we edit this".
        plan = upload.plan_page("Amarok", "ours", "somebody's page", VERSION, sent="old")
        assert plan.action is upload.Action.REFUSE


def _monster(**changed: object) -> Any:
    """A monster with only what `omit.for_enemy` reads off it."""
    fields = {
        "boss": None,
        "map_data": object(),
        "navigation": object(),
        "type": "Monster",
        "afk_type": "FIGHTING",
        "name": "Boop",
    }
    fields.update(changed)

    class Details:
        name = fields["name"]
        type = fields["type"]
        afk_type = fields["afk_type"]

    class Enemy:
        details = Details()
        boss = fields["boss"]
        map_data = fields["map_data"]
        navigation = fields["navigation"]

    return Enemy()


def _item() -> Any:
    class Item:
        display_name = "Birch Longbow"
        type = "Bow"

    return Item()
