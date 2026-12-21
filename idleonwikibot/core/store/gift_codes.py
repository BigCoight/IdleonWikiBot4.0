"""The codes the Daily Gifts screen accepts in one build, as the history records them.

A build holds the codes it accepts (`GiftCodes`, rows of the code and the text shown once it is
redeemed). A code the game removes is gone from the next build, so when each code was accepted is
known only from the builds that held it, and each capture's codes are kept in
``exported/history/gift_codes.json`` (:mod:`core.store.history`), each as its row was written. A build
without the section holds none and records an empty list.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files

#: The section of the code screen's codes.
SECTION = "GiftCodes"


def recorded(rows: Json) -> list[dict[str, Json]]:
    """A build's codes as the history file holds them: ``{"row": [...]}`` per code, the section's order;
    empty where the build has none."""
    if not isinstance(rows, list):
        return []
    return [{"row": [str(cell) for cell in one]} for one in rows if isinstance(one, list)]


def of_sections(directory: Path) -> list[dict[str, Json]]:
    """The codes of a build extracted into ``directory``."""
    path = directory / f"{SECTION}.json"
    return (
        recorded(generated_files.read_json(path)) if path.is_file() else []
    )
