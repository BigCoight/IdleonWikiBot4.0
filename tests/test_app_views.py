"""Building each page's data from an archive -- no server involved."""

from __future__ import annotations

import ast
import gzip
import io
import json
from pathlib import Path
from typing import Any
from unittest import mock

import pytest
from captures import full_asset, full_manifest

from idleonwikibot.core.app import page_cache
from idleonwikibot.core.app.views import asset_previews
from idleonwikibot.core.app.views import data as data_view
from idleonwikibot.core.app.views.asset_previews import _viewable
from idleonwikibot.core.app.views.changelog import (
    KIND_WORDS,
    ChangelogContext,
    changelog_context,
    colour_key,
    marked_rule_html,
)
from idleonwikibot.core.app.views.common import (
    AssetPreview,
    _section_destination,
    picker_versions,
    resolve_label,
)
from idleonwikibot.core.app.views.comparison import keep_comparison
from idleonwikibot.core.app.views.data import data_browser_context
from idleonwikibot.core.app.views.rederiving import NeedsRederiving, comparable
from idleonwikibot.core.app.views.review import _review_row
from idleonwikibot.core.app.views.rules import rule_browser_context
from idleonwikibot.core.app.views.versions import releases, version_choices
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.release import format_version, renderer_version
from idleonwikibot.core.store.versions import VersionLabel
from idleonwikibot.models._core.manifest import ExtractionManifest
from idleonwikibot.repos._core.places import key_of

# ----------------------------------------------------------------------
# fixtures: write straight to disk, the way `store.capture` would have
# ----------------------------------------------------------------------


def seed(
    tmp_path: Path,
    label: str,
    manifest: dict[str, Json] | None = None,
    assets: list[dict[str, Json]] | None = None,
    rules: dict[str, Any] | None = None,
    data: dict[str, Any] | None = None,
) -> Archive:
    archive = Archive(tmp_path / "archive")
    directory = archive.root / label
    directory.mkdir(parents=True, exist_ok=True)
    written = {
        Artefact.MANIFEST: None if manifest is None else full_manifest(manifest),
        Artefact.ASSETS: None if assets is None else [full_asset(one) for one in assets],
        Artefact.RULES: rules,
        Artefact.DATA: data,
    }
    for artefact, payload in written.items():
        if payload is not None:
            (directory / artefact.filename).write_text(json.dumps(payload), encoding="utf-8")
    archive.record(
        VersionEntry(
            directory=label,
            label=label,
            sha256=f"{label}-hash",
            captured="2026-08-25 00:00:00",
            # Stamped with what this code writes, so a capture here is one this
            # code made. Left unstamped, every comparison in this file would be
            # a pair the app has to re-derive before it can draw anything, and
            # these tests are about what a page shows rather than about that.
            # `test_the_app_never_draws_an_unlike_for_unlike_comparison` is the
            # one that is about it, and stamps its own.
            format_version=format_version(),
            renderer_version=renderer_version(),
            sections=len(ExtractionManifest.from_entry(full_manifest(manifest)).sections) if manifest else None,
            rules=len(rules) if rules is not None else None,
            repositories=len(data) if data is not None else None,
            assets=len(assets) if assets is not None else None,
        )
    )
    return archive


MANIFEST: dict[str, Json] = {
    "version": "1.19",
    "sections": [
        {"name": "TalentIconNames", "status": "extracted", "entries": 3},
        {"name": "Broken", "status": "failed", "entries": 0},
    ],
}


# ----------------------------------------------------------------------
# resolve_label
# ----------------------------------------------------------------------


def test_resolve_label_validates_an_explicit_label(tmp_path: Path) -> None:
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    assert resolve_label(archive, "1.19", Artefact.MANIFEST) == "1.19"


def test_resolve_label_rejects_an_unknown_label(tmp_path: Path) -> None:
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    with pytest.raises(KeyError):
        resolve_label(archive, "9.9", Artefact.MANIFEST)


def test_resolve_label_falls_back_to_the_latest_capture_holding_it(tmp_path: Path) -> None:
    # 1.18 holds no rules; only 1.19 does, and it must not be skipped just
    # because it is not the newest label alphabetically -- it is here.
    seed(tmp_path, "1.18", manifest=MANIFEST)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, rules={"Fn.R": "body"})
    assert resolve_label(archive, None, Artefact.RULES) == "1.19"


def test_resolve_label_raises_when_nothing_holds_it(tmp_path: Path) -> None:
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    with pytest.raises(MissingArtefact):
        resolve_label(archive, None, Artefact.RULES)


