"""A fact's map of lists and its map of entries read as declared rows, never picked apart in a build."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_grants import Draw, Grant, GrantedItem
from idleonwikibot.models._core.group import tagged_row
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import ArcadeCodeDraw
from idleonwikibot.models.world_2.arcade.arcade_grant import ArcadeGrant


def test_an_entry_is_read_with_the_key_it_sits_under() -> None:
    draw = tagged_row(ArcadeCodeDraw, Draw(reward="a7", lower=0.25, upper=0.583), "tier", 0)
    assert (draw.tier, draw.reward, draw.upper) == (0, "a7", 0.583)
    grant = tagged_row(ArcadeGrant, Grant(items=[GrantedItem(item="StampC4", qty=1, below=0.1)]), "id", "a19")
    assert (grant.id, grant.items[0].item, grant.items[0].below) == ("a19", "StampC4", 0.1)
