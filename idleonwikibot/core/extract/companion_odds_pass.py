"""The companion pull's odds, written beside the game's own data sections.

A section rather than a tool's output for the reason the save-key table is one:
it is a fact about a particular build that a patch can change, and a change to
the pull's odds should reach the patch report with everything else. Deriving it
on demand from the installed game would answer for whatever Steam last
overwrote, not for the capture being read.
"""

from __future__ import annotations

import json
from pathlib import Path

from tree_sitter import Tree

from idleonwikibot.core.extract.companion_odds import OddsNotFound, find_companion_odds
from idleonwikibot.core.extract.report import SectionResult

#: The pull's cumulative band thresholds, one row per food tier.
COMPANION_ODDS_SECTION = "_companionodds"


def companion_odds_pass(
    tree: Tree, source: bytes, destination: Path, indent: int
) -> list[SectionResult]:
    """Write the companion pull's odds for one bundle.

    Recorded as ``failed`` rather than raised where the pull cannot be read: a
    build that has moved it is worth reporting loudly, and is not worth losing
    the other three hundred sections over.
    """
    result = SectionResult(
        name=COMPANION_ODDS_SECTION,
        owner="Companions",
        module=None,
        offset=0,
        status="extracted",
    )
    try:
        tiers = find_companion_odds(tree, source)
    except OddsNotFound as error:
        result.status = "failed"
        result.error = str(error)
        return [result]

    (destination / f"{COMPANION_ODDS_SECTION}.json").write_text(
        json.dumps(tiers, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(tiers)
    return [result]