# ----------------------------------------------------------------------
# rule browser
# ----------------------------------------------------------------------


def test_a_detailed_capture_carries_uses_reads_and_inputs(tmp_path: Path) -> None:
    rules = {
        "Fn.Clean": {"formula": "return 1", "calls": [], "state": [], "params": ["t"]},
        "Fn.Dirty": {
            "formula": 'return __cast(x) + Fn("Clean")',
            "calls": ["Fn"],
            "state": ["DNSM"],
            "params": [],
        },
    }
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, rules=rules)
    context = rule_browser_context(archive, "1.19")

    assert context.detailed is True
    by_name = {r.name: r for r in context.rules}
    assert by_name["Fn.Clean"].params == ["t"]
    assert by_name["Fn.Dirty"].calls == ["Fn"]
    assert by_name["Fn.Dirty"].state == ["DNSM"]
    assert by_name["Fn.Dirty"].residue == ["engine-cast"]
    # `Fn("Clean")` is a real cross-link because "Clean" is a rule of `Fn`.
    assert by_name["Fn.Dirty"].follows_on_to == ["Fn.Clean"]


def test_a_capture_from_before_ruleecord_reads_back_as_body_only(tmp_path: Path) -> None:
    # 1.18 and 1.19 were both archived before RuleRecord existed -- a bare
    # string must still load, just without Uses/Reads/Inputs.
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, rules={"Fn.R": "return 1"})
    context = rule_browser_context(archive, "1.19")
    assert context.detailed is False
    # Field by field rather than whole: `formula_html` is the highlighting,
    # and what this test is about is what an old capture can say about itself.
    (only,) = context.rules
    assert (only.name, only.function, only.key, only.formula) == (
        "Fn.R",
        "Fn",
        "R",
        "return 1",
    )
    assert (only.calls, only.state, only.params) == ([], [], [])


def test_rule_browser_needs_a_rule_set(tmp_path: Path) -> None:
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    with pytest.raises(MissingArtefact):
        rule_browser_context(archive, "1.19")


# ----------------------------------------------------------------------
# data browser
# ----------------------------------------------------------------------


def test_selecting_a_repository_returns_its_rows(tmp_path: Path) -> None:
    data = {"Cards/CardRepo": {"A0": {"displayName": "Green Mushroom"}}}
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, data=data)
    context = data_browser_context(archive, "1.19", "Cards/CardRepo")
    assert context.selected == "Cards/CardRepo"
    assert context.rows == {"A0": {"displayName": "Green Mushroom"}}


def test_an_unknown_repository_is_not_selected(tmp_path: Path) -> None:
    data: dict[str, Any] = {"Cards/CardRepo": {}}
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, data=data)
    context = data_browser_context(archive, "1.19", "NoSuchRepo")
    assert context.selected is None
    assert context.rows is None


