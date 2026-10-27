"""The Ships table's headings: the level a frame is drawn from, and what else it waits on, apart."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_5.sailing.sailing import SailingShips


def test_a_frame_names_its_level_and_what_else_it_waits_on(cut: Callable[..., Version]) -> None:
    page = json.loads(SailingShips(Source.for_version(build := cut()), build.version).page().text)
    values = page["_tables"]["frames"]["values"]
    # Headings are levels alone, so no wikitext and no condition sits in the data's own heading.
    assert values["f_heads"] == ["1", "25", "50", "100", "200", "300", "400", "600"]
    # The module draws each condition as a tooltip on its level.
    assert values["f_notes"] == [""] * 6 + ["with its grid square", "with its grid square and Menagerie unlock"]
