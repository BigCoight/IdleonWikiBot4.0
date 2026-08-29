"""``sections`` -- list what extraction found for a version, or what it could not.

Reads `_manifest.json` rather than the section files themselves, because the
manifest is the only record of the candidates that *failed*: a section that could
not be evaluated is written down with its reason, never skipped.
"""

from __future__ import annotations

import argparse
import json

from idleonwikibot.core.cli.common import add_common, fail


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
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
    add_common(sections)
    sections.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    manifest_path = args.sections_root / args.version / "_manifest.json"
    if not manifest_path.is_file():
        return fail(f"no manifest at {manifest_path}")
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