def test_a_repository_is_linked_to_the_rules_reading_its_section(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A direct `Section[idx]` read needs no resolver -- fixing `_repo_class` to
    # a small fake keeps this independent of what `overrides/names/logic_ids.toml` or
    # the real repository registry happen to declare today.
    from idleonwikibot.core.app import crossref
    from idleonwikibot.models._core.base import Model
    from idleonwikibot.repos._core.base import Repository

    class FakeAchievements(Repository[Model]):
        sections = ("AchievementInfo",)

        def build(self) -> None:
            raise NotImplementedError

    monkeypatch.setattr(data_view, "_repo_class", lambda key: FakeAchievements)
    monkeypatch.setattr(crossref, "resolvers", lambda: {})

    manifest: dict[str, Json] = {
        "sections": [{"name": "AchievementInfo", "status": "extracted", "entries": 1}]
    }
    data = {key_of("AchievementRepo"): {"0": {"name": "First"}}}
    rules = {
        "Fn.R": {"formula": "return AchievementInfo[0]", "calls": [], "state": [], "params": []}
    }
    archive = seed(tmp_path, "1.19", manifest=manifest, rules=rules, data=data)
    context = data_browser_context(archive, "1.19", key_of("AchievementRepo"))
    assert context.linked_rules == ["Fn.R"]


# ----------------------------------------------------------------------
# changelog / asset previews
# ----------------------------------------------------------------------



@pytest.fixture(autouse=True)
def _pages_kept_in(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Each test keeps its comparisons in its own directory."""
    monkeypatch.setattr(page_cache, "PAGES_ROOT", tmp_path / "app-pages")


def _kept_context(archive: Archive, old: str, new: str) -> ChangelogContext:
    """The changelog page's context once the job has kept the pair's comparison."""
    pair = comparable(archive, old, new)
    keep_comparison(archive, *pair)
    return changelog_context(archive, old, new)


def test_a_comparison_not_kept_is_never_built_inside_the_request(tmp_path: Path) -> None:
    seed(tmp_path, "1.18", manifest=MANIFEST)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    with pytest.raises(NeedsRederiving) as pending:
        changelog_context(archive, "1.18", "1.19")
    assert pending.value.pending.rederive is False
    assert _kept_context(archive, "1.18", "1.19").changelog.new.label == "1.19"


def test_changelog_context_reports_no_asset_diff_when_one_side_lacks_it(
    tmp_path: Path,
) -> None:
    seed(tmp_path, "1.18", manifest=MANIFEST)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=[])
    context = _kept_context(archive, "1.18", "1.19")
    assert context.asset_diff is None
    assert context.asset_previews == []


#: A real 1x1 PNG, header and IHDR both. A signature followed by padding used
#: to be enough here, which is exactly the check that let 16,232 unopenable
#: files pass -- so the fixture is a file that actually decodes.
PNG_BYTES = (
    b"\x89PNG\r\n\x1a\n"
    b"\x00\x00\x00\rIHDR"
    b"\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00"
    b"\x1f\x15\xc4\x89"
)


def test_a_real_png_blob_is_reported_viewable(tmp_path: Path) -> None:
    archive = Archive(tmp_path / "archive")
    archive.blobs.add("aa11", ".png", PNG_BYTES)
    assert _viewable(archive, "aa11", ".png") is True


def test_a_gzipped_png_is_viewable_because_it_is_unpacked_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Every blob in the frozen store is this shape -- the pak keeps its contents
    # compressed and `Pak.read` returned what was stored, so all 16,232 are gzip
    # streams under a `.png` name. Before the unpack every one of
    # them was reported unviewable, which is why no preview ever rendered.
    monkeypatch.setattr(asset_previews, "image_cache", lambda: ImageCache(tmp_path / "cache"))
    archive = Archive(tmp_path / "archive")
    archive.blobs.add("bb22", ".png", gzip.compress(PNG_BYTES))
    assert _viewable(archive, "bb22", ".png") is True


def test_a_blob_that_is_not_an_image_at_all_is_not_viewable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Unpacking is not the same as trusting: a stream that decompresses to
    # something that is not a PNG is still refused rather than served.
    monkeypatch.setattr(asset_previews, "image_cache", lambda: ImageCache(tmp_path / "cache"))
    archive = Archive(tmp_path / "archive")
    archive.blobs.add("cc44", ".png", gzip.compress(b"not a picture"))
    assert _viewable(archive, "cc44", ".png") is False


def test_a_missing_blob_is_not_viewable_and_does_not_raise(tmp_path: Path) -> None:
    archive = Archive(tmp_path / "archive")
    assert _viewable(archive, "cc33", ".png") is False


class TestTheBrowsersDefaultToTheNewestBuild:
    """Not the newest *capture*, and the two came apart.

    48 builds were recovered from Steam and re-captured in one afternoon, so
    `archive/index.json` runs `1.20b, 1.20, 1.20a, 1.19b ... 1.00` -- capture
    order, newest first. `reversed(entries())` therefore yielded 1.00, and both
    browsers opened on the oldest build in the archive while the picker beside
    them listed 1.20b at the top.

    The fixture registers out of order on purpose. A tidy one would pass with
    the defect still in place, which is exactly how it survived.
    """

    def _archive(self, tmp_path: Path) -> Archive:
        archive = Archive(tmp_path / "archive")
        order = ("1.19", "1.20", "1.20b")  # build order, oldest first
        shas = {label: str(index) * 64 for index, label in enumerate(order)}
        for label in order:
            archive.versions.record(VersionLabel(sha256=shas[label], label=label))
        # Captured newest-first, as the real register is.
        for day, label in enumerate(reversed(order), start=1):
            entry = VersionEntry(
                sha256=shas[label],
                label=label,
                captured=f"2026-01-0{day}",
                directory=shas[label][:12],
                format_version=format_version(),
                renderer_version=renderer_version(),
            )
            archive.register(entry)
            directory = archive.directory(entry)
            directory.mkdir(parents=True, exist_ok=True)
            (directory / Artefact.RULES.filename).write_text("{}", encoding="utf-8")
        return archive

    def test_a_bare_request_opens_on_the_newest_build(self, tmp_path: Path) -> None:
        archive = self._archive(tmp_path)
        assert resolve_label(archive, None, Artefact.RULES) == "1.20b"

    def test_the_picker_lists_the_newest_build_first(self, tmp_path: Path) -> None:
        # The list and the default have to agree. A form offering 1.00 at the
        # top while a bare run means 1.20b says one thing and does another.
        choices = version_choices(self._archive(tmp_path))
        assert [c.label for c in choices] == ["1.20b", "1.20", "1.19"]
        assert choices[0].newest

    def test_every_picker_lists_the_newest_build_first(self, tmp_path: Path) -> None:
        # All four of them, off the one function they now share. The default
        # version was fixed to build order when it was found; the four pickers
        # beside it were missed and stayed in capture order for four releases.
        archive = self._archive(tmp_path)
        for one in ("1.19", "1.20", "1.20b"):
            directory = archive.directory(
                next(e for e in archive.entries() if e.label == one)
            )
            (directory / Artefact.DATA.filename).write_text("{}", encoding="utf-8")
            (directory / Artefact.ASSETS.filename).write_text("[]", encoding="utf-8")
            (directory / Artefact.MANIFEST.filename).write_text(
                json.dumps(full_manifest(MANIFEST)), encoding="utf-8"
            )
        expected = ["1.20b", "1.20", "1.19"]
        assert [v.label for v in picker_versions(archive)] == expected
        changelog = _kept_context(archive, "1.19", "1.20b")
        assert [v.label for v in changelog.versions] == expected
        rules = rule_browser_context(archive, "1.20b")
        assert [v.label for v in rules.versions] == expected
        data = data_browser_context(archive, "1.20b", None)
        assert [v.label for v in data.versions] == expected

    def test_releases_group_by_the_base_the_bundles_state(
        self, tmp_path: Path
    ) -> None:
        # Not a presentation convenience: every hotfix's bundle states its base
        # version, so 1.20 and 1.20b really are two builds of one release.
        found = releases(self._archive(tmp_path))
        assert [(r.base, r.count) for r in found] == [("1.20", 2), ("1.19", 1)]
        assert found[0].newest.label == "1.20b"


# ----------------------------------------------------------------------
# the third pane


def _real_png(size: tuple[int, int], colour: tuple[int, int, int, int]) -> bytes:
    """A picture Pillow can actually open, unlike `PNG_BYTES`.

    `PNG_BYTES` is a header and an IHDR -- enough for `png_dimensions`, which
    is all `_viewable` needs, and not enough to decode.
    """
    from PIL import Image

    out = io.BytesIO()
    Image.new("RGBA", size, colour).save(out, format="PNG")
    return out.getvalue()


def _redrawn(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    was: bytes,
    now: bytes,
) -> AssetPreview:
    """One redrawn picture, previewed off a temporary archive."""
    monkeypatch.setattr(asset_previews, "image_cache", lambda: ImageCache(tmp_path / "cache"))
    old = [_asset("assets/data/Thing.png", "IMAGE", "ee11")]
    new = [_asset("assets/data/Thing.png", "IMAGE", "ff22")]
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new)
    archive.blobs.add("ee11", ".png", gzip.compress(was))
    archive.blobs.add("ff22", ".png", gzip.compress(now))
    return _kept_context(archive, "1.18", "1.19").asset_previews[0]


def test_a_same_size_pair_gets_a_third_pane_and_a_count(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The two panes above say a picture was redrawn and nothing about what the
    # artist did to it. On `sprite-32-0.png` that is 134 changed pixels in a
    # 390x650 sheet, which nobody finds by looking at two copies of the sheet.
    preview = _redrawn(
        tmp_path,
        monkeypatch,
        _real_png((4, 4), (0, 0, 0, 255)),
        _real_png((4, 4), (255, 255, 255, 255)),
    )
    assert preview.aligned
    assert preview.diff_src == "/diff/ee11/ff22.png"
    assert "16 of 16 pixels differ" in preview.pixels


def test_a_resized_pair_says_it_cannot_be_aligned_and_shows_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The picture does not lie.

    Stretching one side to match draws a difference across the whole picture,
    and a diff that is wrong everywhere is worse than none because it looks
    like an answer. One redrawn pair in nineteen on 1.20b -> 1.20d is resized
    and it must not be the one that lies.
    """
    preview = _redrawn(
        tmp_path,
        monkeypatch,
        _real_png((4, 4), (0, 0, 0, 255)),
        _real_png((6, 6), (0, 0, 0, 255)),
    )
    assert not preview.aligned
    assert preview.diff_src is None
    assert "4x4" in preview.pixels and "6x6" in preview.pixels


def test_a_pair_with_only_one_side_here_gets_no_pane_and_no_claim(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # `aligned` stays True: nothing was found to be unalignable, there is
    # simply nothing to compare. Saying "cannot be aligned" here would be a
    # different and wrong reason.
    monkeypatch.setattr(asset_previews, "image_cache", lambda: ImageCache(tmp_path / "cache"))
    old = [_asset("assets/data/Thing.png", "IMAGE", "ee11")]
    new = [_asset("assets/data/Thing.png", "IMAGE", "ff22")]
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new)
    archive.blobs.add("ff22", ".png", gzip.compress(_real_png((4, 4), (0, 0, 0, 255))))
    preview = _kept_context(archive, "1.18", "1.19").asset_previews[0]
    assert preview.diff_src is None
    assert preview.pixels == ""
    assert preview.aligned


def test_a_files_name_heads_its_entry_and_cannot_wrap_below_its_pictures(
    tmp_path: Path,
) -> None:
    """The name was a third column beside the two pictures.

    `.side-by-side` wraps, so below about 754px the name dropped underneath
    them -- where it reads as belonging to the entry above it. A title in the
    markup above the pictures cannot land below them at any width, which is
    why this is checked on the order of the document rather than on a
    stylesheet: a rule can be overridden and a parent cannot follow its child.
    """
    from idleonwikibot.core.app.server import _env

    old = [_asset("assets/data/Thing.png", "IMAGE", "p1")]
    new = [_asset("assets/data/Thing.png", "IMAGE", "p2")]
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new)
    context = _kept_context(archive, "1.18", "1.19")
    html = str(_env.get_template("changelog.html").render(context=context))

    entry = html[html.index('<figure class="redrawn">') :]
    name = entry.index("assets/data/Thing.png")
    pictures = entry.index('<div class="side-by-side">')
    assert name < pictures


# ----------------------------------------------------------------------
# a rule, drawn in its kinds


def test_the_key_has_a_row_for_every_kind() -> None:
    """Add a member to `Kind` and the key gains it, or this fails.

    `Kind` has seventeen members and the page had no key at all, so three
    colour systems shared it and nothing said which was which. A key that
    lists sixteen of seventeen is worse than none: the reader concludes the
    seventeenth colour means nothing.
    """
    from idleonwikibot.core.logic.highlight import Kind

    key = colour_key()
    assert len(key) == len(Kind)
    assert [one.name for one in key] == [words(kind.value) for kind in Kind]
    assert all(one.what for one in key)


def test_a_kind_with_nothing_written_about_it_raises() -> None:
    # Fail loudly. A kind the classifier draws and the key does not describe
    # is a colour on the page that nothing explains, and the enum is the one
    # place that can notice.
    from idleonwikibot.core.logic.highlight import Kind

    with mock.patch.dict(KIND_WORDS, clear=True):
        KIND_WORDS[Kind.KEYWORD] = ("only this one", "if")
        with pytest.raises(KeyError):
            colour_key()


def test_every_sample_in_the_key_really_is_its_own_kind() -> None:
    # The swatch is drawn by the same classifier the rule above it went
    # through, never by a colour typed in a second time. A sample that
    # stopped classifying as its kind would show the reader a colour and
    # label it with a different one.
    from idleonwikibot.core.logic.highlight import Kind, classify

    for kind in Kind:
        sample = KIND_WORDS[kind][1]
        assert any(piece.kind is kind for piece in classify(sample)), (
            f"{kind.value}'s sample {sample!r} does not classify as {kind.value}"
        )


def test_a_marked_rule_is_highlighted_by_the_same_classifier() -> None:
    """The changelog's extract was plain text, and it is where a rule is read.

    The diff stripe carried the only colour on it. This is `classify` and
    `to_app` -- the rule browser's own two functions -- so there is no second
    answer to what a token is.
    """
    from idleonwikibot.core.diff.whole import MarkedRow, MarkedSpan

    rows = (
        MarkedRow(spans=(MarkedSpan("same", "return save.Meals * 2"),)),
        MarkedRow(spans=(MarkedSpan("added", "  + cache.DNSM"),)),
    )
    html = marked_rule_html(rows, None)
    assert '<span class="tok-save">save.Meals</span>' in html
    assert '<span class="tok-cache">cache.DNSM</span>' in html
    # The mark wraps the kinds rather than replacing them: the run is still
    # made of tokens and they are still what they are.
    assert '<span class="added"><span class="tok-plain"' not in html
    assert '<span class="added">' in html
    assert '<span class="line line-added">' in html
    assert '<span class="line line-same">' in html


def test_what_moved_and_what_a_token_is_are_said_differently() -> None:
    """A green token must not read as an added line.

    Three colour systems share this page -- the diff, the kinds, and a
    changed pixel beside a redrawn picture. The marks own weight, slant,
    strikethrough, a wash and a gutter; the kinds own the colour of the text.
    `.added` used to carry `color: var(--safe)`, which is a green a token can
    also be.
    """
    css = (
        Path(asset_previews.__file__).parents[1] / "templates" / "base.html"
    ).read_text(encoding="utf-8")
    # The three marks themselves. `.elided` is deliberately outside this: it
    # is the "N unchanged lines" placeholder, not a run of the rule.
    marks = css[css.index(".marked-rule .added") : css.index(".marked-rule .elided")]
    assert "color:" not in marks, "a mark took a text colour, which a kind owns"
    # What they take instead: a wash, weight, slant, strikethrough.
    assert "background: var(--safe-bg)" in marks
    assert "font-weight" in marks and "font-style" in marks
    assert "text-decoration: line-through" in marks
    # And a gutter down the line, which is how a change is found in a 76-line
    # rule without reading a character of it.
    assert "border-left-color: var(--safe)" in css
    assert "border-left-color: var(--danger)" in css


def test_a_table_read_in_the_changelog_reaches_the_same_place(
    tmp_path: Path,
) -> None:
    # The same destination the rule browser links to, from the same call.
    # Two surfaces drawing one rule that reach different places is two
    # answers to where a section lives.
    from idleonwikibot.core.diff.whole import MarkedRow, MarkedSpan

    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    where = _section_destination(archive.by_label("1.19"))
    rows = (MarkedRow(spans=(MarkedSpan("same", "CustomLists.TalentIconNames"),)),)
    html = marked_rule_html(rows, where)
    assert 'href="/data?version=1.19&amp;section=TalentIconNames"' in html


def test_no_page_in_the_app_asks_the_archive_in_capture_order() -> None:
    """The fifth picker is caught before anybody opens it.

    Four call sites were on `archive.entries()` -- capture order -- while
    `_default_version` beside them had been moved to build order, so every
    picker in the app listed the two newest builds at the bottom under `1.00`.
    Nothing failed, because capture order is a real order and a list in it
    looks like a list.

    So `picker_versions` is the app's one answer to *what order are the
    captures in*, and this refuses a second. Matched on the call in the syntax
    tree rather than on the text, so the sentence in `_default_version`'s
    docstring recording the defect stays readable. `catalogue.entries()` is
    another function of the same name -- every repository and fact, not the
    captures -- and is not counted.
    """
    app = Path(asset_previews.__file__).parents[1]
    offending = [
        f"{path.name}:{node.lineno}"
        for path in sorted(app.rglob("*.py"))
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "entries"
        and not (isinstance(node.func.value, ast.Name) and node.func.value.id == "catalogue")
    ]
    assert offending == [], (
        f"{offending} calls Archive.entries(). Every list of captures the app "
        f"shows a person goes through picker_versions, which is build "
        f"order; a count taken off that list is the same count."
    )


def _asset(path: str, kind: str, digest: str, size: int = 100) -> dict[str, Any]:
    return {"id": path, "kind": kind, "bytes": size, "hash": digest}


def test_a_font_is_previewed_as_the_glyphs_its_metrics_measure(tmp_path: Path) -> None:
    # A `.fnt` has no picture in it. An `<img>` for one renders as a broken
    # slot, and the news -- whether the letters moved or only the spacing --
    # is lost with it.
    old = [
        _asset("assets/graphics/1x/font-1.fnt", "TEXT", "m1"),
        _asset("assets/graphics/1x/font-1.png", "IMAGE", "g1"),
    ]
    new = [
        _asset("assets/graphics/1x/font-1.fnt", "TEXT", "m2"),
        _asset("assets/graphics/1x/font-1.png", "IMAGE", "g1"),
    ]
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new)
    context = _kept_context(archive, "1.18", "1.19")

    preview = next(one for one in context.asset_previews if one.change.id.endswith(".fnt"))
    assert preview.kind == "TEXT"
    assert not preview.is_image
    assert preview.old_src == "/blob/g1.png"
    assert "respaced" in preview.note


