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

from idleonwikibot.core import credentials_file
from idleonwikibot.core.cli import main
from idleonwikibot.core.cli.common import api_for
from idleonwikibot.core.diff.changelog.pages import (
    FieldLine,
    Page,
    PageNote,
    PatchPages,
    RowLine,
)
from idleonwikibot.core.diff.changelog.patch import build
from idleonwikibot.core.diff.data import ExportDiff, FieldChange, RepoDiff, RowChange
from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store.report import AT_THE_TIME, REDERIVED
from idleonwikibot.core.wiki import changes, client, handover, omit, trees, upload
from idleonwikibot.core.wiki.changelog_page.titles import DATA_FILE, data_title
from idleonwikibot.paths import main_checkout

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
        "idleonwikibot.core.cli.wiki_upload.Wiki", lambda api: never
    )
    monkeypatch.setattr(
        "idleonwikibot.core.cli.wiki_upload.sections_for",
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
        "idleonwikibot.core.cli.wiki_upload.Wiki", lambda api: _NeverAsked()
    )
    monkeypatch.setattr(
        "idleonwikibot.core.cli.wiki_upload.sections_for",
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
    root.mkdir(parents=True)
    (root / DATA_FILE).write_text(
        json.dumps({"old": "1.20b", "new": VERSION, "areas": []}), encoding="utf-8"
    )
    changes.write_pair(root, "1.20b", VERSION, "at the time")
    return tmp_path


def _changes_run(
    monkeypatch: pytest.MonkeyPatch, wiki: object, root: Path, *rest: str
) -> int:
    monkeypatch.setattr("idleonwikibot.core.cli.wiki_upload.Wiki", lambda api: wiki)
    monkeypatch.setattr("idleonwikibot.core.cli.wiki_upload.resolve", lambda archive, version: (None, _Resolved()))
    def fits(*_: object) -> list[str]:
        return []
    monkeypatch.setattr("idleonwikibot.core.cli.wiki_upload.hub.oversized", fits)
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
    """`--tree changes`: the build's data page, then the page drawing it."""

    def test_the_data_page_goes_before_the_page_drawing_it(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        never = _NeverAsked()
        assert _changes_run(monkeypatch, never, changelog_written) == 0
        assert never.read_titles == [
            f"Module:Changelog/{VERSION}/data.json",
            f"Changelog/{VERSION}",
        ]

    def test_only_takes_a_part_of_the_title(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        never = _NeverAsked()
        assert _changes_run(monkeypatch, never, changelog_written, "--only", "data.json") == 0
        assert never.read_titles == [f"Module:Changelog/{VERSION}/data.json"]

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
            "idleonwikibot.core.cli.wiki_upload.Wiki", lambda api: _NeverAsked()
        )
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_upload.sections_for",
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
        monkeypatch.setattr("idleonwikibot.core.cli.wiki_upload.Wiki", lambda api: wrote)
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_upload.sections_for",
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

        monkeypatch.setattr("idleonwikibot.core.cli.wiki_upload.Wiki", remember)
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_upload.sections_for",
            lambda archive, version, root: (written, _Resolved()),
        )
        code = main(["wiki-upload", "--exported-root", str(written)])
        assert code == 0
        assert asked == [client.DEFAULT_API]


class TestTheHubPage:
    """`Changelog/<version>` -- the page a version's changelog hangs under."""

    def test_it_is_one_module_call(self) -> None:
        # Everything it draws is in the build's data page, so the page itself
        # never needs an edit.
        assert changes.hub_text("1.23") == "{{#invoke:Changelog|build|1.23}}\n"
        assert changes.hub_title("1.23") == "Changelog/1.23"
        assert data_title("1.23") == "Module:Changelog/1.23/data.json"

    def test_it_is_written_once_and_never_edited(self) -> None:
        # A hub that exists says what this one would say. Editing it could only
        # ever undo an improvement somebody made to it.
        plan = upload.plan_page(
            "Changelog/1.19",
            changes.hub_text("1.19"),
            "something a person wrote",
            "1.19",
            ownership=upload.Ownership.CREATED,
        )
        assert plan.action is upload.Action.SKIP

    def test_a_hub_that_is_not_there_is_still_created(self) -> None:
        plan = upload.plan_page(
            "Changelog/1.19",
            changes.hub_text("1.19"),
            None,
            "1.19",
            ownership=upload.Ownership.CREATED,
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
        path = tmp_path / credentials_file.CREDENTIALS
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
        path = tmp_path / credentials_file.CREDENTIALS
        body = '\n'.join(['username = "Bot@upload"', 'password = "s"', ''])
        path.write_bytes(codecs.BOM_UTF8 + body.encode("utf-8"))
        path.chmod(0o600)
        assert upload.read_credentials(path) == ("Bot@upload", "s")

    def test_a_file_inside_a_git_tree_is_refused(self, tmp_path: Path) -> None:
        # One `git add -A` from being public, and a published password cannot be
        # unpublished.
        (tmp_path / "clone" / ".git").mkdir(parents=True)
        path = tmp_path / "clone" / credentials_file.CREDENTIALS
        path.write_text('username = "a"\npassword = "b"\n', encoding="utf-8")
        with pytest.raises(credentials_file.CredentialsProblem, match="git working tree"):
            upload.read_credentials(path)

    def test_a_file_that_is_not_there_is_named_rather_than_ignored(
        self, tmp_path: Path
    ) -> None:
        with pytest.raises(credentials_file.CredentialsProblem):
            upload.read_credentials(tmp_path / "absent.toml")

    def test_nothing_it_holds_reaches_the_message(self, tmp_path: Path) -> None:
        path = self._file(tmp_path, 'password = "hunter2\n')
        with pytest.raises(credentials_file.CredentialsProblem) as raised:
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
        # Beside the checkout, not in it: `check_safe` refuses a credentials
        # file anywhere under a `.git`, and the default has to be somewhere that
        # refusal does not fire. A worktree, even one inside the main checkout,
        # finds the same file beside the main checkout.
        main = main_checkout(Path(upload.__file__).parents[3])
        home = credentials_file.credentials_home()
        assert home.name == credentials_file.CREDENTIALS
        assert main not in home.parents and home.parent == main.parent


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
        whole = build(diff, None, "1.19", "1.20", value_limit=None)
        cut = build(diff, None, "1.19", "1.20")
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
            build(diff, None, "1.19", "1.20", value_limit=None).data[0]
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
            slug="SlabItemOrderRepo",
            title="Slab Item Sort",
            rows=[RowLine(kind="added", title="Fudd Hat", key="EquipmentHats141")],
            notes=(PageNote(text="**303 rows** changed only in `Order`.", rows=303),),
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
            slug="AlchemyBubbleRepo",
            title="Bubble",
            rows=[_moved("Swift Steppin", "B1")],
        )
        text = changes.page_text(page)
        assert "{{patchnote/head|changed=Bubble}}" in text

    def test_the_item_model_declares_its_type_as_the_kind(self) -> None:
        # The declaration is the whole mechanism, and a model losing it would
        # only show up as a page quietly ungrouping.
        style = style_for("SpecificItemRepo")
        assert style.kind_field == "Type"
        assert style.kind_of({"Type": "Pendant"}) == "Pendant"
        assert style.kind_of({"Type": None}) == ""


class TestWhichRepositoriesPublish:
    def test_a_repository_the_maintainer_excluded_gets_no_page(self) -> None:
        # `ItemSourceRepo` is carried whole by `ItemRepo.sources`, which publishes,
        # so its page says the same change twice. It was the other way round
        # until `ItemRepo` became the item page: an aggregator that publishes
        # is the carrier, and one that does not is a place rows go to die.
        patch = PatchPages(old_version="1.19b", new_version="1.20")
        for slug in ("ItemSourceRepo", "AlchemyBubbleRepo"):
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
        assert written == ["Item/AlchemyBubbleRepo"]

    def test_every_excluded_name_is_a_repository_that_exists(self) -> None:
        # A repository renamed in the tree and not in the file would start
        # publishing again in silence, which is the one way this list can rot.
        assert "AssetRepo" in changes.unpublished()


class TestWhatAPageIsCalled:
    """The published name is not the folder the file is filed under."""

    def test_a_page_name_splits_the_repository_on_its_capitals(self) -> None:
        assert changes.page_name("SlabItemOrderRepo") == "Slab Item Order"
        assert changes.page_name("EventShopUpgradeRepo") == "Event Shop Upgrade"
        assert changes.page_name("NpcRepo") == "Npc"

    def test_the_one_repository_the_wiki_calls_something_else_keeps_it(self) -> None:
        # `Changelog/1.19/Items` exists. Writing the derived `Specific Item`
        # would create a second page for a thing that already has one, and a
        # person undoes that by hand.
        assert changes.page_name("SpecificItemRepo") == "Items"

    def test_a_page_is_called_what_its_own_heading_calls_it(self) -> None:
        # A page addressed `Upgrade` opened with the words `Spelunking
        # Upgrade`, and the bare word is one of eleven repositories it could
        # have been. Six disagreed with themselves this way.
        for repository, heading in (
            ("SpelunkingUpgradeRepo", "Spelunking Upgrade"),
            ("SpelunkingChapterRepo", "Spelunking Chapter"),
            ("SpelunkingDiscoveryRepo", "Spelunking Discovery"),
            ("SpelunkingTunnelRepo", "Spelunking Tunnel"),
            ("ItemUsageRepo", "Item Usage"),
        ):
            assert changes.page_name(repository) == heading
            assert style_for(repository).title == heading

    def test_a_repository_this_build_no_longer_has_still_gets_a_name(self) -> None:
        # An archived export names repositories this build has moved past, and
        # a page under the derived name is better than a page under none.
        assert changes.page_name("SomethingGoneRepo") == "Something Gone"

    def test_a_page_is_addressed_under_its_version(self) -> None:
        assert changes.page_title("1.20", "AnvilProductionRepo") == "Changelog/1.20/Anvil Production"


def _one_field_changed(field: str, before: Json, after: Json) -> Any:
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


# ----------------------------------------------------------------------
# the two gates
# ----------------------------------------------------------------------


class TestAPageTheBotSetsUpAndHandsOver:
    """`Ownership.HANDED_OVER`: created once, never marked, edited only on ask.

    A store template is pasted so nobody has to paste it, and from that moment
    it belongs to whoever maintains the wiki. Both halves are load-bearing: the
    creating is what removes the manual step, and the not-editing is what makes
    it safe to have removed it.
    """

    def test_a_page_that_is_not_there_is_created(self) -> None:
        plan = upload.plan_page(
            "Template:TomeStore",
            "{{{1}}}",
            None,
            VERSION,
            ownership=upload.Ownership.HANDED_OVER,
        )
        assert plan.action is upload.Action.CREATE

    def test_what_is_created_carries_no_marker(self) -> None:
        # The marker promises that the next run replaces the page. There is no
        # next run for this one, so carrying it would tell a reader the
        # opposite of the truth -- and would invite a later run to rewrite
        # somebody's template because the guard said it was ours.
        plan = upload.plan_page(
            "Template:TomeStore",
            "{{{1}}}",
            None,
            VERSION,
            ownership=upload.Ownership.HANDED_OVER,
        )
        assert plan.text == "{{{1}}}"
        assert upload.MARKER_PREFIX not in plan.text
        assert not upload.is_ours(plan.text)

    def test_a_page_that_is_already_there_is_left_alone(self) -> None:
        plan = upload.plan_page(
            "Template:TomeStore",
            "what we would write",
            "what somebody has since improved",
            VERSION,
            ownership=upload.Ownership.HANDED_OVER,
        )
        assert plan.action is upload.Action.SKIP
        assert "only ever created" in plan.reason

    def test_overwrite_rewrites_it_and_still_writes_no_marker(self) -> None:
        # For iterating on a template still being designed. The page keeps
        # having no marker, because asking to rewrite it once does not make the
        # bot its owner.
        plan = upload.plan_page(
            "Template:TomeStore",
            "the corrected template",
            "the first draft",
            VERSION,
            ownership=upload.Ownership.HANDED_OVER,
            overwrite=True,
        )
        assert plan.action is upload.Action.EDIT
        assert plan.text == "the corrected template"
        assert not upload.is_ours(plan.text)

    def test_overwriting_a_handed_over_page_is_not_adopting_one(self) -> None:
        # A handed-over page never carries the marker, so deciding `adopted` on
        # the marker alone would report every template the bot set up as
        # somebody's page taken over -- in the one sentence the confirmation
        # prints to be believed.
        plan = upload.plan_page(
            "Template:TomeStore",
            "new",
            "old",
            VERSION,
            ownership=upload.Ownership.HANDED_OVER,
            overwrite=True,
        )
        assert plan.adopted is False

    def test_the_marker_guard_still_refuses_an_owned_page(self) -> None:
        # The gate is a narrower action beside the guard, never a loosening of
        # it. An ordinary page the bot did not write is refused exactly as
        # before.
        plan = upload.plan_page("Amarok", "new", "somebody's own page", VERSION)
        assert plan.action is upload.Action.REFUSE

    def test_an_owned_page_is_still_marked_and_still_rewritten(self) -> None:
        plan = upload.plan_page(
            "Module:Tome/data.json", "rows", upload.wrap("older rows", VERSION), VERSION
        )
        assert plan.action is upload.Action.EDIT
        assert upload.is_ours(plan.text)


class TestTheFolderOfPagesWrittenOnce:
    """`wiki/` and the manifest naming each file's page."""

    def test_every_file_has_a_title_and_every_title_a_file(self) -> None:
        # The manifest and the folder drift the moment one is edited without
        # the other, and a file with no title is a page that silently never
        # gets published.
        pages = handover.read()
        assert len(pages) == len(
            [
                one
                for one in handover.FOLDER.iterdir()
                if one.name not in handover.NOT_A_PAGE
            ]
        )

    def test_no_page_here_is_an_article(self) -> None:
        # This is what bounds `--overwrite`. A handed-over page carries no
        # marker, so the marker guard cannot be what stops an article being
        # rewritten from this folder; the namespace is.
        for page in handover.read():
            assert page.title.startswith(handover.NAMESPACES), page.title

    def test_a_lua_module_is_created_under_scribunto(self) -> None:
        # The wiki validates against the model, so a module with a syntax error
        # is refused rather than published broken.
        models = {one.filename: one.content_model for one in handover.read()}
        assert models["Module_Tome.lua"] == "Scribunto"
        assert models["Template_TomeStore.wiki"] == ""
        # TemplateStyles loads only a stylesheet saved under its own model.
        assert models["Template_CurrencyIcon_styles.css"] == "sanitized-css"

    def test_a_file_nobody_gave_a_title_stops_the_run(self, tmp_path: Path) -> None:
        (tmp_path / "_pages.json").write_text("[]", encoding="utf-8")
        (tmp_path / "Template_New.wiki").write_text("{{{1}}}", encoding="utf-8")
        with pytest.raises(handover.NotHandedOver, match="no title"):
            handover.read(tmp_path)

    def test_a_title_in_the_article_namespace_is_refused(self, tmp_path: Path) -> None:
        # The failure this check exists for: an article named here, then
        # `--overwrite`, and 69 KB of somebody's prose replaced by a template.
        (tmp_path / "_pages.json").write_text(
            json.dumps([{"file": "Spelunking.wiki", "title": "Spelunking"}]),
            encoding="utf-8",
        )
        (tmp_path / "Spelunking.wiki").write_text("{{Table}}", encoding="utf-8")
        with pytest.raises(handover.NotHandedOver, match="not in Template:"):
            handover.read(tmp_path)

    def test_a_help_page_is_handed_over(self, tmp_path: Path) -> None:
        # The reference pages for editors are written once and are theirs
        # after; they are not articles, so the folder may hold them.
        (tmp_path / "_pages.json").write_text(
            json.dumps([{"file": "Help_Bot_Data.wiki", "title": "Help:Bot Data"}]),
            encoding="utf-8",
        )
        (tmp_path / "Help_Bot_Data.wiki").write_text("Text.", encoding="utf-8")
        assert [one.title for one in handover.read(tmp_path)] == ["Help:Bot Data"]

    def test_a_subject_is_matched_on_its_title(self) -> None:
        titles = [one.title for one in handover.for_subject("tome")]
        assert "Template:TomeTable/row" in titles
        assert "Template:CompanionStore" not in titles


class TestEditingOneArticleOnce:
    """`wiki-edit-once`: one page, named, diffed, and claiming nothing."""

    def test_it_will_not_take_a_list_of_pages(self) -> None:
        # The whole safety of this command is that somebody typed out the one
        # page they meant and read the diff. A way to pass fifty is the
        # accident it exists to avoid, so passing two must not quietly mean the
        # second one.
        with pytest.raises(SystemExit):
            main(
                [
                    "wiki-edit-once",
                    "--page",
                    "Spelunking",
                    "The Caverns",
                    "--file",
                    "x.wiki",
                ]
            )

    def test_it_refuses_a_page_that_is_not_there(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # It edits an article somebody wrote. Creating one from here would be a
        # different act with none of the same reasoning behind it.
        source = tmp_path / "new.wiki"
        source.write_text("{{SpelunkingTable}}", encoding="utf-8")
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_edit_once.Wiki", lambda api: _NeverAsked()
        )
        code = main(
            ["wiki-edit-once", "--page", "Nowhere", "--file", str(source)]
        )
        assert code == 2

    def test_it_refuses_a_page_the_bot_already_owns(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # A marked page is rewritten every run, so a one-off edit to one would
        # be undone by the next and is a mistake about which command to use.
        source = tmp_path / "new.wiki"
        source.write_text("{{SpelunkingTable}}", encoding="utf-8")
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_edit_once.Wiki",
            lambda api: _Holding(upload.wrap("generated rows", VERSION)),
        )
        code = main(["wiki-edit-once", "--page", "Module:Tome", "--file", str(source)])
        assert code == 2

    def test_it_refuses_to_blank_a_page(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        source = tmp_path / "empty.wiki"
        source.write_text("   \n", encoding="utf-8")
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_edit_once.Wiki",
            lambda api: _Holding("an article"),
        )
        code = main(["wiki-edit-once", "--page", "Spelunking", "--file", str(source)])
        assert code == 2

    def test_nothing_is_sent_without_the_flag_and_the_diff_is_shown(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        source = tmp_path / "new.wiki"
        source.write_text("Prose stays.\n{{SpelunkingTable}}\n", encoding="utf-8")
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_edit_once.Wiki",
            lambda api: _Holding("Prose stays.\n{| class=\"wikitable\"\n|}\n"),
        )
        code = main(["wiki-edit-once", "--page", "Spelunking", "--file", str(source)])
        said = capsys.readouterr().out
        assert code == 0
        assert "dry run" in said
        # The diff is the thing being decided, so it is printed before the ask
        # rather than summarised.
        assert '-{| class="wikitable"' in said
        assert "+{{SpelunkingTable}}" in said


class _Holding:
    """Stands in for a wiki that has one page, and refuses to be written to."""

    def __init__(self, text: str) -> None:
        self.text = text

    def read(self, title: str) -> str | None:
        return self.text

    def log_in(self, username: str, password: str) -> None:
        raise AssertionError("a dry run logged in")

    def edit(self, title: str, text: str, summary: str) -> None:
        raise AssertionError(f"a dry run wrote {title}")


# ----------------------------------------------------------------------
# a run owns its output directory


class TestAClearedTree:
    """A comparison's output is what that comparison produced, and nothing else.

    The tree is named for the newer build alone, so every comparison ending at
    a version writes into the same directory whatever it compared or how. A
    page the last run wrote is overwritten only when this run happens to write
    the same one, and `wiki-upload` reads the directory by listing it.
    """

    def test_pages_an_earlier_comparison_left_are_taken(self, tmp_path: Path) -> None:
        root = trees.folder_of(tmp_path / VERSION, trees.Tree.CHANGES)
        (root / "Worlds" / "2").mkdir(parents=True)
        (root / "Worlds" / "2" / "AlchemyBubbleRepo.txt").write_text("b", encoding="utf-8")
        (root / "Cards").mkdir(parents=True)
        (root / "Cards" / "CardRepo.txt").write_text("c", encoding="utf-8")

        taken = changes.empty(root)

        assert taken == ["Cards/CardRepo", "Worlds/2/AlchemyBubbleRepo"]
        assert list(root.rglob("*.txt")) == []

    def test_the_directories_they_sat_in_go_with_them(self, tmp_path: Path) -> None:
        # A category left standing and empty says a page is filed under it.
        root = trees.folder_of(tmp_path / VERSION, trees.Tree.CHANGES)
        (root / "Worlds" / "7").mkdir(parents=True)
        (root / "Worlds" / "7" / "SpelunkingUpgradeRepo.txt").write_text("u", encoding="utf-8")

        changes.empty(root)

        assert not (root / "Worlds").exists()

    def test_the_records_are_kept(self, tmp_path: Path) -> None:
        # `_pair.json` the caller rewrites immediately; `_uploaded.json` is what
        # was last published, and nothing regenerates it.
        root = trees.folder_of(tmp_path / VERSION, trees.Tree.CHANGES)
        root.mkdir(parents=True, exist_ok=True)
        changes.write_pair(root, "1.20d", VERSION, REDERIVED)
        (root / "_uploaded.json").write_text("{}", encoding="utf-8")

        changes.empty(root)

        assert (root / changes.PAIR).is_file()
        assert (root / "_uploaded.json").is_file()

    def test_a_tree_that_is_not_there_is_not_an_error(self, tmp_path: Path) -> None:
        assert changes.empty(tmp_path / "nothing here") == []


class TestADataPage:
    """A ``data.json`` page carries no marker and is compared by its value."""

    def test_it_is_sent_unmarked(self) -> None:
        plan = upload.plan_page("Module:X/data.json", '{"a": 1}', None, "1.23", ownership=upload.Ownership.DATA)
        assert plan.action is upload.Action.CREATE
        assert plan.text == '{"a": 1}'

    def test_the_same_value_laid_out_again_is_not_an_edit(self) -> None:
        # The wiki re-lays out JSON on save: tabs, and no space after a colon.
        relaid = '{' + chr(10) + chr(9) + '"a":[1,2]' + chr(10) + '}'
        plan = upload.plan_page("Module:X/data.json", '{"a": [1, 2]}', relaid, "1.23", ownership=upload.Ownership.DATA)
        assert plan.action is upload.Action.SKIP

    def test_a_new_value_is_an_edit_without_a_marker(self) -> None:
        plan = upload.plan_page("Module:X/data.json", '{"a": 2}', '{"a": 1}', "1.23", ownership=upload.Ownership.DATA)
        assert plan.action is upload.Action.EDIT


class TestAnAtTheTimeTreeIsNotPublished:
    """Compared at-the-time, the two builds' artefacts were written by code
    months apart, so every model this project changed in between reads as
    something the game did. On 1.20d -> 1.21 that is eleven whole pages.
    """

    def test_the_upload_refuses_it(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        root = trees.folder_of(changelog_written / VERSION, trees.Tree.CHANGES)
        changes.write_pair(root, "1.20d", VERSION, AT_THE_TIME)
        wrote = _Wrote()

        code = _changes_run(monkeypatch, wrote, changelog_written)

        # 2, the code `fail` gives every command: the arguments parsed and what
        # they named is not fit to send.
        assert code == 2
        assert wrote.edits == []

    def test_a_re_derived_tree_is_published(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The gate is about the one mode, not about recording a mode at all.
        root = trees.folder_of(changelog_written / VERSION, trees.Tree.CHANGES)
        changes.write_pair(root, "1.20d", VERSION, REDERIVED)
        wrote = _Wrote()

        assert _changes_run(monkeypatch, wrote, changelog_written) == 0

    def test_a_tree_recording_nothing_is_left_to_the_person(
        self, changelog_written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # A tree written before the record existed is a real case, and refusing
        # it would refuse something that may be perfectly good. Not knowing is a
        # different thing from knowing it is wrong.
        root = trees.folder_of(changelog_written / VERSION, trees.Tree.CHANGES)
        (root / changes.PAIR).unlink()
        wrote = _Wrote()

        assert _changes_run(monkeypatch, wrote, changelog_written) == 0


def test_a_page_in_a_namespace_has_a_record_a_windows_path_can_hold(tmp_path: Path) -> None:
    root = tmp_path / "wikitext"
    upload.record_sent(root, "Module:Changelog/1.23/data.json", "{}")
    assert upload.last_sent(root, "Module:Changelog/1.23/data.json") == "{}"
    assert (tmp_path / upload.SENT / "Module_Changelog" / "1.23" / "data.json.txt").is_file()
