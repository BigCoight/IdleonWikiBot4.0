"""The archive's inputs, the version table, and the release counter.

The archive's inputs half: what a capture keeps of the game's own files, why the
label is data rather than a directory name, and how a version number gets assigned
without two branches ever fighting over one.
"""

from __future__ import annotations

import gzip
import json
import subprocess
from dataclasses import replace
from pathlib import Path

import pytest
from captures import asset_record, full_manifest

from idleonwikibot.core.cli.resolve import sections_for
from idleonwikibot.core.diff.assets import diff_assets
from idleonwikibot.core.export.images import (
    INDEX,
    LOOSE,
    OTHER,
    Category,
    ImageExport,
    Unreconciled,
    export_images,
    from_store,
)
from idleonwikibot.core.extract.images import NotAnImage, png_dimensions, unpack
from idleonwikibot.core.extract.runner import MANIFEST
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archive_edits import LabelConflict
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.blobs import BlobMismatch, ImageCache, digest_of
from idleonwikibot.core.store.capture import GameInputs, capture
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.rederive import CannotRederive, rederive, why_not
from idleonwikibot.core.store.rederived_cache import STAMP, stamp
from idleonwikibot.core.store.release import (
    ReleaseError,
    _Applied,
    _Restore,
    format_version,
    next_version,
    read_fragment,
    read_versions,
    release,
)
from idleonwikibot.core.store.versions import LabelInUse, VersionLabel, VersionTable
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord
from idleonwikibot.repos._core.places import key_of

#: A real 1x1 PNG. Every check in here decodes rather than sniffing eight bytes,
#: because sniffing eight bytes is what let 16,232 unopenable files through.
PNG = (
    b"\x89PNG\r\n\x1a\n"
    b"\x00\x00\x00\rIHDR"
    b"\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00"
    b"\x1f\x15\xc4\x89"
)


def extract(sections_root: Path, version: str, sha256: str) -> None:
    """Write the one file `capture` insists on: a manifest naming the bundle hash.

    Kept local rather than imported from `test_archive`: `tests/` is not a
    package, so a cross-import gives the same file two module names and mypy
    refuses the whole run.
    """
    directory = sections_root / version
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "_manifest.json").write_text(
        json.dumps(
            full_manifest({
                "extracted_as": version,
                "source": f"{version}.js",
                "sha256": sha256,
                "extracted": 2,
                "sections": [{"name": "Table0", "status": "extracted", "entries": 1}],
            })
        ),
        encoding="utf-8",
    )


def archive_at(tmp_path: Path) -> Archive:
    return Archive(tmp_path / "archive")


# ----------------------------------------------------------------------
# the inputs
# ----------------------------------------------------------------------


def test_a_capture_archives_the_bundle_without_being_asked(tmp_path: Path) -> None:
    # There is deliberately no flag. Steam overwrites N.js in place, so an input
    # not kept on the day is gone -- and a flag is a thing to forget exactly once.
    bundle = b"var N = 1;"
    extract(tmp_path / "sections", "1.21", sha256=digest_of(bundle, 64))
    archive = archive_at(tmp_path)
    result = capture(
        archive,
        label="1.21",
        version="1.21",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
        inputs=GameInputs(bundle=bundle),
    )
    assert archive.has_bundle(result.entry.sha256)
    assert archive.read_bundle(result.entry.sha256) == bundle


def test_a_bundle_that_is_not_this_builds_is_refused(tmp_path: Path) -> None:
    # Archiving the installed bundle under an old build's identity would make
    # every later re-derivation answer about the wrong game.
    extract(tmp_path / "sections", "1.18", sha256="11" * 32)
    archive = archive_at(tmp_path)
    with pytest.raises(Exception, match="hashes to"):
        capture(
            archive,
            label="1.18",
            version="1.18",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
            inputs=GameInputs(bundle=b"some other build"),
        )
    assert not archive.has_bundle("11" * 32)


def test_an_archived_input_is_never_overwritten(tmp_path: Path) -> None:
    # It is the one thing here that cannot be made again, so a re-capture has no
    # business rewriting it -- not even with bytes it believes are identical.
    bundle = b"var N = 1;"
    sha = digest_of(bundle, 64)
    extract(tmp_path / "sections", "1.21", sha256=sha)
    archive = archive_at(tmp_path)
    assert archive.store_bundle(sha, bundle) is True
    before = archive.bundle_path(sha).stat().st_mtime_ns
    assert archive.store_bundle(sha, bundle) is False
    assert archive.bundle_path(sha).stat().st_mtime_ns == before


def test_a_capture_keeps_its_derived_artefacts_as_well(tmp_path: Path) -> None:
    # An inputs-only capture has no at-the-time record at all, so every
    # comparison touching it is re-derived by whatever code is current.
    bundle = b"var N = 1;"
    extract(tmp_path / "sections", "1.21", sha256=digest_of(bundle, 64))
    archive = archive_at(tmp_path)
    result = capture(
        archive,
        label="1.21",
        version="1.21",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
        inputs=GameInputs(bundle=bundle),
    )
    assert Artefact.MANIFEST in result.written
    assert archive.open(result.entry).holds(Artefact.MANIFEST)