def test_a_redrawn_font_says_its_glyphs_moved_too(tmp_path: Path) -> None:
    old = [
        _asset("assets/graphics/1x/font-1.fnt", "TEXT", "m1"),
        _asset("assets/graphics/1x/font-1.png", "IMAGE", "g1"),
    ]
    new = [
        _asset("assets/graphics/1x/font-1.fnt", "TEXT", "m2"),
        _asset("assets/graphics/1x/font-1.png", "IMAGE", "g2"),
    ]
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new)
    context = _kept_context(archive, "1.18", "1.19")

    preview = next(one for one in context.asset_previews if one.change.id.endswith(".fnt"))
    assert "redrawn" in preview.note


def test_a_scene_is_named_rather_than_shown(tmp_path: Path) -> None:
    # `_scenes.json` knows what map a scene is, and the changelog was printing
    # the raw filename over a broken image slot while the project held the name.
    old = [_asset("assets/data/scene-78.mbs", "BINARY", "s1", size=1253)]
    new = [_asset("assets/data/scene-78.mbs", "BINARY", "s2", size=1271)]
    data = {key_of("AssetRepo"): {"assets/data/scene-78.mbs": {"displayName": "xSpaceaaTown"}}}
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old, data=data)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new, data=data)
    context = _kept_context(archive, "1.18", "1.19")

    preview = context.asset_previews[0]
    assert preview.kind == "BINARY"
    assert not preview.is_image
    assert not preview.shows_companion
    # The number, then the name -- `scene-78.mbs` and `scenes.mbs` differ by
    # three characters and are a single scene and the table of all of them.
    # Opening the entry with "Scene 78" is what tells the reader which is which.
    assert preview.note.startswith("Scene 78, xSpaceaaTown.")
    assert "1,253 bytes before and 1,271 after" in preview.note


