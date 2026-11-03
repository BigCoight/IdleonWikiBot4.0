"""``sections`` -- list what extraction found for a version, or what it could not.

Reads `_manifest.json` rather than the section files themselves, because the
manifest is the only record of the candidates that *failed*: a section that could
not be evaluated is written down with its reason, never skipped.

``--version`` is optional and defaults to the newest capture. Where the
extracted manifest is missing, the **archived** one is read instead: `archive
capture` copies `_manifest.json` into every capture verbatim, so this is the one
command of the three reading `sections/` that can still answer for a build whose
sections have been cleaned away. Verified byte-identical on 1.19.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import add_version, resolve
from idleonwikibot.core.diff.sections import load_manifest
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.entry import Artefact


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    sections = subcommands.add_parser(
        "sections", help="List the sections extracted for a version."
    )
    add_version(sections)
    sections.add_argument(
        "--failed",
        action="store_true",
        help="List what could not be evaluated instead of what could.",
    )
    sections.add_argument("--match", help="Only show names containing this substring.")
    add_common(sections)
    add_archive_root(sections)
    sections.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        found, resolved = resolve(archive, args.version)
    except MissingArtefact as error:
        return fail(error)
    resolved.report()

    manifest_path = args.sections_root / resolved.label / "_manifest.json"
    if generated_files.exists(manifest_path):
        print(f"reading {manifest_path}")
        manifest = load_manifest(resolved.label, args.sections_root)
    elif found is not None and found.holds(Artefact.MANIFEST):
        # The at-the-time copy, which is what the capture kept. Said out loud
        # rather than silently substituted: a report must say whether it read
        # what this code produced then or now, and a reader who cannot tell will
        # read the project's own changes as the game's.
        print(f"reading the archived manifest for {resolved.label}, as captured")
        manifest = found.manifest()
    else:
        return fail(
            f"No manifest for {resolved.label}: neither {manifest_path} nor an "
            f"archived copy.\nExtract the build first:\n"
            f"    python -m idleonwikibot extract --version {resolved.label}"
        )

    wanted = "failed" if args.failed else "extracted"
    rows = [section for section in manifest.sections if section.status == wanted]
    if args.match:
        rows = [row for row in rows if args.match.lower() in row.name.lower()]

    for row in rows:
        if args.failed:
            print(f"{row.name:44} {row.error}")
        else:
            print(f"{row.name:44} {row.entries:>6} entries")
    print(f"\n{len(rows)} section(s) with status {wanted!r}")
    return 0
