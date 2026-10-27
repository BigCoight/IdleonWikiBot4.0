"""A row's wiki file from `overrides/wiki/table_pictures.toml`, set when its subject declares the table."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_2.post_office.post_office import PostOffice
from idleonwikibot.subjects.world_3.bubba.bubba import Bubba


def test_an_override_names_a_row_s_file(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    office = PostOffice(source, source.version.version)
    boxes = {row["name"]: row for row in office.declare("boxes", PostOffice.boxes)["rows"]}
    assert boxes["Civil War Memory Box"]["image_file"] == "Fight Shipment.png"
    sums = {row["name"]: row for row in office.declare("calculator", PostOffice.calculator)["rows"]}
    assert sums["Civil War Memory Box"]["file_name"] == "Fight Shipment"
    bonuses = {str(row["index"]): row for row in Bubba(source, source.version.version).declare("bonuses", Bubba.bonuses)["rows"]}
    assert bonuses["3"]["image_file"] == "Bubba Bonus 2.png"
    assert bonuses["1"]["image_file"] == "Bubba Bonus 1.png"