def test_an_unchanged_byte_count_is_not_printed_twice(tmp_path: Path) -> None:
    # `scene-3.mbs` read "1,324 bytes before and 1,324 after" under a sentence
    # saying it changed, and a reader who sees one number twice concludes the
    # page is broken. Equal counts are a fact -- the file was rewritten at the
    # same length -- and saying that is what the number is for.
    old = [_asset("assets/data/scene-3.mbs", "BINARY", "s1", size=1324)]
    new = [_asset("assets/data/scene-3.mbs", "BINARY", "s2", size=1324)]
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new)
    context = _kept_context(archive, "1.18", "1.19")

    note = context.asset_previews[0].note
    assert "Still 1,324 bytes, so the size did not move" in note
    assert "1,324 bytes before" not in note


def test_a_table_names_the_section_it_decodes_into(tmp_path: Path) -> None:
    # `resources.mbs` and `scenes.mbs` both have a parser, so a note saying
    # they have none is false -- and the reports it used to link to are naming
    # worklists written from one capture that cannot say what moved between
    # two. What can say is the section the table decodes into, compared by
    # this same page's section 1.
    manifest: dict[str, Json] = {
        "version": "1.19",
        "sections": [
            {"name": "_resources", "status": "extracted", "entries": 691},
            {"name": "_scenes", "status": "extracted", "entries": 160},
        ],
    }
    grown: dict[str, Json] = {
        "version": "1.19",
        "sections": [
            {"name": "_resources", "status": "extracted", "entries": 691},
            {"name": "_scenes", "status": "extracted", "entries": 161},
        ],
    }
    old = [
        _asset("assets/data/resources.mbs", "BINARY", "r1"),
        _asset("assets/data/scenes.mbs", "BINARY", "c1"),
        _asset("assets/data/behaviors.mbs", "BINARY", "b1"),
    ]
    new = [
        _asset("assets/data/resources.mbs", "BINARY", "r2"),
        _asset("assets/data/scenes.mbs", "BINARY", "c2"),
        _asset("assets/data/behaviors.mbs", "BINARY", "b2"),
    ]
    seed(tmp_path, "1.18", manifest=manifest, assets=old)
    archive = seed(tmp_path, "1.19", manifest=grown, assets=new)
    context = _kept_context(archive, "1.18", "1.19")
    notes = {
        Path(one.change.id).stem: one.note for one in context.asset_previews
    }

    # A section whose size moved quotes the counts the sections comparison
    # itself reports, rather than counting them a second time.
    assert "`_scenes` section" in notes["scenes"]
    assert "160 entries before and 161 after" in notes["scenes"]
    # One whose size did not still has its change reported there, inside a
    # record -- which is a different sentence and not "no parser".
    assert "`_resources` section" in notes["resources"]
    assert "inside a record" in notes["resources"]
    # And the one nothing decodes says so instead of pointing anywhere.
    assert "Nothing here decodes it" in notes["behaviors"]
    # And none of the three sends the reader anywhere. `/assets` and `/sprites`
    # were not routes, so both anchors answered 404.
    assert all(
        one.note and "/assets" not in one.note and "/sprites" not in one.note
        for one in context.asset_previews
    )