def test_a_new_capture_is_filed_under_its_hash_not_its_label(tmp_path: Path) -> None:
    # The label used to be the directory name, which quietly made it identity:
    # there was then no way to rename a capture and no way to remove one.
    extract(tmp_path / "sections", "1.21", sha256="ab" * 32)
    archive = archive_at(tmp_path)
    result = capture(
        archive,
        label="1.21",
        version="1.21",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    assert result.entry.directory == "abababababab"
    assert (archive.root / "abababababab").is_dir()
    assert not (archive.root / "1.21").exists()


# ----------------------------------------------------------------------
# the version table
# ----------------------------------------------------------------------


def test_relabelling_touches_no_archived_byte(tmp_path: Path) -> None:
    extract(tmp_path / "sections", "1.21", sha256="ab" * 32)
    archive = archive_at(tmp_path)
    capture(
        archive,
        label="1.21",
        version="1.21",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    manifest = archive.root / "abababababab" / "manifest.json"
    before = manifest.stat().st_mtime_ns

    assert archive.relabel("1.21", "1.21b") == "abababababab"
    assert [e.label for e in archive.entries()] == ["1.21b"]
    assert manifest.stat().st_mtime_ns == before


def test_a_label_cannot_name_two_bundles(tmp_path: Path) -> None:
    table = VersionTable(tmp_path / "versions.toml")
    table.record(VersionLabel("aa" * 32, "1.21"))
    with pytest.raises(LabelInUse, match="already names"):
        table.record(VersionLabel("bb" * 32, "1.21"))


def test_a_recapture_does_not_undo_a_hand_corrected_label(tmp_path: Path) -> None:
    # The label is the one part of a capture a human curates. A second capture of
    # the same bundle must not quietly rename it back.
    #
    # The correction is `1.21a` rather than the `1.21-hotfix` this used: the
    # labelling scheme gives the first build of a release no letter and every
    # one after it a single letter, and
    # `VersionTable` now refuses anything else. The label here is incidental to
    # what the test asserts, so it moved to a valid one.
    table = VersionTable(tmp_path / "versions.toml")
    table.record(VersionLabel("aa" * 32, "1.21"))
    table.relabel("1.21", "1.21a")
    assert table.record(VersionLabel("aa" * 32, "1.21")) is False
    assert table.label_of("aa" * 32) == "1.21a"


def test_the_tables_comments_survive_a_relabel(tmp_path: Path) -> None:
    # Writes go against the file's text rather than through a parse-and-serialise
    # round trip, because in overrides/ the comments are half the content.
    path = tmp_path / "versions.toml"
    table = VersionTable(path)
    table.record(VersionLabel("aa" * 32, "1.21"))
    path.write_text(
        path.read_text(encoding="utf-8") + '# the wiki calls this one 1.21\n',
        encoding="utf-8",
    )
    table.relabel("1.21", "1.22")
    assert "# the wiki calls this one 1.21" in path.read_text(encoding="utf-8")
    assert table.label_of("aa" * 32) == "1.22"


def test_an_unlabelled_capture_shows_its_hash_rather_than_borrowing_a_name(
    tmp_path: Path,
) -> None:
    archive = archive_at(tmp_path)
    archive.write(
        [
            VersionEntry(
                sha256="cd" * 32,
                captured="2026-08-26 00:00:00",
                directory="cdcdcdcdcdcd",
                label="ignored -- the table is the authority",
            )
        ]
    )
    assert [entry.label for entry in archive.entries()] == ["cdcdcdcdcdcd"]


# ----------------------------------------------------------------------
# forget
# ----------------------------------------------------------------------


def test_forget_leaves_the_inputs_alone_by_default(tmp_path: Path) -> None:
    # An entry and a derived directory both regenerate from the bundle. The
    # bundle regenerates from nothing, so deleting it takes a separate word.
    bundle = b"var N = 1;"
    sha = digest_of(bundle, 64)
    extract(tmp_path / "sections", "1.21", sha256=sha)
    archive = archive_at(tmp_path)
    capture(
        archive,
        label="1.21",
        version="1.21",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
        inputs=GameInputs(bundle=bundle),
    )
    result = archive.forget("1.21")
    assert archive.entries() == []
    assert archive.has_bundle(sha) is True
    assert archive.bundle_path(sha) in result.kept


def test_forget_with_inputs_removes_them(tmp_path: Path) -> None:
    bundle = b"var N = 1;"
    sha = digest_of(bundle, 64)
    extract(tmp_path / "sections", "1.21", sha256=sha)
    archive = archive_at(tmp_path)
    capture(
        archive,
        label="1.21",
        version="1.21",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
        inputs=GameInputs(bundle=bundle),
    )
    archive.forget("1.21", inputs=True)
    assert archive.has_bundle(sha) is False


# ----------------------------------------------------------------------
# images
# ----------------------------------------------------------------------


def test_a_cached_image_opens_as_the_format_its_name_claims(tmp_path: Path) -> None:
    # Proved by reading the width and height out of the IHDR, not by checking
    # the first eight bytes: the bug this replaces wrote files whose first eight
    # bytes were exactly the tell.
    cache = ImageCache(tmp_path / "cache")
    packed = gzip.compress(PNG)
    digest = digest_of(packed, 16)
    assert cache.store(digest, ".png", packed) is True
    assert png_dimensions(cache.read(digest, ".png")) == (1, 1)


def test_bytes_that_are_not_this_asset_are_refused_before_being_unpacked(
    tmp_path: Path,
) -> None:
    # A caller with the wrong pak open would otherwise fill the cache with
    # perfectly plausible pictures under somebody else's hashes.
    cache = ImageCache(tmp_path / "cache")
    with pytest.raises(BlobMismatch, match="different build"):
        cache.store("0" * 16, ".png", gzip.compress(PNG))


def test_something_that_is_not_gzipped_is_passed_through_rather_than_assumed(
    tmp_path: Path,
) -> None:
    # The pak is free to store a file uncompressed, so the magic is checked.
    assert unpack(PNG) == PNG


def test_a_truncated_gzip_stream_raises_rather_than_returning_the_packed_bytes(
    tmp_path: Path,
) -> None:
    # Returning the compressed bytes on failure would put the original bug back,
    # quietly, which is the shape of the defect all of this exists to fix.
    with pytest.raises(NotAnImage):
        unpack(gzip.compress(PNG)[:12])


def test_an_image_is_written_under_its_display_name(tmp_path: Path) -> None:
    assets = [asset_record({"id": "assets/data/Ccards27.png", "kind": "IMAGE", "hash": "aa"})]
    result = export_images(
        assets,
        {"assets/data/Ccards27.png": "Owlio Card"},
        from_store({"assets/data/Ccards27.png": "aa"}, lambda _d, _s: PNG),
        tmp_path,
    )
    assert result.written == 1
    # `_loose/`, not the root: one `Ccards` file is a family of one, and a
    # family of one does not earn a directory.
    written = result.root / OTHER / LOOSE / "Owlio Card.png"
    assert png_dimensions(written.read_bytes()) == (1, 1)


def test_a_shared_display_name_is_disambiguated_by_the_internal_name(
    tmp_path: Path,
) -> None:
    # Measured on 1.20: 352 display names are shared by 1,566 images, and
    # `DONTFILL` alone covers 278. Writing them all to one filename would leave
    # 277 pictures silently overwritten.
    # A family with no group of its own, so this stays a test about naming.
    # `Ccards` would do as well but sits under `Cards/` in the shipped override
    # file, and an edit there should not break a test about disambiguation.
    assets = [
        asset_record({"id": f"assets/data/Zonk{n}.png", "kind": "IMAGE", "hash": "aa"})
        for n in (27, 28)
    ]
    names = {row.id: "DONTFILL" for row in assets}
    result = export_images(
        assets,
        names,
        from_store({row.id: "aa" for row in assets}, lambda _d, _s: PNG),
        tmp_path,
    )
    assert result.written == 2
    assert result.disambiguated == 2
    # Two members, so `Ccards` earns a directory -- and the disambiguation is
    # unchanged by that. Uniqueness stays global rather than per directory, so a
    # picture's name does not depend on how many siblings it happens to have.
    assert (result.root / OTHER / "Zonk" / "DONTFILL (Zonk27).png").is_file()
    assert (result.root / OTHER / "Zonk" / "DONTFILL (Zonk28).png").is_file()


def test_an_unnamed_image_falls_back_to_its_internal_name(tmp_path: Path) -> None:
    # 76.1% of images have no display name. The internal name is unique across
    # all 17,440, and it is what the game's own code calls the file. Inventing
    # something that reads better is a name nobody can look up.
    assets = [asset_record({"id": "assets/data/Ccards27.png", "kind": "IMAGE", "hash": "aa"})]
    result = export_images(
        assets,
        {},
        from_store({"assets/data/Ccards27.png": "aa"}, lambda _d, _s: PNG),
        tmp_path,
    )
    assert (result.root / OTHER / LOOSE / "Ccards27.png").is_file()


def test_an_image_that_cannot_be_read_is_recorded_rather_than_dropped(
    tmp_path: Path,
) -> None:
    # An image missing from the export with no reason given is indistinguishable
    # from one the game does not ship.
    def missing(_identifier: str) -> bytes:
        raise FileNotFoundError("not in any store")

    assets = [asset_record({"id": "assets/data/Ccards27.png", "kind": "IMAGE", "hash": "aa"})]
    result = export_images(assets, {}, missing, tmp_path)
    assert result.written == 0
    assert "assets/data/Ccards27.png" in result.skipped


# ----------------------------------------------------------------------
# the two hashes
# ----------------------------------------------------------------------


def test_a_repacked_file_is_not_reported_as_redrawn() -> None:
    # The packed hash covers the bytes the pak stores, so a build that
    # recompresses an untouched image at a different setting moves it. Reporting
    # that as a redraw would put art in a patch report that nobody drew.
    old = [asset_record({"id": "a.png", "kind": "IMAGE", "bytes": 9, "hash": "p1", "imageHash": "i1"})]
    new = [asset_record({"id": "a.png", "kind": "IMAGE", "bytes": 8, "hash": "p2", "imageHash": "i1"})]
    result = diff_assets(old, new)
    assert [c.id for c in result.repacked] == ["a.png"]
    assert result.redrawn == []


def test_a_real_redraw_is_still_reported_as_redrawn() -> None:
    old = [asset_record({"id": "a.png", "kind": "IMAGE", "bytes": 9, "hash": "p1", "imageHash": "i1"})]
    new = [asset_record({"id": "a.png", "kind": "IMAGE", "bytes": 9, "hash": "p2", "imageHash": "i2"})]
    result = diff_assets(old, new)
    assert [c.id for c in result.redrawn] == ["a.png"]
    assert result.repacked == []


def test_without_picture_hashes_a_repack_is_honestly_called_a_redraw() -> None:
    # Every capture up to 1.20 has packed hashes only. Nothing available can
    # separate the two cases there, so the report says so rather than guessing.
    old = [asset_record({"id": "a.png", "kind": "IMAGE", "bytes": 9, "hash": "p1"})]
    new = [asset_record({"id": "a.png", "kind": "IMAGE", "bytes": 8, "hash": "p2"})]
    result = diff_assets(old, new)
    assert result.image_hashed is False
    assert [c.id for c in result.redrawn] == ["a.png"]
    assert "recompressed" in result.render()


# ----------------------------------------------------------------------
# re-derivation
# ----------------------------------------------------------------------


def test_a_capture_with_no_bundle_says_so_rather_than_half_re_deriving(
    tmp_path: Path,
) -> None:
    # Re-deriving one side only would compare today's code against the old code
    # while claiming to have fixed exactly that.
    bundle = b"var N = 1;"
    for version, sha in (("1.20", digest_of(bundle, 64)), ("1.19", "ff" * 32)):
        extract(tmp_path / "sections", version, sha256=sha)
    archive = archive_at(tmp_path)
    capture(
        archive,
        label="1.19",
        version="1.19",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    capture(
        archive,
        label="1.20",
        version="1.20",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
        inputs=GameInputs(bundle=bundle),
    )
    old, new = archive.resolve_pair(None, None)
    reason = why_not(archive, [old, new])
    assert reason is not None
    assert "1.19 has no archived bundle" in reason


def test_a_report_states_which_artefacts_it_compared(tmp_path: Path) -> None:
    from idleonwikibot.core.store.report import AT_THE_TIME, REDERIVED, Changelog

    archive = archive_at(tmp_path)
    entry = VersionEntry(
        sha256="aa" * 32, captured="", directory="d", label="1.19"
    )
    version = archive.open(entry)
    assert AT_THE_TIME in Changelog(version, version).render()
    assert REDERIVED in Changelog(version, version, mode=REDERIVED).render()


def test_a_comparison_across_format_versions_warns_and_one_within_does_not(
    tmp_path: Path,
) -> None:
    # The format version's whole payoff. Two fields added to the card model
    # after a capture is archived make the next report say `CardRepo: +1 ~272`
    # when the game changed one card.
    from idleonwikibot.core.store.report import Changelog

    archive = archive_at(tmp_path)
    old = archive.open(
        VersionEntry(sha256="aa" * 32, captured="", directory="a", label="1.19")
    )
    new = archive.open(
        VersionEntry(
            sha256="bb" * 32, captured="", directory="b", label="1.20", format_version=1
        )
    )
    assert "format version 0 against 1" in (Changelog(old, new).format_warning() or "")
    assert Changelog(old, old).format_warning() is None


def test_a_re_derived_comparison_does_not_warn_about_format_versions(
    tmp_path: Path,
) -> None:
    # Re-derivation is the fix the warning points at, so a report that took it
    # has nothing left to warn about.
    from idleonwikibot.core.store.report import REDERIVED, Changelog

    archive = archive_at(tmp_path)
    old = archive.open(
        VersionEntry(sha256="aa" * 32, captured="", directory="a", label="1.19")
    )
    new = archive.open(
        VersionEntry(
            sha256="bb" * 32, captured="", directory="b", label="1.20", format_version=1
        )
    )
    assert Changelog(old, new, mode=REDERIVED).format_warning() is None


def test_provenance_survives_the_register(tmp_path: Path) -> None:
    # 1.19's data.json was re-derived by hand and the other three artefacts never
    # can be. A reader has to be able to tell, and index.json is where they look.
    archive = archive_at(tmp_path)
    archive.write(
        [
            VersionEntry(
                sha256="aa" * 32,
                captured="",
                directory="a",
                label="1.19",
                provenance={"data": "re-derived 2026-08-26"},
            )
        ]
    )
    read = archive.entries()[0]
    assert read.rederived == [Artefact.DATA]
    assert read.derived_from(Artefact.MANIFEST) is None


# ----------------------------------------------------------------------
# release
# ----------------------------------------------------------------------


def fragment(
    changes: Path,
    name: str,
    bump: str,
    format_changed: bool = False,
    renderer_changed: bool = False,
) -> Path:
    changes.mkdir(parents=True, exist_ok=True)
    path = changes / f"{name}.md"
    path.write_text(
        f"---\ntask: {name}\nbump: {bump}\nformat: "
        f"{'true' if format_changed else 'false'}\nrenderer: "
        f"{'true' if renderer_changed else 'false'}\n---\n- did a thing.\n",
        encoding="utf-8",
    )
    return path


def project(
    tmp_path: Path,
    version: str = "4.0.0",
    format_version: int = 0,
    renderer_version: int = 0,
) -> Path:
    path = tmp_path / "pyproject.toml"
    path.write_text(
        f'[tool.idleonwikibot]\nversion = "{version}"\n'
        f"# a comment the writer must not eat\nformat_version = {format_version}\n"
        f"renderer_version = {renderer_version}\n",
        encoding="utf-8",
    )
    return path


def releases(tmp_path: Path) -> Path:
    path = tmp_path / "RELEASES.md"
    path.write_text("# Releases\n\nPreamble.\n\n---\n\n## 4.0.0 — 2026-08-26\n\nThe rewrite.\n", encoding="utf-8")
    return path


def test_minor_beats_patch_across_fragments(tmp_path: Path) -> None:
    changes = tmp_path / "changes"
    fragment(changes, "16-a", "patch")
    fragment(changes, "17-b", "minor")
    result = release(
        root=tmp_path,
        changes=changes,
        releases=releases(tmp_path),
        pyproject=project(tmp_path),
        commit=False,
    )
    assert result.version == "4.1.0"


def test_the_format_counter_moves_only_when_a_fragment_says_so(tmp_path: Path) -> None:
    changes = tmp_path / "changes"
    fragment(changes, "16-a", "patch", format_changed=True)
    pyproject = project(tmp_path)
    result = release(
        root=tmp_path,
        changes=changes,
        releases=releases(tmp_path),
        pyproject=pyproject,
        commit=False,
    )
    assert (result.version, result.format_version) == ("4.0.1", 1)
    assert read_versions(pyproject) == ("4.0.1", 1, 0)
    # A fragment declaring only `format` leaves the renderer counter alone. The
    # two describe different things -- the shape of the exported data against
    # the spelling of the deciphered logic -- and a task routinely moves one
    # without the other.
    assert result.renderer_version == 0
    # The counters are independent: a patch release can bump the format.
    assert "a comment the writer must not eat" in pyproject.read_text(encoding="utf-8")


def test_the_new_entry_goes_above_the_old_ones(tmp_path: Path) -> None:
    changes = tmp_path / "changes"
    fragment(changes, "16-a", "minor")
    path = releases(tmp_path)
    release(
        root=tmp_path,
        changes=changes,
        releases=path,
        pyproject=project(tmp_path),
        commit=False,
    )
    text = path.read_text(encoding="utf-8")
    assert text.index("## 4.1.0") < text.index("## 4.0.0")
    assert "The rewrite." in text


def test_consumed_fragments_are_deleted(tmp_path: Path) -> None:
    changes = tmp_path / "changes"
    path = fragment(changes, "16-a", "minor")
    release(
        root=tmp_path,
        changes=changes,
        releases=releases(tmp_path),
        pyproject=project(tmp_path),
        commit=False,
    )
    assert not path.exists()


def test_release_refuses_an_empty_changes_directory(tmp_path: Path) -> None:
    # No fragments means nothing merged, and inventing a release is worse than
    # stopping.
    with pytest.raises(ReleaseError, match="nothing to release"):
        release(
            root=tmp_path,
            changes=tmp_path / "changes",
            releases=releases(tmp_path),
            pyproject=project(tmp_path),
            commit=False,
        )


def test_a_fragment_with_an_unknown_level_is_refused(tmp_path: Path) -> None:
    # Guessing a level is how a capability release gets filed as a patch.
    changes = tmp_path / "changes"
    changes.mkdir()
    (changes / "16-a.md").write_text(
        "---\ntask: 16\nbump: major\nformat: false\n---\n- a thing.\n", encoding="utf-8"
    )
    with pytest.raises(ReleaseError, match="must be one of"):
        read_fragment(changes / "16-a.md")


def test_a_fragment_with_no_bullets_is_refused(tmp_path: Path) -> None:
    changes = tmp_path / "changes"
    changes.mkdir()
    (changes / "16-a.md").write_text(
        "---\ntask: 16\nbump: patch\nformat: false\n---\n", encoding="utf-8"
    )
    with pytest.raises(ReleaseError, match="no changes"):
        read_fragment(changes / "16-a.md")


def test_the_readme_is_not_a_fragment(tmp_path: Path) -> None:
    changes = tmp_path / "changes"
    fragment(changes, "16-a", "patch")
    (changes / "README.md").write_text("how to write one\n", encoding="utf-8")
    result = release(
        root=tmp_path,
        changes=changes,
        releases=releases(tmp_path),
        pyproject=project(tmp_path),
        commit=False,
    )
    assert [f.name for f in result.fragments] == ["16-a"]
    assert (changes / "README.md").is_file()


def test_a_bullet_keeps_the_lines_that_continue_it(tmp_path: Path) -> None:
    # Taking only lines that *start* with a dash truncated every bullet to its
    # first line, and 4.1.0 went into RELEASES.md as a column of half-sentences.
    changes = tmp_path / "changes"
    changes.mkdir()
    (changes / "16-a.md").write_text(
        "---\ntask: 16\nbump: patch\nformat: false\n---\n"
        "- first line\n  and its continuation.\n"
        "- second bullet.\n"
        "\n"
        "Trailing prose, which is the worker's workings and not release notes.\n",
        encoding="utf-8",
    )
    bullets = read_fragment(changes / "16-a.md").bullets
    assert bullets == ["- first line\n  and its continuation.", "- second bullet."]


def test_major_never_moves() -> None:
    # 4 is the rewrite generation, not a semver slot. Burning it on the first
    # format change would throw away the identity the project is named for.
    assert next_version("4.9.3", "minor") == "4.10.0"
    assert next_version("4.9.3", "patch") == "4.9.4"

# ----------------------------------------------------------------------
# the release commit
#
# These drive a real git repository rather than a patched `subprocess`. The
# fault they cover is that the real process-creation call refuses the
# arguments, and a test that patches the call away tests the patch.
# ----------------------------------------------------------------------

#: What Windows will accept on a command line, in characters. A release entry
#: passes it on its own, which is why the message is handed over on stdin.
ARGUMENT_LIMIT = 32_767


def git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", *args], cwd=root, capture_output=True, text=True, check=True
    )
    return done.stdout


def repository(tmp_path: Path, bullets: int = 1) -> tuple[Path, Path]:
    """A git repository holding a project, a history and one fragment, committed.

    The identity and the signing setting are local rather than inherited: a
    maintainer with `commit.gpgsign` on would otherwise have every check in here
    fail on their machine and nowhere else.
    """
    root = tmp_path / "repo"
    root.mkdir(parents=True, exist_ok=True)
    project(root, version="4.61.0")
    (root / "RELEASES.md").write_text(
        "# Releases\n\n---\n\n## 4.61.0 — 2026-09-05\n\n- the one before.\n",
        encoding="utf-8",
    )
    changes = root / "changes"
    changes.mkdir()
    body = "\n".join(
        f"- bullet {n}, of the length these run to in practice, naming what was "
        f"measured and what it came out at."
        for n in range(bullets)
    )
    (changes / "79-a-long-note.md").write_text(
        f"---\ntask: 79\nbump: patch\nformat: false\nrenderer: false\n---\n{body}\n",
        encoding="utf-8",
    )
    for args in (
        ("init", "-q"),
        ("config", "user.email", "t@example.com"),
        ("config", "user.name", "A Tester"),
        ("config", "commit.gpgsign", "false"),
        ("add", "-A"),
        ("commit", "-qm", "before the release"),
    ):
        git(root, *args)
    return root, changes


def recorded_message(root: Path) -> bytes:
    """The message of the commit at HEAD, exactly as git stored it."""
    done = subprocess.run(
        ["git", "cat-file", "commit", "HEAD"], cwd=root, capture_output=True, check=True
    )
    return done.stdout.split(b"\n\n", 1)[1]


def refuse_to_commit(root: Path) -> Path:
    """A `pre-commit` hook that says no -- a real git refusal, not a patched call."""
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text("#!/bin/sh\necho 'the hook says no' >&2\nexit 1\n", encoding="utf-8")
    return hook


def test_a_release_note_too_long_for_a_command_line_still_commits(
    tmp_path: Path,
) -> None:
    # A message on argv stops the process from starting at all, and the release
    # has written every one of its files by then. Notes only get longer.
    root, changes = repository(tmp_path, bullets=733)
    result = release(
        root=root,
        changes=changes,
        releases=root / "RELEASES.md",
        pyproject=root / "pyproject.toml",
        commit=True,
    )
    message = recorded_message(root)
    assert len(message) > ARGUMENT_LIMIT
    assert result.committed == git(root, "rev-parse", "--short", "HEAD").strip()
    assert message.startswith(b"Release 4.61.1\n\n- bullet 0,")
    assert not git(root, "status", "--porcelain").strip()


def test_the_commit_reads_as_a_subject_a_blank_line_and_the_body(
    tmp_path: Path,
) -> None:
    # Handing the message over on stdin has to record the same bytes as two -m
    # arguments did, which is what `git commit -m subject -m body` writes here.
    root, changes = repository(tmp_path, bullets=2)
    release(
        root=root,
        changes=changes,
        releases=root / "RELEASES.md",
        pyproject=root / "pyproject.toml",
        commit=True,
    )
    ours = recorded_message(root)

    old = tmp_path / "old"
    old.mkdir()
    (old / "a.txt").write_text("x\n", encoding="utf-8")
    for args in (
        ("init", "-q"),
        ("config", "user.email", "t@example.com"),
        ("config", "user.name", "A Tester"),
        ("config", "commit.gpgsign", "false"),
        ("add", "-A"),
    ):
        git(old, *args)
    subject, separator, body = ours.decode("utf-8").partition("\n\n")
    assert separator, "the recorded message has no blank line between the two"
    git(old, "commit", "-m", subject, "-m", body.rstrip("\n"))
    assert ours == recorded_message(old)


def test_a_commit_git_refuses_leaves_nothing_half_applied(tmp_path: Path) -> None:
    # The half-done state is the fault, not the exception: three files written,
    # none committed, and a traceback about a filename saying none of it.
    root, changes = repository(tmp_path, bullets=733)
    was = {
        path: path.read_bytes()
        for path in (
            root / "pyproject.toml",
            root / "RELEASES.md",
            changes / "79-a-long-note.md",
        )
    }
    head = git(root, "rev-parse", "HEAD").strip()
    refuse_to_commit(root)

    with pytest.raises(ReleaseError, match="Nothing was left applied"):
        release(
            root=root,
            changes=changes,
            releases=root / "RELEASES.md",
            pyproject=root / "pyproject.toml",
            commit=True,
        )
    assert {path: path.read_bytes() for path in was} == was
    assert git(root, "rev-parse", "HEAD").strip() == head
    assert not git(root, "status", "--porcelain").strip()


def test_a_release_that_could_not_commit_can_simply_be_run_again(
    tmp_path: Path,
) -> None:
    # The point of putting the files back. A run that stopped part-way would
    # leave the next one starting from a tree already carrying the new numbers,
    # and the dirty-tree check would then advise stashing the release away.
    root, changes = repository(tmp_path, bullets=733)
    hook = refuse_to_commit(root)
    with pytest.raises(ReleaseError):
        release(
            root=root,
            changes=changes,
            releases=root / "RELEASES.md",
            pyproject=root / "pyproject.toml",
            commit=True,
        )
    hook.unlink()
    result = release(
        root=root,
        changes=changes,
        releases=root / "RELEASES.md",
        pyproject=root / "pyproject.toml",
        commit=True,
    )
    assert result.version == "4.61.1"
    assert read_versions(root / "pyproject.toml")[0] == "4.61.1"
    assert not (changes / "79-a-long-note.md").exists()


def test_a_release_already_committed_is_reported_rather_than_undone(
    tmp_path: Path,
) -> None:
    # Undoing is only safe because git moves the ref last, so every refusal
    # leaves HEAD where it was. Something that fails *after* the commit -- a
    # run killed part-way -- must not have its files restored over the top of a
    # commit that holds them.
    root, changes = repository(tmp_path, bullets=2)
    applied = _Applied(
        written=(_Restore(root / "RELEASES.md", b"what it held before"),),
        head=git(root, "rev-parse", "HEAD").strip(),
        committing=True,
    )
    (root / "RELEASES.md").write_text("the released text\n", encoding="utf-8")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "Release 4.61.1")

    said = applied.undo(root)
    assert "nothing was undone" in said
    assert (root / "RELEASES.md").read_text(encoding="utf-8") == "the released text\n"


def test_a_capture_is_stamped_with_the_format_version(tmp_path: Path) -> None:
    # Without the stamp, the next model change produces another CardRepo +1 ~272
    # and somebody has to notice by eye.
    extract(tmp_path / "sections", "1.21", sha256="ab" * 32)
    archive = archive_at(tmp_path)
    result = capture(
        archive,
        label="1.21",
        version="1.21",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    stored = json.loads(archive.index_path.read_text(encoding="utf-8"))
    assert stored["versions"][0]["formatVersion"] == result.entry.format_version


def test_rederiving_a_capture_with_no_bundle_raises(tmp_path: Path) -> None:
    archive = archive_at(tmp_path)
    entry = VersionEntry(sha256="aa" * 32, captured="", directory="a", label="1.19")
    from idleonwikibot.core.store.rederive import rederive

    with pytest.raises(CannotRederive, match="nothing to rebuild from"):
        rederive(archive, entry, tmp_path / "cache")


def with_archived_bundle(tmp_path: Path) -> tuple[Archive, VersionEntry]:
    """An archive holding one bundle, and the entry naming it."""
    bundle = b"var N = 1;"
    sha = digest_of(bundle, 64)
    archive = archive_at(tmp_path)
    archive.store_bundle(sha, bundle)
    return archive, VersionEntry(
        sha256=sha, captured="2026-08-31", directory="a", label="1.21"
    )


def cached_rederivation(work: Path, made_by: VersionEntry | None) -> None:
    """Four artefacts in the cache, stamped by `made_by` or by nothing.

    Their contents are empty on purpose. The question the hit test answers is
    which run wrote them, and a check that read them would be answering a
    different one.
    """
    work.mkdir(parents=True, exist_ok=True)
    for artefact in Artefact:
        (work / artefact.filename).write_text("{}", encoding="utf-8")
    if made_by is not None:
        stamp(work, made_by)


def at_counters(monkeypatch: pytest.MonkeyPatch, shape: int, renderer: int) -> None:
    """Pin what this code claims to write, so the check is not the release's."""
    # Both modules: `rederive.behind` asks these of a capture and
    # `rederived_cache.stale` asks them of what a previous run left on disk.
    for where in ("rederive", "rederived_cache"):
        monkeypatch.setattr(
            f"idleonwikibot.core.store.{where}.format_version", lambda: shape
        )
        monkeypatch.setattr(
            f"idleonwikibot.core.store.{where}.renderer_version", lambda: renderer
        )


def without_the_pipeline(monkeypatch: pytest.MonkeyPatch) -> list[Path]:
    """Record which entry the pipeline was asked to rebuild, and build none.

    The entry, not the directory: a build happens in a sibling and takes the
    entry's name by rename once it is whole, so what the pipeline is handed is
    never the entry itself. Which capture was rebuilt is the subject here.
    """
    built: list[Path] = []

    def record(
        archive: Archive, entry: VersionEntry, into: Path, progress: object
    ) -> None:
        built.append(into.with_name(into.name.split(".", 1)[0]))
        into.mkdir(parents=True, exist_ok=True)

    monkeypatch.setattr("idleonwikibot.core.store.rederive._run_pipeline", record)
    return built


def test_a_cache_entry_made_by_an_older_renderer_is_not_served(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The cache is keyed on the bundle hash, which says what went into the
    # pipeline and nothing about what came out. Serving an older renderer's text
    # puts back the distortion automatic re-derivation exists to remove, and says
    # "already re-derived" while doing it.
    at_counters(monkeypatch, shape=6, renderer=2)
    built = without_the_pipeline(monkeypatch)
    archive, entry = with_archived_bundle(tmp_path)
    work = tmp_path / "cache" / entry.short_hash
    cached_rederivation(work, replace(entry, format_version=6, renderer_version=1))
    said: list[str] = []

    result = rederive(archive, entry, tmp_path / "cache", said.append)

    assert result.rebuilt
    assert built == [work]
    assert "renderer 1, and this is renderer 2" in " ".join(said)


def test_a_cache_entry_that_records_nothing_is_not_served(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Every entry the cache held before it was stamped records nothing. Reading
    # that as this code's costs a reader a wrong number; reading it as unknown
    # costs one rebuild, once.
    at_counters(monkeypatch, shape=6, renderer=2)
    built = without_the_pipeline(monkeypatch)
    archive, entry = with_archived_bundle(tmp_path)
    work = tmp_path / "cache" / entry.short_hash
    cached_rederivation(work, None)
    said: list[str] = []

    result = rederive(archive, entry, tmp_path / "cache", said.append)

    assert result.rebuilt
    assert built == [work]
    assert "does not record what made it" in " ".join(said)
    # Stamped on the way out, so the next run is the directory listing again.
    stamped = json.loads((work / STAMP).read_text(encoding="utf-8"))
    assert (stamped["formatVersion"], stamped["rendererVersion"]) == (6, 2)


def test_a_cache_entry_this_code_made_is_served_without_rebuilding(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The cache is the difference between a directory listing and the whole
    # pipeline over 23.5 MB of JavaScript. A hit test that rebuilds more than it
    # must has made the tool slow in order to remove a wrong number, which is two
    # defects rather than one.
    at_counters(monkeypatch, shape=6, renderer=2)
    built = without_the_pipeline(monkeypatch)
    archive, entry = with_archived_bundle(tmp_path)
    work = tmp_path / "cache" / entry.short_hash
    cached_rederivation(work, replace(entry, format_version=6, renderer_version=2))
    said: list[str] = []

    result = rederive(archive, entry, tmp_path / "cache", said.append)

    assert not result.rebuilt
    assert built == []
    assert "already re-derived by format 6, renderer 2" in " ".join(said)


def test_a_legacy_register_row_still_reads(tmp_path: Path) -> None:
    # An older index names its directory by label and
    # carries no `directory` key. Reading that shape rather than migrating it is
    # what lets an older archive still answer.
    archive = archive_at(tmp_path)
    archive.root.mkdir(parents=True)
    archive.index_path.write_text(
        json.dumps(
            {
                "versions": [
                    {"label": "1.18", "sha256": "cc" * 32, "captured": "2026-08-24"}
                ]
            }
        ),
        encoding="utf-8",
    )
    entry = archive.entries()[0]
    assert (entry.directory, entry.label, entry.format_version) == ("1.18", "1.18", 0)


def test_a_conflicting_label_is_refused_by_the_table_not_the_register(
    tmp_path: Path,
) -> None:
    for version, sha in (("a", "11" * 32), ("b", "22" * 32)):
        extract(tmp_path / "sections", version, sha256=sha)
    archive = archive_at(tmp_path)
    capture(
        archive,
        label="1.21",
        version="a",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    with pytest.raises(LabelConflict, match="already names"):
        capture(
            archive,
            label="1.21",
            version="b",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )


# ----------------------------------------------------------------------
# the image layout


def _png_assets(*names: str) -> list[AssetRecord]:
    return [asset_record({"id": f"assets/data/{name}.png", "kind": "IMAGE", "hash": "aa"}) for name in names]


def _export(assets: list[AssetRecord], destination: Path) -> ImageExport:
    ids = {row.id: "aa" for row in assets}
    return export_images(
        assets, {}, from_store(ids, lambda _d, _s: PNG), destination
    )


def test_a_family_of_two_gets_a_directory_and_a_family_of_one_does_not(
    tmp_path: Path,
) -> None:
    # 2,377 of the game's 3,284 families have exactly one member. A directory
    # each would be 2,377 folders holding one picture, which is a worse flat
    # directory rather than a better one.
    result = _export(_png_assets("UISkillIcon0", "UISkillIcon1", "Alone3"), tmp_path)
    assert (result.root / OTHER / "UISkillIcon" / "UISkillIcon0.png").is_file()
    assert (result.root / OTHER / "UISkillIcon" / "UISkillIcon1.png").is_file()
    assert (result.root / OTHER / LOOSE / "Alone3.png").is_file()
    assert result.directories == 1
    assert result.loose == 1


def test_an_image_with_no_trailing_number_has_no_family(tmp_path: Path) -> None:
    # 1,945 images are like this, and they are not one family called "".
    result = _export(_png_assets("Loading", "Splash"), tmp_path)
    assert (result.root / OTHER / LOOSE / "Loading.png").is_file()
    assert (result.root / OTHER / LOOSE / "Splash.png").is_file()
    assert result.directories == 0


def test_a_family_whose_pictures_all_fail_leaves_no_empty_directory(
    tmp_path: Path,
) -> None:
    # An empty folder named for a family reads as "exported, nothing in it",
    # which is indistinguishable from a family the game does not ship.
    def missing(_identifier: str) -> bytes:
        raise FileNotFoundError("not in any store")

    assets = _png_assets("Ghost0", "Ghost1")
    result = export_images(assets, {}, missing, tmp_path)
    assert result.written == 0
    assert result.directories == 0
    assert not (result.root / OTHER / "Ghost").exists()


def test_two_families_may_not_land_in_one_directory(tmp_path: Path) -> None:
    # Cannot happen from the game's data -- these come from filenames the
    # filesystem already holds -- but putting one family's pictures in another's
    # folder is not something to find out from a wrong picture on a wiki.
    from idleonwikibot.core.export import images as module

    # Both sanitise to `A_b`: the illegal characters map to the same "_".
    assets = _png_assets("A:b0", "A:b1", "A?b0", "A?b1")
    with pytest.raises(ValueError, match="both want the directory"):
        module._folders(assets, {})


# ----------------------------------------------------------------------
# the reconciliation
# ----------------------------------------------------------------------


def test_a_renamed_image_is_findable_through_the_index(tmp_path: Path) -> None:
    # This is the bug the index exists for. 631 sprite atlases looked lost
    # because `background-228-0.png` is written as `Beach.png`, and no count can
    # see a rename: 15,196 written against 17,440 - 2,244 reconciles perfectly
    # while the file is unfindable.
    assets = [asset_record({"id": "assets/graphics/1x/background-228-0.png", "kind": "IMAGE"})]
    result = export_images(
        assets,
        {"assets/graphics/1x/background-228-0.png": "Beach"},
        from_store({"assets/graphics/1x/background-228-0.png": "aa"}, lambda _d, _s: PNG),
        tmp_path,
    )
    written = result.placed["assets/graphics/1x/background-228-0.png"]
    assert written.endswith("Beach.png")
    assert (result.root / written).is_file()
    index = json.loads((result.root / INDEX).read_text(encoding="utf-8"))
    assert index["written"]["assets/graphics/1x/background-228-0.png"] == written


def test_the_index_accounts_for_a_1x_copy_and_an_unreadable_file(
    tmp_path: Path,
) -> None:
    # Excluded and skipped are different claims: one says the export chose not
    # to write this, the other says it could not. An image in neither list and
    # not on disk is the state that used to be invisible.
    def only_the_first(identifier: str) -> bytes:
        if identifier.endswith("Broken.png"):
            raise FileNotFoundError("not in any store")
        return PNG

    assets = _png_assets("Copper", "Copper_x1", "Broken", "W7item0_x1")  # the last ships only at 1x: its picture
    result = export_images(assets, {}, only_the_first, tmp_path)
    index = json.loads((result.root / INDEX).read_text(encoding="utf-8"))
    assert index["catalogued"] == 4
    assert "assets/data/Copper.png" in index["written"]
    assert "assets/data/Copper_x1.png" in result.excluded and "assets/data/W7item0_x1.png" in result.placed
    assert "assets/data/Broken.png" in index["skipped"]


def test_two_pictures_wanting_one_path_is_refused_rather_than_counted(
    tmp_path: Path,
) -> None:
    # The failure arithmetic cannot see: one file overwrites another, the
    # totals stay right, and a picture is gone. Three of these happened for real
    # on 1.20 before the filename check was case-folded.
    result = ImageExport(root=tmp_path)
    result.placed = {"assets/data/A.png": "_other/_loose/x.png",
                     "assets/data/B.png": "_other/_loose/x.png"}
    with pytest.raises(Unreconciled, match="written more than once"):
        result.reconcile(["assets/data/A.png", "assets/data/B.png"])


def test_a_catalogued_image_in_none_of_the_three_lists_is_refused() -> None:
    # "Where did this go?" must have an answer for every catalogued image, or
    # the report is back to being a set of numbers that happen to add up.
    result = ImageExport(root=Path("images"))
    result.placed = {"assets/data/A.png": "_other/_loose/A.png"}
    with pytest.raises(Unreconciled, match="unaccounted for"):
        result.reconcile(["assets/data/A.png", "assets/data/B.png"])


def test_a_second_copy_the_game_spells_differently_is_left_out(
    tmp_path: Path,
) -> None:
    """The `Cards*` families are the 1x version of `2Cards*`, and the game is
    simply inconsistent about saying so.

    Nothing in either filename says so, so this cannot be a rule over the
    names. It is written down, and the index says which of the two spellings
    left a picture out, because "1x copy" against `CardsA0.png` would otherwise
    read as a claim about its name.
    """
    assets = _png_assets("CardsA0", "2CardsA0", "CardsBorder1")
    result = export_images(assets, {}, lambda _i: PNG, tmp_path)
    assert "assets/data/CardsA0.png" in result.excluded
    assert "scale_families" in result.excluded["assets/data/CardsA0.png"]
    # The full-size copy and a family that merely starts the same way both stay.
    assert "assets/data/2CardsA0.png" in result.placed
    assert "assets/data/CardsBorder1.png" in result.placed


def test_an_item_picture_is_filed_under_the_items_own_type(tmp_path: Path) -> None:
    """An item's category is its own type field, where it has one.

    It is nice -- already title-cased and already the words a player uses -- so
    `Item/` becomes a hundred readable folders rather than 2,119 files in one.
    Read from the archived export, so it answers for a capture whose sections
    are long gone.
    """
    directory = tmp_path / "capture"
    directory.mkdir(parents=True)
    (directory / Artefact.DATA.filename).write_text(
        json.dumps(
            {
                key_of("AssetRepo"): {
                    "assets/data/EquipmentHats1.png": {
                        "name": "EquipmentHats1",
                        "namedBy": "Item",
                    },
                    "assets/data/Nameless.png": {
                        "name": "Nameless",
                        "namedBy": "Item",
                    },
                },
                key_of("ItemDetailRepo"): {"EquipmentHats1": {"Type": "Helmet"}},
            }
        ),
        encoding="utf-8",
    )
    entry = VersionEntry(
        sha256="a" * 64,
        captured="2026-08-26 00:00:00",
        directory="c",
        label="1.20a",
    )
    categories = ArchivedVersion(entry=entry, directory=directory).asset_categories()
    assert categories["assets/data/EquipmentHats1.png"] == Category("Items", "Helmet")
    # An item the table has no type for keeps `Item/` itself. Inventing a folder
    # would be a claim the data does not make.
    assert categories["assets/data/Nameless.png"] == Category("Items", "")


def test_the_renderer_counter_moves_only_when_a_fragment_says_so(
    tmp_path: Path,
) -> None:
    # The hole this counter fills: Tasks A33 and A37 changed how every rule is
    # written and changed no exported key, so both shipped `format: false` and
    # the shape warning never fired. The next changelog reported 247 changed
    # rules against a true 20 and a reader carried the 247 forward as the
    # game's. A renderer change has to be declarable on its own.
    changes = tmp_path / "changes"
    fragment(changes, "16-a", "patch", renderer_changed=True)
    pyproject = project(tmp_path)
    result = release(
        root=tmp_path,
        changes=changes,
        releases=releases(tmp_path),
        pyproject=pyproject,
        commit=False,
    )

    assert (result.renderer_version, result.previous_renderer) == (1, 0)
    assert result.renderer_bumped
    # ... and it did not drag the shape counter along with it.
    assert result.format_version == 0
    assert read_versions(pyproject) == ("4.0.1", 0, 1)


def test_a_fragment_declaring_neither_moves_neither_counter(tmp_path: Path) -> None:
    changes = tmp_path / "changes"
    fragment(changes, "16-a", "patch")
    pyproject = project(tmp_path, format_version=6, renderer_version=3)
    result = release(
        root=tmp_path,
        changes=changes,
        releases=releases(tmp_path),
        pyproject=pyproject,
        commit=False,
    )

    assert (result.format_version, result.renderer_version) == (6, 3)
    assert read_versions(pyproject) == ("4.0.1", 6, 3)


# ----------------------------------------------------------------------
# a build is read at the shape today's code gives it


def extracted_sections(directory: Path, at_format: int | None) -> None:
    """A directory of sections claiming to have been extracted at `at_format`."""
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "Cards.json").write_text("{}", encoding="utf-8")
    recorded: dict[str, object] = {"extracted_as": directory.name, "source": "a bundle"}
    if at_format is not None:
        recorded["format_version"] = at_format
    (directory / MANIFEST).write_text(json.dumps(recorded), encoding="utf-8")


def without_extracting(monkeypatch: pytest.MonkeyPatch) -> list[Path]:
    """Record which directories would have been re-extracted, and extract none."""
    done: list[Path] = []

    def record(source: object, version: str, output_root: Path, **_: object) -> None:
        done.append(output_root / version)

    monkeypatch.setattr("idleonwikibot.core.cli.resolve.extract_bundle", record)
    return done


def registered(archive: Archive, entry: VersionEntry) -> None:
    """Put the entry in the archive's own register, so a label resolves to it."""
    archive.record(entry)


def test_sections_this_code_extracted_are_read_as_they_stand(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The whole point of recording what extracted a directory is that an
    # unchanged one costs nothing. A check that re-extracts more than it must
    # has made the tool slow in order to remove a wrong number, which is two
    # defects rather than one.
    archive, entry = with_archived_bundle(tmp_path)
    registered(archive, entry)
    done = without_extracting(monkeypatch)
    root = tmp_path / "sections"
    extracted_sections(root / entry.label, format_version())

    directory, resolution = sections_for(archive, entry.label, root)

    assert directory == root / entry.label
    assert resolution.label == entry.label
    assert done == []


def test_sections_extracted_at_an_older_format_are_rebuilt_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # A command that takes a version reads the build at the current format,
    # even when that means re-extracting -- and says so before it starts, in
    # the block a fallback is announced in.
    archive, entry = with_archived_bundle(tmp_path)
    registered(archive, entry)
    done = without_extracting(monkeypatch)
    root = tmp_path / "sections"
    extracted_sections(root / entry.label, format_version() - 1)

    directory, _ = sections_for(archive, entry.label, root)

    assert directory == root / entry.label
    assert done == [root / entry.label]
    said = capsys.readouterr().err
    assert f"was extracted at format {format_version() - 1}" in said
    assert "Re-extracting" in said


def test_sections_recording_nothing_are_rebuilt_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # Every directory extracted before the version was recorded records
    # nothing, and unknown is not current.
    archive, entry = with_archived_bundle(tmp_path)
    registered(archive, entry)
    done = without_extracting(monkeypatch)
    root = tmp_path / "sections"
    extracted_sections(root / entry.label, None)

    sections_for(archive, entry.label, root)

    assert done == [root / entry.label]
    assert "at format (unrecorded)" in capsys.readouterr().err


def test_sections_nothing_can_rebuild_are_read_and_labelled(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # No archived bundle, so the old shape is all there is. Refusing would leave
    # a reader with nothing where they could have had something clearly labelled.
    archive = archive_at(tmp_path)
    done = without_extracting(monkeypatch)
    root = tmp_path / "sections"
    extracted_sections(root / "1.21", format_version() - 1)

    directory, _ = sections_for(archive, "1.21", root)

    assert directory == root / "1.21"
    assert done == []
    assert "read as it stands" in capsys.readouterr().err
