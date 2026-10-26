"""``wiki-files`` -- plan file uploads, and with ``--upload`` send them.

Prints every file the run would send, the asset each comes from, and every file
it skips as embargoed, already held under another name, existing, or matched to
no single asset. Nothing is sent without ``--upload``, and an existing file is
replaced only when the run names it with ``--new-version``.

Files are named three ways, and may be mixed:

* ``--file NAME`` matches the name to the one asset exported under it;
  ``--file NAME=assets/data/X.png`` names the asset outright;
* ``--red-links-from PAGE`` takes every missing file the page links to;
* ``--generated FILE`` reads a manifest a generator wrote beside its output
  (``wiki-sailing-map`` writes one), each entry giving the name, the file and
  its description line.

Assets are read from the ``images`` export of the build, which must exist.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import add_version, resolve
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import files
from idleonwikibot.core.wiki.client import Refused, Wiki, WikiError
from idleonwikibot.core.wiki.picture_index import MissingIndex, PictureIndex


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-files",
        help="Plan uploading the game's pictures to the wiki, and with --upload "
        "send them. Prints the plan and stops otherwise.",
    )
    add_version(command)
    command.add_argument(
        "--file",
        nargs="+",
        default=[],
        help="A file to upload: NAME, matched to the one asset exported under "
        "it, or NAME=ASSET naming the asset's internal path. Several may follow the flag.",
    )
    command.add_argument(
        "--red-links-from",
        nargs="+",
        default=[],
        help="A page whose missing file links are to be uploaded. Several may follow the flag.",
    )
    command.add_argument(
        "--map",
        type=Path,
        help="A JSON object of NAME: ASSET pairs, for names no asset carries.",
    )
    command.add_argument(
        "--generated",
        nargs="+",
        default=[],
        type=Path,
        help="A manifest of generated files, as wiki-sailing-map writes one.",
    )
    command.add_argument(
        "--pictures",
        nargs="*",
        metavar="REPOSITORY",
        help="Upload the rows' pictures the build's picture index (wiki-pictures) finds the "
        "wiki lacking, under the name the row's rule gives: every repository's, or only "
        "those named.",
    )
    command.add_argument(
        "--new-version",
        nargs="+",
        default=[],
        help="Existing files to replace, each by name. Only the names "
        "given are replaced; the old version stays in the file's history.",
    )
    add_api(command)
    command.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    command.add_argument(
        "--upload",
        action="store_true",
        help="Send the files the plan uploads. Without this nothing is sent.",
    )
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        _version, resolved = resolve(Archive(args.archive_root), args.version)
        index = files.ImageIndex(args.exported_root / resolved.label / "images")
        mapped = json.loads(args.map.read_text(encoding="utf-8")) if args.map else {}
        generated = [_generated(path) for path in args.generated]
    except (MissingArtefact, FileNotFoundError, KeyError, ValueError) as error:
        return fail(error)

    wiki = Wiki(api_for(args.api))
    try:
        known = files.embargoes()
        files.check_embargo_pages(wiki, known)
        names = list(args.file)
        red = files.red_file_links(wiki, args.red_links_from) if args.red_links_from else []
        candidates = [_candidate(index, mapped, one) for one in names + red]
        candidates += [one for one, _ in generated]
        if args.pictures is not None:
            candidates += _pictures(index, PictureIndex.load(resolved.label, args.exported_root), args.pictures)
        judged = files.plan(
            wiki, candidates, known, {_bare(one) for one in args.new_version}
        )
    except (files.EmbargoUnaccounted, WikiError, ValueError, MissingIndex) as error:
        return fail(error)

    texts = {one.name: text for one, text in generated}
    print(files.render(judged))
    sending = [one for one in judged if one.action in (files.Action.NEW, files.Action.NEW_VERSION)]
    print()
    print(f"{len(judged)} file(s): {len(sending)} to send, {len(judged) - len(sending)} skipped")
    if not args.upload:
        print()
        print("nothing was sent. Pass --upload to send the files the plan uploads.")
        return 0

    from idleonwikibot.core.wiki import upload

    try:
        username, password = upload.credentials(None, args.credentials)
        if not username or not password:
            return fail("the credentials name no wiki account or password")
        wiki.log_in(username, password)
    except (upload.CredentialsProblem, WikiError) as error:
        return fail(error)
    for one in sending:
        candidate = one.candidate
        text = texts.get(candidate.name) or files.description(resolved.label, candidate.source)
        try:
            wiki.upload(
                candidate.name,
                candidate.data,
                f"IdleonWikiBot, {resolved.label}: {candidate.source}",
                text=text,
                new_version=one.action is files.Action.NEW_VERSION,
            )
        except Refused as error:
            print(f"  refused {error}")
            continue
        except WikiError as error:
            return fail(error)
        print(f"  sent File:{candidate.name}")
    return 0


def _pictures(images: files.ImageIndex, index: PictureIndex, only: list[str]) -> list[files.Candidate]:
    """Each row's sprite the wiki lacks, under the name its rule gives; one sprite once."""
    found: dict[str, files.Candidate] = {}
    for repository, rows in index.wanted().items():
        if only and repository not in only:
            continue
        for entry in rows.values():
            found.setdefault(entry["want"], images.asset(entry["sprite"], entry["want"]))
    return list(found.values())


def _candidate(index: files.ImageIndex, mapped: dict[str, str], given: str) -> files.Candidate:
    """One named file: its asset as given, as mapped, or matched by name."""
    name, _, asset = given.partition("=")
    name = _bare(name)
    asset = asset.strip() or mapped.get(name, "")
    return index.asset(asset, name) if asset else index.named(name)


def _generated(manifest: Path) -> tuple[files.Candidate, str]:
    """One generated file from its manifest: the candidate and its description.

    Raises:
        KeyError: If the manifest lacks ``name``, ``file``, ``source`` or ``text``.
    """
    entry = json.loads(manifest.read_text(encoding="utf-8"))
    name, path = _bare(entry["name"]), manifest.parent / entry["file"]
    # Matched against the embargoes like an asset's names: a file cut or drawn
    # from the game's pictures shows the same thing they do.
    candidate = files.Candidate(name, path, entry["source"], names=(name, path.name))
    return candidate, str(entry["text"])


def _bare(name: str) -> str:
    return name.strip().removeprefix("File:").replace("_", " ")
