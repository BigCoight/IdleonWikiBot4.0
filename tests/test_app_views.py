"""Building each page's data from an archive -- no server involved."""

from __future__ import annotations

import gzip
import json
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.app import views
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.entry import Artefact, VersionEntry

# ----------------------------------------------------------------------
# fixtures: write straight to disk, the way `store.capture` would have
# ----------------------------------------------------------------------


def seed(
    tmp_path: Path,
    label: str,
    manifest: dict[str, Any] | None = None,
    assets: list[dict[str, Any]] | None = None,
    rules: dict[str, Any] | None = None,
    data: dict[str, Any] | None = None,
) -> Archive:
    archive = Archive(tmp_path / "archive")
    directory = archive.root / label
    directory.mkdir(parents=True, exist_ok=True)
    written = {
        Artefact.MANIFEST: manifest,
        Artefact.ASSETS: assets,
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
            sections=len(manifest["sections"]) if manifest else None,
            rules=len(rules) if rules is not None else None,
            repositories=len(data) if data is not None else None,
            assets=len(assets) if assets is not None else None,
        )
    )
    return archive


MANIFEST = {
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
    assert views.resolve_label(archive, "1.19", Artefact.MANIFEST) == "1.19"


def test_resolve_label_rejects_an_unknown_label(tmp_path: Path) -> None:
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    with pytest.raises(KeyError):
        views.resolve_label(archive, "9.9", Artefact.MANIFEST)


def test_resolve_label_falls_back_to_the_latest_capture_holding_it(tmp_path: Path) -> None:
    # 1.18 holds no rules; only 1.19 does, and it must not be skipped just
    # because it is not the newest label alphabetically -- it is here.
    seed(tmp_path, "1.18", manifest=MANIFEST)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, rules={"Fn.R": "body"})
    assert views.resolve_label(archive, None, Artefact.RULES) == "1.19"


def test_resolve_label_raises_when_nothing_holds_it(tmp_path: Path) -> None:
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    with pytest.raises(MissingArtefact):
        views.resolve_label(archive, None, Artefact.RULES)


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
    context = views.rule_browser_context(archive, "1.19")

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
    context = views.rule_browser_context(archive, "1.19")
    assert context.detailed is False
    assert context.rules == [
        views.RuleView(
            name="Fn.R", function="Fn", key="R", formula="return 1", calls=[], state=[], params=[]
        )
    ]


def test_rule_browser_needs_a_rule_set(tmp_path: Path) -> None:
    archive = seed(tmp_path, "1.19", manifest=MANIFEST)
    with pytest.raises(MissingArtefact):
        views.rule_browser_context(archive, "1.19")


# ----------------------------------------------------------------------
# data browser
# ----------------------------------------------------------------------


def test_selecting_a_repository_returns_its_rows(tmp_path: Path) -> None:
    data = {"Cards/CardRepo": {"A0": {"displayName": "Green Mushroom"}}}
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, data=data)
    context = views.data_browser_context(archive, "1.19", "Cards/CardRepo")
    assert context.selected == "Cards/CardRepo"
    assert context.rows == {"A0": {"displayName": "Green Mushroom"}}


def test_an_unknown_repository_is_not_selected(tmp_path: Path) -> None:
    data: dict[str, Any] = {"Cards/CardRepo": {}}
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, data=data)
    context = views.data_browser_context(archive, "1.19", "NoSuchRepo")
    assert context.selected is None
    assert context.rows is None


def test_a_repository_is_linked_to_the_rules_reading_its_section(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A direct `Section[idx]` read needs no resolver -- fixing `_repo_class` to
    # a small fake keeps this independent of what `overrides/logic_ids.toml` or
    # the real repository registry happen to declare today.
    from idleonwikibot.core.app import crossref
    from idleonwikibot.models.base import Model
    from idleonwikibot.repos.base import Repository

    class FakeAchievements(Repository[Model]):
        sections = ("AchievementInfo",)

        def build(self) -> None:
            raise NotImplementedError

    monkeypatch.setattr(views, "_repo_class", lambda key: FakeAchievements)
    monkeypatch.setattr(crossref, "resolvers", lambda: {})

    manifest = {
        "sections": [{"name": "AchievementInfo", "status": "extracted", "entries": 1}]
    }
    data = {"Misc/AchievementRepo": {"0": {"name": "First"}}}
    rules = {
        "Fn.R": {"formula": "return AchievementInfo[0]", "calls": [], "state": [], "params": []}
    }
    archive = seed(tmp_path, "1.19", manifest=manifest, rules=rules, data=data)
    context = views.data_browser_context(archive, "1.19", "Misc/AchievementRepo")
    assert context.linked_rules == ["Fn.R"]


# ----------------------------------------------------------------------
# changelog / asset previews
# ----------------------------------------------------------------------


def test_changelog_context_reports_no_asset_diff_when_one_side_lacks_it(
    tmp_path: Path,
) -> None:
    seed(tmp_path, "1.18", manifest=MANIFEST)
    archive = seed(tmp_path, "1.19", manifest=MANIFEST, assets=[])
    context = views.changelog_context(archive, "1.18", "1.19")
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
    assert views._viewable(archive, "aa11", ".png") is True


def test_a_gzipped_png_is_viewable_because_it_is_unpacked_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Every blob in the frozen store is this shape -- the pak keeps its contents
    # compressed and `Pak.read` returned what was stored, so all 16,232 are gzip
    # streams under a `.png` name (decision 66). Before the unpack every one of
    # them was reported unviewable, which is why no preview ever rendered.
    monkeypatch.setattr(views, "image_cache", lambda: ImageCache(tmp_path / "cache"))
    archive = Archive(tmp_path / "archive")
    archive.blobs.add("bb22", ".png", gzip.compress(PNG_BYTES))
    assert views._viewable(archive, "bb22", ".png") is True


def test_a_blob_that_is_not_an_image_at_all_is_not_viewable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Unpacking is not the same as trusting: a stream that decompresses to
    # something that is not a PNG is still refused rather than served.
    monkeypatch.setattr(views, "image_cache", lambda: ImageCache(tmp_path / "cache"))
    archive = Archive(tmp_path / "archive")
    archive.blobs.add("cc44", ".png", gzip.compress(b"not a picture"))
    assert views._viewable(archive, "cc44", ".png") is False


def test_a_missing_blob_is_not_viewable_and_does_not_raise(tmp_path: Path) -> None:
    archive = Archive(tmp_path / "archive")
    assert views._viewable(archive, "cc33", ".png") is False
