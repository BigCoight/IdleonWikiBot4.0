"""Tests for the changelog pages and for the uploader's two refusals.

The two that matter are that nothing is sent without the flag, and that a page
the bot did not write is never edited. Both are about a public wiki other people
read, so both are pinned here rather than left to the command's shape.
"""

from __future__ import annotations

import codecs
import json
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.cli import main
from idleonwikibot.core.cli.common import api_for
from idleonwikibot.core.diff import changelog, presentation
from idleonwikibot.core.diff.changelog import FieldLine, Page, PatchPages, RowLine
from idleonwikibot.core.diff.data import ExportDiff, FieldChange, RepoDiff, RowChange
from idleonwikibot.core.wiki import changes, client, omit, trees, upload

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
    # `ItemRepo` declares `names_from = NameSource.ITEM`, so its rows are drawn
    # as the items they are: the heading carries the wiki's own item template
    # rather than a bare name.
    assert "{{patchnote/bold|{{ItemDisplay|Wooden Bow}}|0}}" in text
    assert "{{patchnote/bold|{{ItemDisplay|Iron Bow}}|0}}" in text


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
    assert "{{patchnote/bold|{{ItemDisplay|Old Bow}}|0}}" in text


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
    root = trees.folder_of(tmp_path / VERSION, trees.Tree.REPO) / "NpcRepo"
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
        (
            trees.folder_of(written / VERSION, trees.Tree.REPO)
            / upload.MANIFEST
        ).read_text(
            encoding="utf-8"
        )
    )
    assert manifest["uploaded"] is False
    assert manifest["pages"] == {"Amarok": "create"}


class _Resolved:
    """The archive's answer about which build was asked for."""

    label = VERSION

    def report(self) -> None:
        return None


