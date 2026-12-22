"""Capturing a version, and comparing two captures after the bundles are gone."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
from captures import full_asset, full_manifest

from idleonwikibot.core import cli
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archive_edits import LabelConflict
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.blobs import BlobMismatch, BlobStore
from idleonwikibot.core.store.capture import CaptureError, capture
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.report import build_changelog
from idleonwikibot.repos._core.places import key_of

# ----------------------------------------------------------------------
# fixtures: the smallest live tree a capture can read
# ----------------------------------------------------------------------


def extract(
    sections_root: Path,
    version: str,
    sha256: str | None = "aa" * 32,
    build_id: str | None = None,
    entries: int = 2,
    assets: list[dict[str, Json]] | None = None,
) -> Path:
    """Write what `extract` would have written for one version."""
    directory = sections_root / version
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "_manifest.json").write_text(
        json.dumps(
            full_manifest({
                "extracted_as": version,
                "source": f"{version}.js",
                "sha256": sha256,
                "build_id": build_id,
                "extracted": entries,
                "sections": [
                    {"name": f"Table{n}", "status": "extracted", "entries": 1 + n}
                    for n in range(entries)
                ],
            })
        ),
        encoding="utf-8",
    )
    if assets is not None:
        (directory / "_assets.json").write_text(json.dumps([full_asset(one) for one in assets]), encoding="utf-8")
    return directory


def export(
    exported_root: Path,
    version: str,
    repos: dict[str, dict[str, Json]] | None = None,
    rules: dict[str, str] | None = None,
) -> None:
    """Write what `export` and `logic --markdown` would have written."""
    if repos is not None:
        for key, rows in repos.items():
            path = (exported_root / version / "repo" / key).with_suffix(".json")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(rows), encoding="utf-8")
    if rules is not None:
        logic = exported_root / version / "logic"
        logic.mkdir(parents=True, exist_ok=True)
        (logic / "_rules.json").write_text(json.dumps(rules), encoding="utf-8")


def image(identifier: str, digest: str, size: int = 10) -> dict[str, Json]:
    return {"id": identifier, "kind": "IMAGE", "bytes": size, "hash": digest}


def take(tmp_path: Path, version: str, label: str | None = None) -> Archive:
    """Capture one version from the trees under ``tmp_path``."""
    archive = Archive(tmp_path / "archive")
    capture(
        archive,
        label=label or version,
        version=version,
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    return archive


# ----------------------------------------------------------------------
# capture
# ----------------------------------------------------------------------


def test_a_capture_holds_everything_the_four_comparisons_read(tmp_path: Path) -> None:
    extract(tmp_path / "sections", "1.19", assets=[image("a.png", "ab12")])
    export(
        tmp_path / "exported",
        "1.19",
        repos={"Worlds/6/JadeEmporiumUpgradeRepo": {"row": {"cost": 1}}},
        rules={"Fn.Rule": "1 + 1"},
    )
    archive = take(tmp_path, "1.19")

    version = archive.by_label("1.19")
    # Four artefacts and the signpost, whose *name* is what says which build
    # this hash-named directory holds. Pinned as a whole rather than checked
    # one by one: a capture gaining a file nobody meant it to is the thing this
    # would catch.
    assert sorted(p.name for p in version.directory.iterdir()) == [
        "1.19.md",
        "assets.json",
        "data.json",
        "manifest.json",
        "rules.json",
    ]
    # Read under today's folder, wherever the capture filed it.
    assert version.data().values == {
        key_of("JadeEmporiumUpgradeRepo"): {"row": {"cost": 1}},
        # Joined from its source, as a capture before the combined repository reads.
        key_of("JadeEmporiumUpgrade"): {"row": {"cost": 1}},
    }


def test_an_uncaptured_artefact_is_null_rather_than_zero(tmp_path: Path) -> None:
    # A count of 0 would read as "captured, and there were none", which is a
    # different fact from "never captured" and the one that makes a report say
    # nothing changed about a comparison it could not make.
    extract(tmp_path / "sections", "2.28")
    entry = take(tmp_path, "2.28").entries()[0]
    assert entry.sections == 2
    assert entry.assets is None
    assert entry.rules is None
    assert entry.repositories is None
    assert not entry.has(Artefact.ASSETS)


def test_a_version_extracted_without_a_hash_cannot_be_captured(tmp_path: Path) -> None:
    # The hash is the identity. Keying on the label instead would look right and
    # match the wrong build the first time a version was rebuilt.
    extract(tmp_path / "sections", "2.32", sha256=None)
    with pytest.raises(CaptureError, match="bundle hash"):
        take(tmp_path, "2.32")


def test_nothing_is_written_when_the_version_cannot_be_identified(
    tmp_path: Path,
) -> None:
    extract(tmp_path / "sections", "2.32", sha256=None)
    with pytest.raises(CaptureError):
        take(tmp_path, "2.32")
    assert not (tmp_path / "archive" / "2.32").exists()


def test_a_label_held_by_a_different_bundle_is_refused(tmp_path: Path) -> None:
    extract(tmp_path / "sections", "1.19", sha256="11" * 32)
    archive = take(tmp_path, "1.19")
    extract(tmp_path / "sections", "rebuilt", sha256="22" * 32)
    # The clash is now caught by the version table rather than by the register:
    # a label names a hash there, and one name cannot name two.
    with pytest.raises(LabelConflict, match="already names"):
        capture(
            archive,
            label="1.19",
            version="rebuilt",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )


def test_recapturing_replaces_in_place_rather_than_appending(tmp_path: Path) -> None:
    # A rebuilt 1.18 is still the 1.18 that came before 1.19. Appending it would
    # make the newest capture the oldest version, and "compare to the last" is
    # position in this list.
    for version in ("1.18", "1.19"):
        extract(tmp_path / "sections", version, sha256=version * 10)
    archive = take(tmp_path, "1.18")
    take(tmp_path, "1.19")
    capture(
        archive,
        label="1.18",
        version="1.18",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    assert [entry.label for entry in archive.entries()] == ["1.18", "1.19"]


# ----------------------------------------------------------------------
# ordering
# ----------------------------------------------------------------------


def test_the_last_two_are_by_build_order_not_by_label(tmp_path: Path) -> None:
    # The labels are hand-supplied and two numbering schemes are in the archive
    # already: 1.19 is newer than 2.35, because the game was renumbered. Sorting
    # by label would compare the wrong pair and quietly report a patch backwards.
    for version in ("2.28", "2.35", "1.18", "1.19"):
        extract(tmp_path / "sections", version, sha256=f"{version}-hash")
        take(tmp_path, version)
    archive = Archive(tmp_path / "archive")
    assert [v.label for v in archive.last(2)] == ["1.18", "1.19"]


def _row(version: str) -> str:
    """One row of the version table, as the table itself writes them."""
    return f'[[version]]\nsha256 = "{version}-hash"\nlabel = "{version}"\n'


def test_build_order_survives_captures_taken_out_of_sequence(tmp_path: Path) -> None:
    # 48 builds were recovered from Steam on 2026-08-28 and re-captured in an
    # afternoon, newest first. Capture order then said 1.00 was the last build,
    # so a bare `changelog` reported 1.00a next to 1.00 and `update` would have
    # compared the next patch against the oldest one in the archive.
    for version in ("1.19", "1.18", "2.28"):
        extract(tmp_path / "sections", version, sha256=f"{version}-hash")
        take(tmp_path, version)
    archive = Archive(tmp_path / "archive")
    assert [e.label for e in archive.entries()] == ["1.19", "1.18", "2.28"]
    # The version table is written oldest first and appended to, so it is the
    # sequence -- and it is the file a human corrects when a label is wrong.
    archive.versions.path.write_text(
        "\n".join(_row(version) for version in ("2.28", "1.18", "1.19")),
        encoding="utf-8",
    )
    assert [e.label for e in archive.in_build_order()] == ["2.28", "1.18", "1.19"]
    assert [v.label for v in archive.last(2)] == ["1.18", "1.19"]


def test_a_capture_the_table_has_never_named_sorts_last(tmp_path: Path) -> None:
    # An unlabelled capture has no place in the sequence until somebody gives it
    # one. Putting it anywhere else would be inventing a position for it.
    for version in ("1.18", "1.19"):
        extract(tmp_path / "sections", version, sha256=f"{version}-hash")
        take(tmp_path, version)
    archive = Archive(tmp_path / "archive")
    archive.versions.path.write_text(_row("1.19"), encoding="utf-8")
    ordered = archive.in_build_order()
    assert ordered[0].label == "1.19"
    assert ordered[-1].sha256 == "1.18-hash"


# ----------------------------------------------------------------------
# a capture that is missing something
# ----------------------------------------------------------------------


def test_a_missing_artefact_names_the_command_that_writes_it(tmp_path: Path) -> None:
    extract(tmp_path / "sections", "1.18")
    archive = take(tmp_path, "1.18")
    with pytest.raises(MissingArtefact, match="idleonwikibot logic --version 1.18"):
        archive.by_label("1.18").rules()


def test_a_comparison_that_cannot_be_made_does_not_report_no_changes(
    tmp_path: Path,
) -> None:
    # The failure this whole package exists to prevent: an absent input read as
    # an empty one, so a patch that changed the art is reported as changing none.
    for version in ("1.18", "1.19"):
        extract(
            tmp_path / "sections",
            version,
            sha256=f"{version}-hash",
            assets=[image("a.png", "ab12")] if version == "1.19" else None,
        )
        take(tmp_path, version)
    archive = Archive(tmp_path / "archive")
    old, new = archive.last(2)
    changelog = build_changelog(old, new)

    assets = next(c for c in changelog.comparisons if c.artefact is Artefact.ASSETS)
    assert not assets.made
    assert "idleonwikibot extract --version 1.18" in assets.body
    assert "no change" not in assets.body.lower()
    assert assets in changelog.incomplete
    # Only sections were captured for either version, so only that one ran.
    assert [c.artefact for c in changelog.comparisons if c.made] == [
        Artefact.MANIFEST
    ]


def test_the_comparisons_run_from_the_archive_with_no_live_tree(
    tmp_path: Path,
) -> None:
    # The acceptance criterion, and the whole point: Steam overwrites the bundle,
    # so `sections/` and `exported/` for an old version will not exist when the
    # comparison is wanted.
    for version, cost in (("1.18", 1), ("1.19", 2)):
        extract(tmp_path / "sections", version, sha256=f"{version}-hash")
        export(
            tmp_path / "exported",
            version,
            repos={"Worlds/6/JadeEmporiumUpgradeRepo": {"row": {"cost": cost}}},
            rules={"Fn.Rule": f"{cost} + 1"},
        )
        take(tmp_path, version)

    for tree in ("sections", "exported"):
        for path in sorted((tmp_path / tree).rglob("*"), reverse=True):
            path.rmdir() if path.is_dir() else path.unlink()

    archive = Archive(tmp_path / "archive")
    old, new = archive.last(2)
    changelog = build_changelog(old, new)
    assert changelog.needs_attention
    # `Cost`, not `cost`: the changelog labels a field the way a reader says
    # it, from the model's own field name.
    assert "Cost: 1 -> 2" in changelog.render()
    # A retuned constant now reads as a sentence with its maths under it, so
    # the old `retuned  1  ->  2` line is two lines. Both halves are asserted:
    # the reading is what a person reads, and the maths is what they check.
    assert "Retuned  a constant, 1 becomes 2" in changelog.render()
    assert "1  ->  2" in changelog.render()


# ----------------------------------------------------------------------
# the blob store
# ----------------------------------------------------------------------


def test_a_blob_already_stored_is_not_written_again(tmp_path: Path) -> None:
    store = BlobStore(tmp_path / "blobs")
    assert store.add("ab12", ".png", b"picture") is True
    assert store.add("ab12", ".png", b"picture") is False
    assert store.count() == 1


def test_two_pictures_under_one_hash_is_an_error(tmp_path: Path) -> None:
    # The manifest's hash is sha256 truncated to 16 hex characters. A store that
    # served whichever picture got there first would be a plausible-looking
    # answer, which is worse than a loud one.
    store = BlobStore(tmp_path / "blobs")
    store.add("ab12", ".png", b"picture")
    with pytest.raises(BlobMismatch, match="different bytes"):
        store.add("ab12", ".png", b"another")
    assert store.read("ab12", ".png") == b"picture"


def test_a_digest_cannot_escape_the_store(tmp_path: Path) -> None:
    store = BlobStore(tmp_path / "blobs")
    with pytest.raises(ValueError, match="Not a content hash"):
        store.path("../../etc", ".png")


def test_the_blob_count_is_distinct_pictures_not_assets(tmp_path: Path) -> None:
    # 837 of 1.19's 17,069 images are byte-identical to another one, so counting
    # assets would overstate the store by that much.
    extract(
        tmp_path / "sections",
        "1.19",
        assets=[image("a.png", "ab12"), image("b.png", "ab12"), image("c.png", "cd34")],
    )
    assert take(tmp_path, "1.19").entries()[0].blobs == 2


# ----------------------------------------------------------------------
# the commands
# ----------------------------------------------------------------------


def run(tmp_path: Path, *args: str) -> int:
    return cli.main(
        [
            *args,
            "--archive-root",
            str(tmp_path / "archive"),
            "--sections-root",
            str(tmp_path / "sections"),
            "--exported-root",
            str(tmp_path / "exported"),
        ]
    )


def test_capturing_the_same_bundle_twice_writes_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # A new capture's directory is its short hash, not its label.
    # The label is data now, so nothing on disk is named after it and relabelling
    # cannot leave a directory behind under the old name.
    extract(tmp_path / "sections", "1.19")
    assert run(tmp_path, "archive", "capture", "--version", "1.19") == 0
    manifest = tmp_path / "archive" / ("aa" * 32)[:12] / "manifest.json"
    before = manifest.stat().st_mtime_ns
    capsys.readouterr()

    assert run(tmp_path, "archive", "capture", "--version", "1.19") == 0
    assert "already captured as 1.19" in capsys.readouterr().out
    assert manifest.stat().st_mtime_ns == before


def test_force_captures_an_already_captured_bundle_again(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    extract(tmp_path / "sections", "1.19")
    run(tmp_path, "archive", "capture", "--version", "1.19")
    capsys.readouterr()
    assert run(tmp_path, "archive", "capture", "--version", "1.19", "--force") == 0
    assert "captured 1.19" in capsys.readouterr().out


def test_update_on_an_unchanged_bundle_rebuilds_nothing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # The hash is checked before any work is done, so an install that has not
    # been patched, and whose every step stands, costs a read of the bundle
    # and a sentence.
    bundle = tmp_path / "N.js"
    bundle.write_bytes(b"not really a bundle")
    archive = Archive(tmp_path / "archive")
    archive.record(
        VersionEntry(
            sha256=hashlib.sha256(bundle.read_bytes()).hexdigest(),
            captured="2026-08-24 12:00:00",
            directory="1.19",
            label="1.19",
        )
    )

    # No name and no positional bundle: `--label` is retired and `--bundle` is
    # a flag. The point of the test is unchanged -- an unchanged
    # bundle is recognised by its hash and nothing is rebuilt -- and it is
    # stronger now, because the run is told nothing at all and still gets the
    # right answer.
    _every_step_stands(tmp_path, bundle, "1.19")
    assert run(tmp_path, "update", "--bundle", str(bundle)) == 0
    assert "already captured as 1.19" in capsys.readouterr().out
    assert [entry.label for entry in archive.entries()] == ["1.19"]


def test_changelog_needs_two_captures(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    extract(tmp_path / "sections", "1.19")
    run(tmp_path, "archive", "capture", "--version", "1.19")
    capsys.readouterr()
    assert cli.main(["changelog", "--archive-root", str(tmp_path / "archive")]) == 2
    assert "needs two" in capsys.readouterr().err


def _every_step_stands(tmp_path: Path, bundle: Path, label: str) -> None:
    """Record every step of ``label``'s update finished, as a whole run would."""
    from types import SimpleNamespace

    from idleonwikibot.core.store.steps import seed
    from idleonwikibot.core.store.update import STEPS, build_steps
    from idleonwikibot.core.store.update_state import Build, UpdateResult

    source = SimpleNamespace(sha256=hashlib.sha256(bundle.read_bytes()).hexdigest(), data=b"")
    build = Build(
        label=label, archive=Archive(tmp_path / "archive"), sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported", source=source, pak=None, result=UpdateResult(source=source),  # type: ignore[arg-type]
    )
    seed(build_steps(build), build.folder, STEPS, "by the test")
