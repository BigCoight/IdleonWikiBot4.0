"""The cloud save's key table, written beside the game's own data sections.

Not a data function, so the section pass never sees it -- but unlike the asset,
resource and scene passes it needs nothing except the bundle already parsed for
the sections, so it takes the tree rather than re-reading anything.

It is a *section* rather than a tool's output because it is a fact about a
particular build that changes with the build: a key added or renamed in a patch
should show up in the patch report alongside everything else. That only works if
each capture keeps its own copy, which is what writing it here achieves and what
deriving it on demand from the installed game would not -- the installed game is
whatever Steam last overwrote.
"""

from __future__ import annotations

import json
from pathlib import Path

from tree_sitter import Tree

from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.save_keys import find_save_entries

#: The save file's key table: which engine attribute each cloud-save key holds.
SAVE_KEYS_SECTION = "_savekeys"


def save_key_pass(tree: Tree, destination: Path, indent: int) -> list[SectionResult]:
    """Write the save-key table for one bundle.

    Recorded as ``failed`` rather than raised if the walk finds nothing: a build
    that serialises no entries at all means the serialiser was rewritten, which
    is worth reporting loudly and is not worth losing the other 300 sections
    over.
    """
    result = SectionResult(
        name=SAVE_KEYS_SECTION,
        owner="CloudSave",
        module=None,
        offset=0,
        status="extracted",
    )
    entries = find_save_entries(tree)
    if not entries:
        result.status = "failed"
        result.error = (
            "No addSaveEntry calls found, so the save key table could not be read."
        )
        return [result]

    payload = [
        {
            "key": entry.key,
            "attribute": entry.attribute,
            "path": entry.path,
            "kind": entry.kind,
            "suffix": entry.suffix,
        }
        for entry in entries
    ]
    (destination / f"{SAVE_KEYS_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return [result]
