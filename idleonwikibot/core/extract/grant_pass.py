"""The items the bundle's own code hands out, written beside the data sections.

Not a data function, so the section pass never sees it, and like the save-key
pass it needs nothing beyond the tree already parsed for the sections.

It is a *section* rather than a tool's output for the reason the save keys are:
it is a fact about one build. A bundle added this patch, a pachinko prize
changed, an event box that stopped giving something -- each should appear in the
patch report beside every other change, and that only works if each capture keeps
its own copy.

**What is written is what the call says, not what it means.** A family such as
``"Bone" + <tier>`` is recorded with its prefix and whatever bounds the
expression states; which Bone items exist is the item list's business and is
settled by the repository that reads this, not here.
"""

from __future__ import annotations

import json
from pathlib import Path

from tree_sitter import Tree

from idleonwikibot.core.extract.grants import find_grants
from idleonwikibot.core.extract.report import SectionResult

#: Every item the game's code hands over, with the route that hands it.
GRANTS_SECTION = "_grants"


def grant_pass(tree: Tree, destination: Path, indent: int) -> list[SectionResult]:
    """Write the code-granted items for one bundle.

    Recorded as ``failed`` rather than raised when the walk finds nothing: a
    build in which neither grant call appears means they were renamed, which is
    worth reporting loudly and is not worth losing the other 300 sections over.
    """
    result = SectionResult(
        name=GRANTS_SECTION,
        owner="CodeGrants",
        module=None,
        offset=0,
        status="extracted",
    )
    grants = find_grants(tree)
    if not grants:
        result.status = "failed"
        result.error = (
            "No GiveItem or DropSomething calls found, so nothing the code hands "
            "out could be read."
        )
        return [result]

    payload = [
        {
            "item": grant.item,
            "prefix": grant.prefix,
            "low": grant.low,
            "high": grant.high,
            "quantity": grant.quantity,
            "call": grant.call,
            "module": grant.module,
            "route": grant.route,
            "bundle": grant.bundle,
            "code": grant.code,
            "code_tail": grant.code_tail,
            "code_low": grant.code_low,
            "code_high": grant.code_high,
            "code_chosen": grant.code_chosen,
            "code_chosen_from": grant.code_chosen_from,
        }
        for grant in grants
    ]
    (destination / f"{GRANTS_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return [result]
