"""A row's wiki file from `overrides/wiki/table_pictures.toml`, set when its subject declares the table."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.bubba import Bubba
from idleonwikibot.subjects.post_office import PostOffice


def test_an_override_names_a_row_s_file(extracted: Callable[[str], Version]) -> None:
    source = Source.for_version(extracted("1.22"))
    office = PostOffice(source, "1.22")
    boxes = {row["name"]: row for row in office.declare("boxes", PostOffice.boxes)["rows"]}
    assert boxes["Civil War Memory Box"]["image_file"] == "Fight Shipment.png"
    sums = {row["name"]: row for row in office.declare("calculator", PostOffice.calculator)["rows"]}
    assert sums["Civil War Memory Box"]["image_file"] == "Fight Shipment.png"
    bonuses = {str(row["index"]): row for row in Bubba(source, "1.22").declare("bonuses", Bubba.bonuses)["rows"]}
    assert bonuses["3"]["image_file"] == "Bubba Bonus 2.png"
    assert bonuses["1"]["image_file"] == "Bubba Bonus 1.png"
