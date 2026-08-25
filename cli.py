"""Command line entry point.

3.0 was driven by editing ``main.py``, ``compare.py`` and ``testing.py`` by hand
before each run, which meant the version numbers lived in source control history
rather than in the command you typed. Here everything is an argument.

The bundle is read straight out of the Steam install by default, so there is no
copy-it-out-of-the-asar step. 3.0 needed the file extracted by hand, dropped in the
project root, and run through prettier first.

On patch day there is one command, ``update``: it reads the installed build, runs
the whole pipeline over it, files the result in the archive, and prints what
changed since the last capture. Everything else is that flow taken apart.

Examples::

    python -m cli update --label 1.20           # patch day, start to finish
    python -m cli archive list                  # what has been captured
    python -m cli changelog                     # re-read the last two captures

    python -m cli game                          # what is installed
    python -m cli extract --version 1.19        # read from the Steam install
    python -m cli extract N.js --version 1.19   # or from an explicit file
    python -m cli export --version 1.19         # models -> exported/
    python -m cli sections --version 1.19 --failed
    python -m cli sections-diff 1.18 1.19        # what the bundle gained
    python -m cli data-diff 1.18 1.19            # which rows and fields moved
    python -m cli logic-diff 1.18 1.19           # which rules changed
    python -m cli assets-diff 1.18 1.19          # what art changed
    python -m cli logic --version 1.19                          # what logic exists
    python -m cli logic --version 1.19 ArbitraryCode             # its branches
    python -m cli logic --version 1.19 ArbitraryCode CrystalSpawn
    python -m cli logic --version 1.19 --markdown   # -> exported/1.19/logic/
    python -m cli app                               # the changelog, rules and data, in a browser
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any

from app.server import serve
from diff.assets import diff_asset_versions
from diff.data import diff_exports
from diff.logic import diff_logic_versions
from diff.sections import diff_versions
from export.run import export_all
from export.validate import compare_repo, render
from extract.manifest import read_manifest
from extract.pak import PakError, load_pak
from extract.runner import extract_bundle
from extract.source import BUNDLE_PATH, GameNotFound, find_game, load_bundle
from logic.markdown import write_all
from logic.report import Decipherer
from logic.residue import RESIDUE_FILE
from repos.registry import all_repositories
from repos.version import Version
from store.archive import ARCHIVE_ROOT, Archive, LabelConflict, MissingArtefact
from store.blobs import ImageCache
from store.capture import CaptureError, GameInputs, capture, identify
from store.entry import Artefact
from store.images import NoPictures, export_version_images
from store.rederive import CannotRederive, rederive_pair
from store.release import ReleaseError, release
from store.report import AT_THE_TIME, REDERIVED, build_changelog, write_markdown
from store.update import CHANGELOG_ROOT, run_update

SECTIONS_ROOT = Path(__file__).parent / "sections"
EXPORTED_ROOT = Path(__file__).parent / "exported"


def _add_common(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--sections-root",
        type=Path,
        default=SECTIONS_ROOT,
        help="Directory holding one subdirectory of extracted JSON per version.",
    )


def command_extract(args: argparse.Namespace) -> int:
    if args.bundle is not None and not args.bundle.is_file():
        print(f"error: no such file: {args.bundle}", file=sys.stderr)
        return 2
    try:
        source = load_bundle(args.bundle, args.game_dir)
    except GameNotFound as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    # The blob beside the bundle holds Stencyl's resource table, which is what
    # names `sprite-673-54.png`. Its absence costs those names, nothing else.
    pak = None
    pak_error = None
    try:
        pak = load_pak(path=args.pak)
    except (PakError, GameNotFound) as error:
        pak_error = error

    started = time.monotonic()
    report = extract_bundle(source, args.version, args.sections_root, pak=pak)
    elapsed = time.monotonic() - started

    print(f"{source.origin}")
    print(f"  -> {args.sections_root / args.version}")
    print(f"  bundle sha256     : {source.short_hash}")
    if source.build_id:
        print(f"  steam build       : {source.build_id}")
    print(f"  definitions found : {report.total_definitions}")
    print(f"  data candidates   : {report.candidates}")
    print(f"  extracted         : {report.extracted}")
    print(f"  empty (skipped)   : {report.empty}")
    print(f"  not data          : {report.failed}")
    if pak_error is not None:
        print(f"  assets            : not named ({pak_error})")
    print(f"  elapsed           : {elapsed:.1f}s")
    return 0


def command_export(args: argparse.Namespace) -> int:
    try:
        version = Version(args.version, args.sections_root, strict=args.strict)
    except FileNotFoundError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    root = args.exported_root / args.version
    summary = export_all(
        version, root, only=args.only, typescript=not args.no_typescript
    )
    for repo in summary.built:
        print(f"  {repo.name:26} {repo.rows:5} rows  {repo.keyed:5} keyed")

    print()
    print(f"{len(summary.built)} repositories -> {root}  ({summary.files} files)")
    if summary.absent:
        print(
            f"{len(summary.absent)} not in {args.version}: "
            f"{', '.join(sorted(summary.absent))}"
        )
    if version.warnings:
        print()
        print(version.warning_summary())
    return 0


def command_validate(args: argparse.Namespace) -> int:
    if not args.reference.is_dir():
        print(f"error: no 3.0 export at {args.reference}", file=sys.stderr)
        return 2
    version = Version(args.version)
    new_root = args.exported_root / args.version

    results = []
    for repo_class in all_repositories():
        if not repo_class(version).sections_present():
            continue
        repo_class.load(version)
        results.append(
            compare_repo(
                repo_class.__name__, repo_class.category, args.reference, new_root
            )
        )
    print(render(results))
    differing = [r for r in results if r.status == "differs"]
    return 1 if (args.strict and differing) else 0


def command_logic(args: argparse.Namespace) -> int:
    try:
        # An explicit bundle is how an older version gets deciphered: its rules
        # have to be written out while its bundle is still to hand, because
        # `logic-diff` compares the saved rules rather than re-reading a bundle
        # that may no longer exist.
        bundle = args.bundle.read_bytes() if args.bundle else None
        decipherer = Decipherer(args.version, bundle)
    except (GameNotFound, FileNotFoundError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    if "--markdown" in sys.argv:
        destination = args.markdown or (EXPORTED_ROOT / args.version / "logic")
        written = write_all(args.version, destination, decipherer)
        print(f"wrote {len(written)} pages to {destination}")
        print(f"  index: {written[0]}")
        flagged = json.loads(
            (destination / RESIDUE_FILE).read_text(encoding="utf-8")
        )
        # Reported like the extraction run reports its problems: a bad row does not
        # sink the build, but the count is never left silent (decision 41).
        print(f"  engine residue    : {len(flagged)} rules still carry it")
        return 0

    if args.function is None:
        rows = decipherer.names()
        for name, count in rows:
            print(f"  {name:34} {count:4} branches")
        print()
        print(
            f"{len(rows)} logic functions, "
            f"{sum(count for _, count in rows)} named branches"
        )
        return 0

    try:
        if args.branch is None:
            if args.all:
                for item in decipherer.decipher_all(args.function):
                    print(item.render())
                    print()
                return 0
            for branch in decipherer.keys(args.function):
                print(f"  {branch.key:38} {branch.size:7} chars")
            return 0
        print(decipherer.decipher(args.function, args.branch).render())
    except KeyError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


def command_sections(args: argparse.Namespace) -> int:
    manifest_path = args.sections_root / args.version / "_manifest.json"
    if not manifest_path.is_file():
        print(f"error: no manifest at {manifest_path}", file=sys.stderr)
        return 2
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    wanted = "failed" if args.failed else "extracted"
    rows = [
        section for section in manifest["sections"] if section["status"] == wanted
    ]
    if args.match:
        rows = [row for row in rows if args.match.lower() in row["name"].lower()]

    for row in rows:
        if args.failed:
            print(f"{row['name']:44} {row['error']}")
        else:
            print(f"{row['name']:44} {row['entries']:>6} entries")
    print(f"\n{len(rows)} section(s) with status {wanted!r}")
    return 0


def command_sections_diff(args: argparse.Namespace) -> int:
    try:
        result = diff_versions(
            args.old, args.new, args.sections_root, args.size_threshold
        )
    except FileNotFoundError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(result.render())
    return 1 if args.strict and result.needs_attention else 0


def command_assets_diff(args: argparse.Namespace) -> int:
    try:
        result = diff_asset_versions(
            args.old, args.new, args.sections_root, args.exported_root
        )
    except FileNotFoundError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(result.render(args.limit))
    return 1 if args.strict and result.needs_attention else 0


def command_logic_diff(args: argparse.Namespace) -> int:
    try:
        result = diff_logic_versions(args.old, args.new, args.exported_root)
    except FileNotFoundError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(
        result.render(
            args.limit, args.context, bodies=not args.names_only, full=args.full
        )
    )
    return 1 if args.strict and result.needs_attention else 0


def command_data_diff(args: argparse.Namespace) -> int:
    try:
        result = diff_exports(args.old, args.new, args.exported_root, args.only)
    except FileNotFoundError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(result.render(args.limit, fields=not args.names_only))
    return 1 if args.strict and result.needs_attention else 0


def command_update(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        result = run_update(
            label=args.label,
            archive=archive,
            sections_root=args.sections_root,
            exported_root=args.exported_root,
            bundle=args.bundle,
            game_dir=args.game_dir,
            pak_path=args.pak,
            changelog_root=args.changelog_root,
            force=args.force,
            progress=lambda step: print(f"  {step} ...", flush=True),
        )
    except (GameNotFound, CaptureError, LabelConflict, FileNotFoundError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    if result.already is not None:
        entry = result.already
        print(
            f"already captured as {entry.label} ({entry.short_hash}, "
            f"captured {entry.captured})"
        )
        print("Nothing was rebuilt. Pass --force to do it anyway.")
        return 0

    assert result.report is not None and result.captured is not None
    print()
    print(f"{result.source.origin}")
    print(f"  bundle sha256     : {result.source.short_hash}")
    if result.source.build_id:
        print(f"  steam build       : {result.source.build_id}")
    print(f"  sections          : {result.report.extracted}")
    if result.export is not None:
        print(f"  repositories      : {len(result.export.built)}")
    print(f"  logic pages       : {result.rules}")
    print()
    print(result.captured.render())
    print()

    if result.changelog is None:
        print(result.no_changelog)
        return 0
    print(result.changelog.render())
    print(f"written to {result.page}")
    return 1 if args.strict and result.changelog.needs_attention else 0


def command_archive_list(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    entries = archive.entries()
    if not entries:
        print(f"Nothing captured yet in {args.archive_root}.")
        print("Capture what is already extracted:")
        print("    python -m cli archive capture --version 1.19")
        return 0
    print(
        f"{'label':<8} {'bundle':<12}  {'steam':<10} {'captured':<19}  "
        f"{'format':<6} {'inputs':<11} held"
    )
    for entry in entries:
        print(entry.summary(archive.open(entry).inputs()))
    print()
    print(f"{len(entries)} capture(s), oldest first. Order is capture order.")
    # The mixed shapes are the point of the column: a capture with no bundle
    # cannot be re-derived, ever, and that is invisible from the counts alone.
    without = [e.label for e in entries if not archive.has_bundle(e.sha256)]
    if without:
        print(
            f"{len(without)} of them archived no bundle and can never be "
            f"re-derived: {', '.join(without)}"
        )
    return 0


def command_archive_relabel(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        short = archive.relabel(args.old, args.new)
    except (KeyError, LabelConflict) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(f"{args.old} -> {args.new}  ({short})")
    print(f"One line changed in {archive.versions.path}. No archived byte moved.")
    return 0


def command_archive_forget(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        result = archive.forget(args.label, inputs=args.inputs)
    except KeyError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(result.render())
    return 0


def command_images(args: argparse.Namespace) -> int:
    """Write one version's art out under names a person can read."""
    archive = Archive(args.archive_root)
    try:
        version = archive.by_label(args.version)
    except KeyError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    pak = manifest = None
    if args.pak is not None or args.bundle is not None:
        try:
            source = load_bundle(args.bundle, None)
            pak = load_pak(path=args.pak)
        except (GameNotFound, PakError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        manifest = read_manifest(source.data)

    try:
        result = export_version_images(
            archive,
            version.entry,
            version.read(Artefact.ASSETS),
            version.asset_names(),
            args.exported_root / args.version,
            ImageCache(),
            pak=pak,
            manifest=manifest,
        )
    except (MissingArtefact, NoPictures, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(result.render())
    return 0


def command_release(args: argparse.Namespace) -> int:
    try:
        result = release(commit=not args.no_commit)
    except ReleaseError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(result.render())
    return 0


def command_archive_capture(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    label = args.label or args.version
    try:
        sha256, _ = identify(args.version, args.sections_root, label)
    except CaptureError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    existing = archive.find(sha256)
    if existing is not None and not args.force:
        print(
            f"already captured as {existing.label} ({existing.short_hash}, "
            f"captured {existing.captured})"
        )
        print("Nothing was written. Pass --force to capture it again.")
        return 0

    try:
        result = capture(
            archive,
            label=label,
            version=args.version,
            sections_root=args.sections_root,
            exported_root=args.exported_root,
            inputs=_game_inputs(args),
        )
    except (CaptureError, LabelConflict, GameNotFound, PakError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(result.render())
    return 0


def _game_inputs(args: argparse.Namespace) -> GameInputs | None:
    """The game's own files, for a capture to archive alongside its artefacts.

    Opt-in when back-filling an old version, because reaching into the Steam
    install to archive a 2021 build would file the installed bundle under that
    build's identity. `capture` checks the hash and refuses, but refusing is a
    worse outcome than not offering: a capture of an old version has every right
    to succeed without inputs, and 2.28's never existed to archive.

    `update` is the other way round and takes no flag at all. It is reading the
    installed build, so the inputs it has in hand are by definition that build's.

    Raises:
        GameNotFound, PakError: If either file was asked for and cannot be read.
    """
    if not args.inputs:
        return None
    bundle = load_bundle(args.bundle, None)
    return GameInputs(bundle=bundle.data, pak=load_pak(path=args.pak))


def command_changelog(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        old, new = archive.resolve_pair(args.old, args.new)
    except (KeyError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    mode = AT_THE_TIME
    if args.rederive:
        try:
            old, new = rederive_pair(
                archive, (old, new), progress=lambda step: print(f"  {step} ...")
            )
        except CannotRederive as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        mode = REDERIVED

    changelog = build_changelog(old, new, limit=args.limit, mode=mode)
    print(changelog.render())
    if args.markdown is not None:
        print(f"written to {write_markdown(changelog, args.markdown)}")
    return 1 if args.strict and changelog.needs_attention else 0


def command_app(args: argparse.Namespace) -> int:
    serve(port=args.port, archive_root=args.archive_root, open_browser=not args.no_browser)
    return 0


def command_game(args: argparse.Namespace) -> int:
    try:
        install = find_game()
        source = load_bundle()
    except GameNotFound as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    updated = "unknown"
    if install.last_updated and install.last_updated.isdigit():
        updated = datetime.fromtimestamp(int(install.last_updated)).isoformat(" ", "seconds")
    print(f"install      : {install.directory}")
    print(f"steam build  : {install.build_id}")
    print(f"last updated : {updated}")
    print(f"bundle       : {'/'.join(BUNDLE_PATH)} ({len(source.data):,} bytes)")
    print(f"sha256       : {source.sha256}")
    print()
    print("The game version is not in the bundle (it is fetched from the server),")
    print("so pass it yourself: python -m cli extract --version <n>")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="idleonwikibot",
        description="Extract Legends of Idleon game data from the shipped bundle.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    extract = subcommands.add_parser(
        "extract", help="Parse a bundle and write one JSON file per data section."
    )
    extract.add_argument(
        "bundle",
        type=Path,
        nargs="?",
        help="Path to an N.js. Omit to read it from the Steam install.",
    )
    extract.add_argument(
        "--version",
        required=True,
        help="Game version, e.g. 1.19. Not stored in the bundle -- the game reads "
        "it from the server -- so it must be given.",
    )
    extract.add_argument(
        "--game-dir",
        type=Path,
        help="The game's install directory, skipping Steam auto-discovery.",
    )
    extract.add_argument(
        "--pak",
        type=Path,
        help="An explicit default.pak. Holds the table that names the numbered "
        "sprites, backgrounds and sounds; found in the install by default.",
    )
    _add_common(extract)
    extract.set_defaults(handler=command_extract)

    export = subcommands.add_parser(
        "export", help="Build every repository and write it out as JSON."
    )
    export.add_argument("--version", required=True)
    export.add_argument(
        "--only", help="Export just this repository, by class name."
    )
    export.add_argument(
        "--strict",
        action="store_true",
        help="Raise on a bad value instead of warning. For verification runs.",
    )
    export.add_argument(
        "--no-typescript",
        action="store_true",
        help="Write only JSON, skipping the TypeScript interfaces and data.",
    )
    export.add_argument(
        "--exported-root",
        type=Path,
        default=EXPORTED_ROOT,
        help="Directory to write the exported JSON into.",
    )
    _add_common(export)
    export.set_defaults(handler=command_export)

    validate = subcommands.add_parser(
        "validate",
        help="Compare the export against a 3.0 export of the same version.",
    )
    validate.add_argument("--version", required=True)
    validate.add_argument(
        "--reference",
        type=Path,
        required=True,
        help="A 3.0 `exported/` directory built from the same game version.",
    )
    validate.add_argument(
        "--exported-root", type=Path, default=EXPORTED_ROOT
    )
    validate.add_argument(
        "--strict", action="store_true", help="Exit non-zero if anything differs."
    )
    _add_common(validate)
    validate.set_defaults(handler=command_validate)

    logic = subcommands.add_parser(
        "logic",
        help="Rewrite the game's compiled formulas into something readable.",
    )
    logic.add_argument(
        "--bundle",
        type=Path,
        help="An N.js to decipher. Omit to read it from the Steam install.",
    )
    logic.add_argument("--version", required=True, help="Version to resolve ids against.")
    logic.add_argument("function", nargs="?", help="Logic function, e.g. ArbitraryCode.")
    logic.add_argument("branch", nargs="?", help="One named branch of it.")
    logic.add_argument(
        "--all", action="store_true", help="Rewrite every branch of the function."
    )
    logic.add_argument(
        "--markdown",
        nargs="?",
        const=None,
        type=Path,
        metavar="DIR",
        help="Write every rule to markdown instead of printing. Defaults to "
        "exported/<version>/logic/.",
    )
    logic.set_defaults(handler=command_logic)

    sections = subcommands.add_parser(
        "sections", help="List the sections extracted for a version."
    )
    sections.add_argument("--version", required=True)
    sections.add_argument(
        "--failed",
        action="store_true",
        help="List what could not be evaluated instead of what could.",
    )
    sections.add_argument("--match", help="Only show names containing this substring.")
    _add_common(sections)
    sections.set_defaults(handler=command_sections)

    sections_diff = subcommands.add_parser(
        "sections-diff",
        help="Show which sections appeared, vanished or broke between two versions.",
    )
    sections_diff.add_argument("old", help="The earlier version.")
    sections_diff.add_argument("new", help="The later version.")
    sections_diff.add_argument(
        "--size-threshold",
        type=int,
        default=0,
        help="Only report entry-count changes larger than this.",
    )
    sections_diff.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero when anything appeared, vanished or broke.",
    )
    _add_common(sections_diff)
    sections_diff.set_defaults(handler=command_sections_diff)

    assets_diff = subcommands.add_parser(
        "assets-diff",
        help="Show which art a patch added, removed or redrew.",
    )
    assets_diff.add_argument("old", help="The earlier version.")
    assets_diff.add_argument("new", help="The later version.")
    assets_diff.add_argument(
        "--limit", type=int, default=40, help="Rows to list per section."
    )
    assets_diff.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero when art appeared, vanished or was redrawn.",
    )
    assets_diff.add_argument(
        "--exported-root",
        type=Path,
        default=EXPORTED_ROOT,
        help="Directory holding one subdirectory of exported JSON per version.",
    )
    _add_common(assets_diff)
    assets_diff.set_defaults(handler=command_assets_diff)

    logic_diff = subcommands.add_parser(
        "logic-diff",
        help="Show which of the game's rules changed between two versions.",
    )
    logic_diff.add_argument("old", help="The earlier version.")
    logic_diff.add_argument("new", help="The later version.")
    logic_diff.add_argument(
        "--limit", type=int, default=30, help="Rules to list per section."
    )
    logic_diff.add_argument(
        "--context", type=int, default=2, help="Lines of context around a change."
    )
    logic_diff.add_argument(
        "--names-only", action="store_true", help="List rule names only."
    )
    logic_diff.add_argument(
        "--full",
        action="store_true",
        help="Also print the whole rewritten formula either side of the change.",
    )
    logic_diff.add_argument(
        "--strict", action="store_true", help="Exit non-zero when a rule changed."
    )
    logic_diff.add_argument(
        "--exported-root",
        type=Path,
        default=EXPORTED_ROOT,
        help="Directory holding one subdirectory of exported JSON per version.",
    )
    _add_common(logic_diff)
    logic_diff.set_defaults(handler=command_logic_diff)

    data_diff = subcommands.add_parser(
        "data-diff",
        help="Show which rows and fields changed between two versions' exports.",
    )
    data_diff.add_argument("old", help="The earlier version.")
    data_diff.add_argument("new", help="The later version.")
    data_diff.add_argument("--only", help="Limit to repositories matching this.")
    data_diff.add_argument(
        "--limit", type=int, default=20, help="Rows to list per repository."
    )
    data_diff.add_argument(
        "--names-only", action="store_true", help="List rows without the field values."
    )
    data_diff.add_argument(
        "--strict", action="store_true", help="Exit non-zero when any row changed."
    )
    data_diff.add_argument(
        "--exported-root",
        type=Path,
        default=EXPORTED_ROOT,
        help="Directory holding one subdirectory of exported JSON per version.",
    )
    _add_common(data_diff)
    data_diff.set_defaults(handler=command_data_diff)

    game = subcommands.add_parser(
        "game", help="Show the located Steam install and the bundle inside it."
    )
    game.set_defaults(handler=command_game)

    app = subcommands.add_parser(
        "app",
        help="Serve the changelog, rule browser and data browser in a browser.",
    )
    app.add_argument("--port", type=int, default=8000, help="Where to listen.")
    app.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not open a browser tab automatically.",
    )
    _add_archive_root(app)
    app.set_defaults(handler=command_app)

    _add_archive_commands(subcommands)
    return parser


def _add_archive_root(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--archive-root",
        type=Path,
        default=ARCHIVE_ROOT,
        help="The version archive. Holds one directory per capture, plus the "
        "content-addressed image store.",
    )


def _add_archive_commands(subcommands: argparse._SubParsersAction[Any]) -> None:
    """The patch-day commands: `update`, `archive`, `changelog`."""
    update = subcommands.add_parser(
        "update",
        help="Read the installed build, archive it, and report what changed.",
    )
    update.add_argument(
        "bundle",
        type=Path,
        nargs="?",
        help="Path to an N.js. Omit to read it from the Steam install.",
    )
    update.add_argument(
        "--label",
        required=True,
        help="What to call this build, e.g. 1.20. Must be given: the game reads "
        "its version from the server, so nothing in the bundle supplies one.",
    )
    update.add_argument(
        "--game-dir",
        type=Path,
        help="The game's install directory, skipping Steam auto-discovery.",
    )
    update.add_argument(
        "--pak",
        type=Path,
        help="An explicit default.pak. Without it there are no content hashes, "
        "so no image blobs and no redrawn-art report.",
    )
    update.add_argument(
        "--force",
        action="store_true",
        help="Rebuild and re-capture a bundle that is already in the archive.",
    )
    update.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero when the patch changed something worth looking at.",
    )
    update.add_argument("--exported-root", type=Path, default=EXPORTED_ROOT)
    update.add_argument("--changelog-root", type=Path, default=CHANGELOG_ROOT)
    _add_archive_root(update)
    _add_common(update)
    update.set_defaults(handler=command_update)

    archive = subcommands.add_parser("archive", help="Inspect and fill the archive.")
    inner = archive.add_subparsers(dest="archive_command", required=True)

    listing = inner.add_parser("list", help="What has been captured, in capture order.")
    _add_archive_root(listing)
    listing.set_defaults(handler=command_archive_list)

    grab = inner.add_parser(
        "capture",
        help="Archive a version that has already been extracted and exported.",
    )
    grab.add_argument("--version", required=True, help="A directory under sections/.")
    grab.add_argument(
        "--label",
        help="What to call it in the archive. Defaults to the version.",
    )
    grab.add_argument(
        "--inputs",
        action="store_true",
        help="Also archive this version's N.js and default.pak. Reads the Steam "
        "install unless --bundle and --pak say otherwise, and refuses if they "
        "turn out to belong to a different build. `update` does this without "
        "asking; here it is opt-in, because the installed files usually belong "
        "to a different build from the one being back-filled.",
    )
    grab.add_argument(
        "--bundle",
        type=Path,
        help="That version's N.js, for --inputs. The bundle holds the offsets "
        "into the pak, so the pak alone is not enough.",
    )
    grab.add_argument(
        "--pak",
        type=Path,
        help="That version's default.pak, for --inputs.",
    )
    grab.add_argument(
        "--force",
        action="store_true",
        help="Capture again even if this bundle is already archived.",
    )
    grab.add_argument("--exported-root", type=Path, default=EXPORTED_ROOT)
    _add_archive_root(grab)
    _add_common(grab)
    grab.set_defaults(handler=command_archive_capture)

    rename = inner.add_parser(
        "relabel",
        help="Rename a capture. Touches no archived byte -- the label is data.",
    )
    rename.add_argument("old", help="What it is called now.")
    rename.add_argument("new", help="What it should be called.")
    _add_archive_root(rename)
    rename.set_defaults(handler=command_archive_relabel)

    drop = inner.add_parser(
        "forget",
        help="Remove a capture from the register, without a hand-edit.",
    )
    drop.add_argument("label", help="Which capture.")
    drop.add_argument(
        "--inputs",
        action="store_true",
        help="Also delete the archived N.js and default.pak. Irreversible: "
        "Steam overwrites the bundle in place, so nothing can fetch them again. "
        "Without this they are left in place and their paths printed.",
    )
    _add_archive_root(drop)
    drop.set_defaults(handler=command_archive_forget)

    changelog = subcommands.add_parser(
        "changelog",
        help="The four comparisons in one report, read out of the archive.",
    )
    changelog.add_argument(
        "old", nargs="?", help="The earlier capture. Omit for the last two."
    )
    changelog.add_argument("new", nargs="?", help="The later capture.")
    changelog.add_argument(
        "--limit",
        type=int,
        help="One row limit for every section, overriding their own defaults.",
    )
    changelog.add_argument(
        "--markdown",
        type=Path,
        metavar="DIR",
        help="Also write the report to DIR/<label>.md. Off by default so that "
        "re-reading an old comparison cannot overwrite a patch's own report; "
        "`update` always writes one.",
    )
    changelog.add_argument(
        "--rederive",
        action="store_true",
        help="Rebuild both captures' artefacts from their archived bundles with "
        "today's code, so the report answers 'what changed in the game' rather "
        "than 'what changed between these builds as we saw them'. Needs a bundle "
        "on both sides. Never automatic: a report that silently changes what it "
        "means is how a patch came to look like it changed 272 cards.",
    )
    changelog.add_argument(
        "--strict", action="store_true", help="Exit non-zero when anything changed."
    )
    _add_archive_root(changelog)
    changelog.set_defaults(handler=command_changelog)

    images = subcommands.add_parser(
        "images",
        help="Write a captured version's art out under readable names.",
    )
    images.add_argument("--version", required=True, help="A captured label.")
    images.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js, when exporting from a pak that is not archived.",
    )
    images.add_argument(
        "--pak",
        type=Path,
        help="An explicit default.pak, taking priority over the archived one.",
    )
    images.add_argument("--exported-root", type=Path, default=EXPORTED_ROOT)
    _add_archive_root(images)
    images.set_defaults(handler=command_images)

    versions = subcommands.add_parser(
        "release",
        help="Assign the next version number from the fragments in changes/.",
    )
    versions.add_argument(
        "--no-commit",
        action="store_true",
        help="Write the files but do not commit, and do not require a clean tree.",
    )
    versions.set_defaults(handler=command_release)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    handler = args.handler
    assert callable(handler)
    return int(handler(args))


if __name__ == "__main__":
    raise SystemExit(main())
