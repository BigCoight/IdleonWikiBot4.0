"""``extract`` -- parse a bundle into one JSON file per data section.

The first stage of the pipeline, and the only one that reads JavaScript. It takes
the bundle from the Steam install unless told otherwise, so there is no
copy-it-out-of-the-asar step and nothing has to be run through prettier first.

``--version`` names **a build the archive holds**, and its archived ``N.js`` is
what gets parsed. Naming only the output directory while reading whatever Steam
has on disk is how ``extract --version 1.19`` the morning after a patch writes
the *new* build's sections under the old build's name with nothing saying so --
and this command is upstream of ``export`` and all four diffs.

Resolving the label through the archive is what removes the case rather than
refusing it: all 49 captures have their bundle, so naming one now gets one. The
pak is the capture's own where the archive holds one, for the same reason: the
installed pak names another build's assets. An old-series label, `O1.81` or
`2021-04-02`, is read from `archive-old/` (the main checkout's, from a
worktree) and its sections are written under this checkout's `--sections-root`.

``--facts-only`` rereads only the facts the game keeps in its code
(``_customblocks.json``, :mod:`core.extract.facts_pass`) into a build's existing
sections, leaving every other section as it is: a new code fact reaches an
archived build without a full extraction. ``--only <fact>`` rereads that one
fact and merges its record into the file, for trying a reader in seconds.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from idleonwikibot.core.cli import progress
from idleonwikibot.core.cli.common import add_archive_root, add_common, add_workers, fail
from idleonwikibot.core.cli.resolve import Resolution, add_version, bundle_for
from idleonwikibot.core.extract.fact_history import held_records
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.extract.facts_pass import facts_pass
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.pak import Pak, PakError, load_pak
from idleonwikibot.core.extract.runner import extract_bundle
from idleonwikibot.core.extract.source import BundleSource, GameNotFound
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.facts._core.registry import all_facts

#: What a full extraction reports. It discovers its candidates as it walks the
#: bundle, so the extraction itself is one stage with no count.
STAGES = ("reading the asset blob", "extracting")

#: What ``--facts-only`` reports.
FACTS_STAGES = ("parsing the bundle", "running the facts")


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    extract = subcommands.add_parser(
        "extract", help="Parse a bundle and write one JSON file per data section."
    )
    extract.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js, overriding --version. Omit to read the bundle "
        "--version names, or the Steam install when neither is given.",
    )
    add_version(extract)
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
    extract.add_argument(
        "--facts-only",
        action="store_true",
        help="Reread only the facts held in the game's code (_customblocks.json) "
        "into the build's existing sections, leaving the others as they are.",
    )
    extract.add_argument(
        "--only",
        metavar="FACT",
        help="With --facts-only: reread just this fact and merge it into the "
        "build's existing _customblocks.json.",
    )
    extract.add_argument(
        "--from-history",
        type=Path,
        metavar="ROOT",
        help="With --facts-only: take each fact from its history under ROOT (facts-history) where "
        "that history is of the declaration as it stands and holds the build; read the bundle "
        "only for the rest.",
    )
    add_common(extract)
    add_workers(extract, cache=False)
    add_archive_root(extract)
    extract.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.bundle is not None and not args.bundle.is_file():
        return fail(f"no such file: {args.bundle}")
    archive = Archive(args.archive_root)
    try:
        resolved = bundle_for(archive, args.version, args.bundle, args.game_dir)
    except (GameNotFound, MissingArtefact) as error:
        return fail(error)
    resolved.report()
    source = resolved.source
    assert source is not None
    label = resolved.label or _hash_name(source)
    if (args.only or args.from_history) and not args.facts_only:
        return fail("--only and --from-history reread facts: give them with --facts-only")
    if args.facts_only and args.from_history:
        return _facts_from_history(source, args.sections_root / label, label, args.from_history, args.workers or None)
    if args.facts_only:
        progress.stages(*FACTS_STAGES)
        return _facts_only(source, args.sections_root / label, [args.only] if args.only else [], args.workers or None)

    # The blob beside the bundle holds Stencyl's resource table, which is what
    # names `sprite-673-54.png`. Its absence costs those names, nothing else.
    progress.stages(*STAGES)
    progress.stage(STAGES[0])
    pak = None
    pak_error = None
    archived = _archived_pak(resolved) if args.pak is None else None
    if archived is not None:
        pak = Pak(data=archived.read_bytes(), origin=str(archived))
    else:
        if args.pak is None and resolved.version is not None:
            print(f"no pak archived for {label}; reading the installed one")
        try:
            pak = load_pak(path=args.pak)
        except (PakError, GameNotFound) as error:
            pak_error = error

    progress.stage(STAGES[1])
    started = time.monotonic()
    report = extract_bundle(
        source, label, args.sections_root, pak=pak, workers=args.workers
    )
    elapsed = time.monotonic() - started

    print(f"  -> {args.sections_root / label}")
    print(f"  bundle sha256     : {source.short_hash}")
    if source.build_id:
        print(f"  steam build       : {source.build_id}")
    print(f"  definitions found : {report.total_definitions}")
    print(f"  data candidates   : {report.candidates}")
    print(f"  extracted         : {report.extracted}")
    print(f"  empty (skipped)   : {report.empty}")
    print(f"  not data          : {report.failed}")
    if pak is not None:
        print(f"  pak               : {pak.origin}")
    if pak_error is not None:
        print(f"  assets            : not named ({pak_error})")
    print(f"  elapsed           : {elapsed:.1f}s")
    return 0


def _archived_pak(resolved: Resolution) -> Path | None:
    """The pak archived beside the capture `resolved` names, or None."""
    found = resolved.version
    if found is None or found.archive is None:
        return None
    path = found.archive.pak_path(found.entry.sha256)
    return path if path.is_file() else None


def _facts_only(source: BundleSource, destination: Path, only: list[str], workers: int | None = None) -> int:
    """Rewrite one build's ``_customblocks.json`` from its bundle, or just ``only``'s records in it."""
    if not generated_files.place(destination).is_dir():
        return fail(
            f"no sections at {destination}: extract the build in full first; "
            f"--facts-only rewrites one section of an extraction"
        )
    unknown = [name for name in only if name not in {fact.name for fact in all_facts()}]
    if unknown:
        return fail(f"no fact is named {', '.join(unknown)}")
    started = time.monotonic()
    progress.stage(FACTS_STAGES[0])
    tree = parse(source.data)
    progress.stage(FACTS_STAGES[1])
    results = facts_pass(tree, source.data, destination, indent=1, only=only, workers=workers)
    for result in results:
        said = result.error or f"{result.entries} records"
        print(f"  {result.name:<34}: {result.status}, {said}")
    slowest = sorted(
        (pair for result in results for pair in result.fact_seconds.items()),
        key=lambda pair: pair[1],
        reverse=True,
    )[:5]
    if slowest:
        print("  slowest facts     : " + ", ".join(f"{name} {took:.1f}s" for name, took in slowest))
    print(f"  -> {destination}")
    print(f"  elapsed           : {time.monotonic() - started:.1f}s")
    return 0 if results and results[0].status == "extracted" else 1


def _facts_from_history(source: BundleSource, destination: Path, label: str, root: Path,
                        workers: int | None = None) -> int:
    """Rewrite one build's facts from their histories, and reread from the bundle only those the
    histories do not hold for the build's declarations."""
    path = destination / f"{FACTS_SECTION}.json"
    if not generated_files.exists(path):
        return fail(f"no {path}: extract the build in full first")
    held, missing = held_records(all_facts(), label, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dict(sorted(held.items())), indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"  from histories    : {len(held)} facts, {len(missing)} to read from the bundle")
    if not missing:
        return 0
    progress.stages(*FACTS_STAGES)
    return _facts_only(source, destination, missing, workers)


def _hash_name(source: BundleSource) -> str:
    """What to call the output directory for a bundle nothing has named.

    The short hash, which is what `sweep` already writes for a recovered build
    it cannot name (`generated/sections/1a45d0b87905/`). A guessed label would
    be worse than a hash: the hash is true and obviously provisional, where
    `1.21` would look like somebody had decided.
    """
    print(
        f"no --version given for an explicit --bundle; writing under the "
        f"bundle's own hash, {source.short_hash}"
    )
    return source.short_hash