def test_a_picture_that_cannot_be_unpacked_names_the_remedy(tmp_path: Path) -> None:
    # The true reason and the command that fixes it. Never a task number: a
    # reader cannot act on one, and the one this used to name never existed.
    old = [_asset("assets/data/Thing.png", "IMAGE", "p1")]
    new = [_asset("assets/data/Thing.png", "IMAGE", "p2")]
    seed(tmp_path, "1.18", manifest=MANIFEST, assets=old)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=new)
    context = _kept_context(archive, "1.18", "1.19")

    note = context.asset_previews[0].note
    assert "images --version 1.19" in note
    assert "Task" not in note
class TestTheReviewView:
    """Ordering rather than listing, and one decision at a time."""

    def test_the_first_screen_is_the_worst_row_rather_than_the_first(self) -> None:
        # A list of two thousand proposals is unusable, so the view earns its
        # place by deciding what to show first: how many things the name would
        # name, times how unsure it is.
        from idleonwikibot.core.naming.collect import Table
        from idleonwikibot.core.naming.verdicts import Row, Verdict

        table = Table(version="1.20c")
        table.rows = [
            Row("save slot", "a", "x", Verdict.PROPOSED, 0.9, "w", impact=1),
            Row("save slot", "b", "y", Verdict.PROPOSED, 0.4, "w", impact=13),
            Row("save slot", "c", "z", Verdict.PROPOSED, 0.7, "w", impact=2),
            Row("save slot", "d", None, Verdict.UNREACHABLE, 0.0, "", tried=("w",)),
            Row("save slot", "e", "q", Verdict.CONFIRMED, 1.0, "hand"),
        ]
        queue = table.queue()
        # Only what a person can act on: a confirmed row is answered, and an
        # unreachable one has nothing to answer.
        assert [row.key for row in queue] == ["b", "c", "a"]

    def test_a_row_with_no_name_offers_nothing_to_accept(self) -> None:
        # Band 0.2 is evidence with no name in it. Showing a confirm button for
        # one would be a button that could only write a blank.
        from idleonwikibot.core.naming.verdicts import Row, Verdict

        row = Row("save slot", "save.Tasks[2]", None, Verdict.PROPOSED, 0.2, "function")
        assert not _review_row(row).storable

    def test_a_subject_with_no_file_offers_nothing_to_accept(self) -> None:
        from idleonwikibot.core.naming.verdicts import Row, Verdict

        row = Row("dispatch function", "AFKgains", "AFKgains", Verdict.PROPOSED, 0.7, "x")
        assert not _review_row(row).storable

    def test_a_band_is_shown_in_words_as_well_as_a_number(self) -> None:
        # 0.4 on its own says "less than 0.7". What it means is that two routes
        # reached the row and read it differently, which is the thing a person
        # is being asked to look at.
        from idleonwikibot.core.naming.verdicts import Row, Verdict

        row = Row("save slot", "k", "n", Verdict.PROPOSED, 0.4, "x", contested=True)
        shown = _review_row(row)
        assert shown.band == "two routes, and they read it differently"
        assert shown.contested

    def test_the_strongest_band_does_not_claim_two_names_agreed(self) -> None:
        # It almost never happened: on 1.20d one row of 763 at 0.9 had two
        # routes that both produced a name. What the band means is that a second
        # route reached the row and contradicted nothing, and a reviewer told
        # "two independent routes agree" is being told something else.
        from idleonwikibot.core.naming.verdicts import Row, Verdict

        row = Row("save slot", "k", "n", Verdict.PROPOSED, 0.9, "x")
        assert "agree" not in _review_row(row).band


def test_the_rule_browser_carries_each_rules_function(tmp_path: Path) -> None:
    # The rule browser's dropdown is built from this field, and the unit is the
    # function rather than the rule: 57 against 1,069, and a flat list of every
    # rule is not a picker, it is the search box with extra steps.
    archive = seed(
        tmp_path,
        "1.19",
        rules={
            "Holes.BellCosts": {"formula": "1", "calls": [], "state": [], "params": []},
            "Holes.WellCost": {"formula": "2", "calls": [], "state": [], "params": []},
            "Sailing.BoatSpeed": {"formula": "3", "calls": [], "state": [], "params": []},
        },
    )
    context = rule_browser_context(archive, "1.19")
    functions = {rule.function for rule in context.rules}
    assert functions == {"Holes", "Sailing"}
    assert [r.name for r in context.rules if r.function == "Holes"] == [
        "Holes.BellCosts",
        "Holes.WellCost",
    ]