def test_no_credential_is_held_in_this_repository(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Read at the moment of use, from somewhere outside the clone. A default
    # here is a value somebody else picks up by cloning.
    source = Path(upload.__file__).read_text(encoding="utf-8")
    assert "IDLEON_WIKI_PASSWORD" in source
    # The developer's own file is not this test's business to open, so the
    # search is pointed at an empty directory first.
    monkeypatch.delenv(upload.CREDENTIALS_VAR, raising=False)
    monkeypatch.delenv(upload.USER_VAR, raising=False)
    monkeypatch.delenv(upload.PASSWORD_VAR, raising=False)
    monkeypatch.setattr(upload, "credentials_home", lambda: tmp_path / "nothing.toml")
    assert upload.credentials() == (None, None)


class _Wrote:
    """Stands in for the wiki, and remembers what was put on it."""

    def __init__(self) -> None:
        self.logged_in: str = ""
        self.edits: list[str] = []

    def read(self, title: str) -> str | None:
        return None

    def log_in(self, username: str, password: str) -> None:
        self.logged_in = username

    def edit(self, title: str, text: str, summary: str) -> None:
        self.edits.append(title)


@pytest.fixture
def changelog_written(tmp_path: Path) -> Path:
    """A written changelog tree, as `wiki-changes` leaves one."""
    root = trees.folder_of(tmp_path / VERSION, trees.Tree.CHANGES)
    (root / "Enemies").mkdir(parents=True)
    (root / "Enemies" / "MonsterRepo.txt").write_text("m", encoding="utf-8")
    (root / "Item").mkdir(parents=True)
    (root / "Item" / "SpecificItemRepo.txt").write_text("i", encoding="utf-8")
    changes.write_pair(root, "1.20b", VERSION, "at the time")
    return tmp_path


def _changes_run(
    monkeypatch: pytest.MonkeyPatch, wiki: object, root: Path, *rest: str
) -> int:
    monkeypatch.setattr("idleonwikibot.core.cli.wiki.Wiki", lambda api: wiki)
    monkeypatch.setattr(
        "idleonwikibot.core.cli.wiki.resolve",
        lambda archive, version: (None, _Resolved()),
    )
    return main(
        [
            "wiki-upload",
            "--tree",
            "changes",
            "--api",
            "https://example.invalid/api.php",
            "--exported-root",
            str(root),
            *rest,
        ]
    )


class TestUploadingTheChangelog:
    """`--tree changes`: the pages `wiki-changes` writes, and their hub."""

    def test_the_hub_goes_first_so_a_limited_run_still_creates_it(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        never = _NeverAsked()
        assert _changes_run(monkeypatch, never, changelog_written) == 0
        assert never.read_titles == [
            f"Changelog/{VERSION}",
            f"Changelog/{VERSION}/Monster",
            f"Changelog/{VERSION}/Items",
        ]

    def test_only_takes_the_page_the_wiki_shows(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # `Items` is the page. The file is `SpecificItemRepo.txt` and the
        # directory is `Item`, and neither is what a reader would ask for.
        never = _NeverAsked()
        assert _changes_run(monkeypatch, never, changelog_written, "--only", "Items") == 0
        assert never.read_titles == [
            f"Changelog/{VERSION}",
            f"Changelog/{VERSION}/Items",
        ]

    def test_only_also_takes_the_category(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        never = _NeverAsked()
        assert (
            _changes_run(monkeypatch, never, changelog_written, "--only", "Enemies") == 0
        )
        assert never.read_titles == [
            f"Changelog/{VERSION}",
            f"Changelog/{VERSION}/Monster",
        ]

    def test_a_tree_nothing_wrote_says_which_command_writes_it(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: Any
    ) -> None:
        assert _changes_run(monkeypatch, _NeverAsked(), tmp_path) == 2
        assert "wiki-changes" in capsys.readouterr().err


class TestTheConfirmation:
    """`--upload` says it is not a dry run; this asks whether that is still true."""

    def test_an_unanswered_question_is_a_no(
        self,
        written: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        # Cron, a pipe, a captured stdin. `_NeverAsked.edit` raises, so a run
        # that carried on regardless fails here rather than silently.
        def unanswerable(prompt: str = "") -> str:
            raise EOFError

        monkeypatch.setattr("builtins.input", unanswerable)
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki.Wiki", lambda api: _NeverAsked()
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
                "--upload",
            ]
        )
        assert code == 1
        assert "cancelled" in capsys.readouterr().out

    def test_it_says_which_pair_it_is_about_to_publish(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        asked: list[str] = []

        def answer_no(prompt: str = "") -> str:
            asked.append(prompt)
            return "n"

        monkeypatch.setattr("builtins.input", answer_no)
        wrote = _Wrote()
        code = _changes_run(monkeypatch, wrote, changelog_written, "--upload")
        assert code == 1
        assert wrote.edits == []
        assert asked == ["Confirm [y/N] "]

    def test_yes_given_on_the_command_line_is_not_asked_again(
        self,
        written: Path,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        def never(prompt: str = "") -> str:
            raise AssertionError("--yes still asked")

        wrote = _Wrote()
        monkeypatch.setattr("builtins.input", never)
        monkeypatch.setattr("idleonwikibot.core.cli.wiki.Wiki", lambda api: wrote)
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki.sections_for",
            lambda archive, version, root: (written, _Resolved()),
        )
        monkeypatch.setenv(upload.USER_VAR, "Bot@upload")
        monkeypatch.setenv(upload.PASSWORD_VAR, "not printed")
        code = main(
            [
                "wiki-upload",
                "--api",
                "https://example.invalid/api.php",
                "--exported-root",
                str(written),
                "--upload",
                "--yes",
            ]
        )
        assert code == 0
        assert wrote.logged_in == "Bot@upload"
        assert wrote.edits == ["Amarok"]


class TestWhichWikiARunTalksTo:
    """There is one, and no command needs to be told which."""

    def test_it_is_named_once_rather_than_at_every_invocation(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.delenv(client.API_VAR, raising=False)
        assert api_for(None) == client.DEFAULT_API
        assert client.DEFAULT_API.endswith("/api.php")

    def test_a_run_can_still_say_otherwise(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # A test wiki, a mirror, a local MediaWiki.
        monkeypatch.setenv(client.API_VAR, "https://env.invalid/api.php")
        assert api_for(None) == "https://env.invalid/api.php"
        assert api_for("https://said.invalid/api.php") == "https://said.invalid/api.php"

    def test_an_upload_needs_no_api_argument(
        self, written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        asked: list[str] = []
        monkeypatch.delenv(client.API_VAR, raising=False)

        def remember(api: str) -> _NeverAsked:
            asked.append(api)
            return _NeverAsked()

        monkeypatch.setattr("idleonwikibot.core.cli.wiki.Wiki", remember)
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki.sections_for",
            lambda archive, version, root: (written, _Resolved()),
        )
        code = main(["wiki-upload", "--exported-root", str(written)])
        assert code == 0
        assert asked == [client.DEFAULT_API]


class TestTheHubPage:
    """`Changelog/<version>` -- the page a version's changelog hangs under."""

    def test_it_is_one_template_call(self) -> None:
        # The live `Changelog/1.19` is exactly this. The template asks
        # `Special:PrefixIndex` for the version's subpages itself, so nothing
        # here enumerates them and a page written later needs no edit.
        assert changes.hub_text("1.19") == "{{Patchnote/display|1.19}}\n"
        assert changes.hub_title("1.19") == "Changelog/1.19"

    def test_it_is_written_once_and_never_edited(self) -> None:
        # A hub that exists says what this one would say. Editing it could only
        # ever undo an improvement somebody made to it.
        plan = upload.plan_page(
            "Changelog/1.19",
            changes.hub_text("1.19"),
            "something a person wrote",
            "1.19",
            create_only=True,
        )
        assert plan.action is upload.Action.SKIP

    def test_a_hub_that_is_not_there_is_still_created(self) -> None:
        plan = upload.plan_page(
            "Changelog/1.19", changes.hub_text("1.19"), None, "1.19", create_only=True
        )
        assert plan.action is upload.Action.CREATE


class TestWhichPairAPageIsOf:
    """A changelog page is titled with the newer build alone."""

    def test_the_tree_records_what_it_was_compared_against(
        self, tmp_path: Path
    ) -> None:
        changes.write_pair(tmp_path, "1.19", "1.20a", "at the time")
        assert changes.read_pair(tmp_path) == ("1.19", "1.20a")

    def test_a_tree_with_no_record_says_so_rather_than_guessing(
        self, tmp_path: Path
    ) -> None:
        # A confirmation naming the wrong build is worse than one naming only
        # the version it writes to.
        assert changes.read_pair(tmp_path) is None


class TestTakingOverAPageWeDidNotWrite:
    """`--adopt`: the refusal stands unless a run asks for it by name."""

    def test_it_is_refused_by_default(self) -> None:
        plan = upload.plan_page("Amarok", "new", "theirs", VERSION)
        assert plan.action is upload.Action.REFUSE

    def test_adopting_edits_it_and_records_that_it_did(self) -> None:
        plan = upload.plan_page("Amarok", "new", "theirs", VERSION, adopt=True)
        assert plan.action is upload.Action.EDIT
        assert plan.adopted is True

    def test_editing_our_own_page_is_not_adopting_it(self) -> None:
        ours = upload.wrap("old", VERSION)
        plan = upload.plan_page("Amarok", "new", ours, VERSION, adopt=True)
        assert plan.action is upload.Action.EDIT
        assert plan.adopted is False


class TestACredentialInAFile:
    """Read at the moment of use, from a file that is checked before it is opened."""

    def _file(self, tmp_path: Path, body: str) -> Path:
        path = tmp_path / upload.CREDENTIALS
        path.write_text(body, encoding="utf-8")
        path.chmod(0o600)
        return path

    def test_either_shape_of_the_file_reads(self, tmp_path: Path) -> None:
        flat = self._file(tmp_path, 'username = "Bot@upload"\npassword = "s"\n')
        assert upload.read_credentials(flat) == ("Bot@upload", "s")
        table = self._file(
            tmp_path, '[wiki]\nusername = "Bot@upload"\npassword = "s"\n'
        )
        assert upload.read_credentials(table) == ("Bot@upload", "s")

    def test_a_byte_order_mark_is_not_part_of_the_first_key(
        self, tmp_path: Path
    ) -> None:
        # Every Windows editor writes one, and so does
        # `Set-Content -Encoding utf8`. Read as plain UTF-8 the mark survives as
        # an invisible character on the front of `username`, and a file correct
        # in every visible way is refused as unparseable.
        path = tmp_path / upload.CREDENTIALS
        body = '\n'.join(['username = "Bot@upload"', 'password = "s"', ''])
        path.write_bytes(codecs.BOM_UTF8 + body.encode("utf-8"))
        path.chmod(0o600)
        assert upload.read_credentials(path) == ("Bot@upload", "s")

    def test_a_file_inside_a_git_tree_is_refused(self, tmp_path: Path) -> None:
        # One `git add -A` from being public, and a published password cannot be
        # unpublished.
        (tmp_path / "clone" / ".git").mkdir(parents=True)
        path = tmp_path / "clone" / upload.CREDENTIALS
        path.write_text('username = "a"\npassword = "b"\n', encoding="utf-8")
        with pytest.raises(upload.CredentialsProblem, match="git working tree"):
            upload.read_credentials(path)

    def test_a_file_that_is_not_there_is_named_rather_than_ignored(
        self, tmp_path: Path
    ) -> None:
        with pytest.raises(upload.CredentialsProblem):
            upload.read_credentials(tmp_path / "absent.toml")

    def test_nothing_it_holds_reaches_the_message(self, tmp_path: Path) -> None:
        path = self._file(tmp_path, 'password = "hunter2\n')
        with pytest.raises(upload.CredentialsProblem) as raised:
            upload.read_credentials(path)
        assert "hunter2" not in str(raised.value)

    def test_the_environment_still_wins(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # A machine with the variables set behaves as it did before the file
        # existed, so nothing in CI changes.
        path = self._file(tmp_path, 'username = "File"\npassword = "file"\n')
        monkeypatch.setenv(upload.CREDENTIALS_VAR, str(path))
        monkeypatch.setenv(upload.USER_VAR, "Env")
        monkeypatch.setenv(upload.PASSWORD_VAR, "env")
        assert upload.credentials() == ("Env", "env")

    def test_the_file_fills_whichever_half_the_environment_left_empty(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        path = self._file(tmp_path, 'username = "File"\npassword = "file"\n')
        monkeypatch.setenv(upload.CREDENTIALS_VAR, str(path))
        monkeypatch.setenv(upload.USER_VAR, "Env")
        monkeypatch.delenv(upload.PASSWORD_VAR, raising=False)
        assert upload.credentials() == ("Env", "file")

    def test_a_file_named_outright_wins(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # A run that says which file it means has said which account it means,
        # and a stale variable would edit the wiki as somebody else.
        path = self._file(tmp_path, 'username = "File"\npassword = "file"\n')
        monkeypatch.setenv(upload.USER_VAR, "Env")
        monkeypatch.setenv(upload.PASSWORD_VAR, "env")
        assert upload.credentials(path=path) == ("File", "file")

    def test_the_default_lives_outside_the_project(self) -> None:
        home = upload.credentials_home()
        assert home.name == upload.CREDENTIALS
        assert Path(upload.__file__).parents[3] not in home.parents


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

    def test_a_title_with_slashes_records_as_the_subpage_it_is(
        self, tmp_path: Path
    ) -> None:
        # `Changelog/1.20a/Items` is a subpage of a subpage, and the record
        # tree takes the shape the wiki has.
        root = trees.root_of(tmp_path / VERSION)
        upload.record_sent(root, f"Changelog/{VERSION}/Items", "sent")
        assert upload.last_sent(root, f"Changelog/{VERSION}/Items") == "sent"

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


class TestAPageIsNotAScreen:
    """What a changelog page must not carry, because somebody publishes it.

    Each of these was on a page this project wrote before it was fixed, so
    each is a live constraint rather than a precaution.
    """

    def test_no_value_on_a_page_is_ever_cut(self) -> None:
        # An elision published to a public wiki is a value that looks like a
        # value and is not one. The app cuts at 70 characters and is right to;
        # a page asks for the whole value instead.
        long = "A description the game ships that runs well past seventy characters "
        long += "and then keeps going for a while yet."
        diff = _one_field_changed("description", "short", long)
        whole = changelog.build(diff, None, "1.19", "1.20", value_limit=None)
        cut = changelog.build(diff, None, "1.19", "1.20")
        assert "…" not in changes.page_text(whole.data[0])
        assert long in changes.page_text(whole.data[0])
        assert "…" in changes.page_text(cut.data[0])

    def test_a_container_is_written_as_its_fields_and_never_as_json(self) -> None:
        # `{"item": "Coral5", "chance": 2e-09, "quantity": 1, "kind": "Item", "q…`
        # reached a page. A reader cannot use it and it is not even well formed.
        # `recipe` rather than `sources`: the item page hides its sources now,
        # and a test that has to un-hide a field to reach the rule is testing
        # the declaration instead of the rule.
        diff = _one_field_changed(
            "recipe",
            None,
            {"components": [{"item": "Coral5", "quantity": 2, "kind": "Item"}]},
        )
        text = changes.page_text(
            changelog.build(diff, None, "1.19", "1.20", value_limit=None).data[0]
        )
        assert '{"item"' not in text
        # The side a new value has nothing on is left blank rather than struck
        # through: the template crosses out whatever it is given, and `--` came
        # out as `==` on every line of every new row.
        assert "Coral5" in text

    def test_a_page_does_not_comment_on_rows_it_does_not_list(self) -> None:
        # The note stands in for rows the page left out, so on a page it is a
        # remark about something a reader cannot see. It reaches the terminal,
        # the markdown and the app, where those rows are shown.
        page = Page(
            kind="data",
            slug="SlabItemSortRepo",
            title="Slab Item Sort",
            rows=[RowLine(kind="added", title="Fudd Hat", key="EquipmentHats141")],
            notes=(changelog.PageNote(text="**303 rows** changed only in `Order`.", rows=303),),
        )
        text = changes.page_text(page)
        assert "303" not in text
        assert "changed only in" not in text


def _moved(title: str, key: str, group: str = "") -> RowLine:
    """A changed row with something to say, which is every real one.

    A changed row whose every field is hidden is not listed at all -- a heading
    with nothing under it says that something happened and refuses to say what.
    These fixtures are about which heading a row sits under, so they carry a
    change.
    """
    return RowLine(
        kind="changed",
        title=title,
        key=key,
        group=group,
        fields=(FieldLine(label="Sell price", before="50", after="7"),),
    )


class TestWhichRowsShareAHeading:
    """The reference groups changed rows by the kind of thing each one is."""

    def test_rows_are_grouped_by_the_kind_their_model_declares(self) -> None:
        # 3.0 put `Pendant`, `Card` and `Ore` over its item changelog rather
        # than one heading saying `Item` fifty times. The kind is a field of
        # the row, declared by the model as `Meta.kind`.
        page = Page(
            kind="data",
            slug="SpecificItemRepo",
            title="Specific Item",
            rows=[
                _moved("Amarok Pendant", "P1", "Pendant"),
                _moved("Green Mushroom Card", "C1", "Card"),
                _moved("Chaotic Pendant", "P2", "Pendant"),
            ],
        )
        text = changes.page_text(page)
        assert "{{patchnote/head|changed=Pendant}}" in text
        assert "{{patchnote/head|changed=Card}}" in text
        assert "{{patchnote/head|changed=Specific Item}}" not in text
        # Both pendants under the one heading, rather than a heading each.
        assert text.count("{{patchnote/head|changed=Pendant}}") == 1

    def test_a_repository_whose_model_declares_no_kind_keeps_one_heading(self) -> None:
        # Most repositories hold one sort of thing, and a heading per row is no
        # grouping at all -- it is the row's name said twice.
        page = Page(
            kind="data",
            slug="BubbleRepo",
            title="Bubble",
            rows=[_moved("Swift Steppin", "B1")],
        )
        text = changes.page_text(page)
        assert "{{patchnote/head|changed=Bubble}}" in text

    def test_the_item_model_declares_its_type_as_the_kind(self) -> None:
        # The declaration is the whole mechanism, and a model losing it would
        # only show up as a page quietly ungrouping.
        style = presentation.style_for("SpecificItemRepo")
        assert style.kind_field == "Type"
        assert style.kind_of({"Type": "Pendant"}) == "Pendant"
        assert style.kind_of({"Type": None}) == ""


class TestWhichRepositoriesPublish:
    def test_a_repository_the_maintainer_excluded_gets_no_page(self) -> None:
        # `SourceRepo` is carried whole by `ItemRepo.sources`, which publishes,
        # so its page says the same change twice. It was the other way round
        # until `ItemRepo` became the item page: an aggregator that publishes
        # is the carrier, and one that does not is a place rows go to die.
        patch = PatchPages(old_version="1.19b", new_version="1.20")
        for slug in ("SourceRepo", "BubbleRepo"):
            patch.data.append(
                Page(
                    kind="data",
                    slug=slug,
                    title=slug.removesuffix("Repo"),
                    category="Item",
                    rows=[RowLine(kind="added", title="A thing", key="K1")],
                )
            )
        written = [where for where, _ in changes.pages(patch)]
        assert written == ["Item/BubbleRepo"]

    def test_every_excluded_name_is_a_repository_that_exists(self) -> None:
        # A repository renamed in the tree and not in the file would start
        # publishing again in silence, which is the one way this list can rot.
        assert "AssetRepo" in changes.unpublished()


class TestWhatAPageIsCalled:
    """The published name is not the folder the file is filed under."""

    def test_a_page_name_splits_the_repository_on_its_capitals(self) -> None:
        assert changes.page_name("SlabItemSortRepo") == "Slab Item Sort"
        assert changes.page_name("EventShopRepo") == "Event Shop"
        assert changes.page_name("NpcRepo") == "Npc"

    def test_the_one_repository_the_wiki_calls_something_else_keeps_it(self) -> None:
        # `Changelog/1.19/Items` exists. Writing the derived `Specific Item`
        # would create a second page for a thing that already has one, and a
        # person undoes that by hand.
        assert changes.page_name("SpecificItemRepo") == "Items"

    def test_a_page_is_addressed_under_its_version(self) -> None:
        assert changes.page_title("1.20", "AnvilRepo") == "Changelog/1.20/Anvil"


def _one_field_changed(field: str, before: object, after: object) -> Any:
    """One repository, one row, one field that moved. Enough to render a page."""
    diff = ExportDiff(old_version="1.19", new_version="1.20")
    repo = RepoDiff(name="ItemRepo", category="Item")
    repo.order = ["K1"]
    repo.rows = {"K1": {"displayName": "A thing", field: after}}
    repo.changed = [
        RowChange(
            key="K1",
            fields=(FieldChange(field=field, before=before, after=after),),
        )
    ]
    diff.repos.append(repo)
    return diff
