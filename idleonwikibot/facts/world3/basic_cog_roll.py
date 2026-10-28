"""Which body a collected basic cog can take, per cog tier, from the cog reward handler.

A collected cog's tier comes from the account's highest Construction level::

    15 > level ? tier = 0 : 40 > level ? tier = 1 : 70 > level ? tier = 2 : tier = 3

Its body comes from a rating; a rating below ``3 + tier`` gives the broken body
``A00``, and otherwise the cog is ``Cog<tier>A<k>`` with one stat or
``Cog<tier>B<k>`` with more, ``k`` the rating's suffix capped per tier::

    "Cog2A" + Math.min(WorkbenchStuff("CogRewardPsuffix", rating / (3 + tier), 0), 3)

The cog naming names each body by its code: ``"A1" == code.substring(4, 6) ?
... + "Average_Cog"``, ``A0`` (and so ``A00``) plain ``Cog``.

The record: ``{"fromLevel": {"1": 15, ...}, "most": {"0": 1, ...}, "bodies": {"A0": "Cog", "A1": "Average", ...},
"broken": "A00"}``, ``broken`` the code a low rating gives on every tier.
"""

from __future__ import annotations

import re

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A basic cog's name as the reward writes it: ``Cog`` and its tier, ``A``
#: for a basic body, and the body's two digits once it is rolled.
NAMED = re.compile(r"Cog(\d)A$")
BROKEN = re.compile(r"Cog\d(A\d\d)$")
BODY = re.compile(r"[AB]\d$")
#: A body's name: its suffix before ``_Cog``, or ``Cog`` alone.
BODY_NAME = re.compile(r"(\w*?)_?Cog$")


def _record(holes: dict[str, Json]) -> Record:
    """The tiers, bodies and broken body read from the reward and the name list.

    Raises:
        FactNotFound: If the roll is not four tiers, ten bodies and one broken body.
    """
    tiers = [dug(one, int) for one in entries(holes, "tier")]
    levels = dict(zip(tiers, [dug(one, int) for one in entries(holes, "level")], strict=True))
    # Level `n` below gives tier n - 1: the tier from `n` is the next one.
    from_level: dict[str, Json] = {str(tier + 1): level for tier, level in levels.items()}
    prefixes = [dug(one, str) for one in entries(holes, "prefix")]
    most: dict[str, Json] = {
        found.group(1): value
        for prefix, value in zip(prefixes, [dug(one, int) for one in entries(holes, "most")], strict=True)
        if (found := NAMED.match(prefix))
    }
    codes = [dug(one, str) for one in entries(holes, "code")]
    bodies: dict[str, Json] = {
        code: (named.group(1) if (named := BODY_NAME.match(suffix)) else "") or "Cog"
        for code, suffix in zip(codes, [dug(one, str) for one in entries(holes, "suffix")], strict=True)
        if BODY.match(code)
    }
    broken = {found.group(1) for text in entries(holes, "text") if (found := BROKEN.match(dug(text, str)))}
    if sorted(most) != ["0", "1", "2", "3"] or sorted(from_level) != ["1", "2", "3"] or len(bodies) != 10 or len(broken) != 1:
        raise FactNotFound(f"the basic cog roll: tiers {sorted(most)}, levels {from_level}, bodies {sorted(bodies)}, broken {broken}")
    return {"fromLevel": from_level, "most": most, "bodies": bodies, "broken": broken.pop()}


class BasicCogRollRecord(Model):
    """The ``basic_cog_roll`` record."""

    from_level: dict[str, int]
    most: dict[str, int]
    bodies: dict[str, str]
    broken: str


BASIC_COG_ROLL = Fact(
    name="basic_cog_roll",
    at=WHOLE_FILE,
    about="which body a collected basic cog can take on each cog tier, and the level each tier starts at",
    read=Pieces(
        anchor=(Literal("ConTab"), Literal("Cog0A00"), Literal("Average_Cog")),
        pieces=(
            Each("$level > this._GenINFO[21] ? this._dummynumber2 = $tier : $_"),
            Each('$prefix + min(WorkbenchStuff("CogRewardPsuffix", $_, 0), $most)'),
            Each("$code == $_.substring(4, 6) ? $_ = DNSM.h.KTMdznn3 + $suffix : $_"),
            Each("this._DummyText = $text"),
        ),
        holes={
            "level": Int(), "tier": Int(), "prefix": Text(), "most": Int(),
            "code": Text(), "suffix": Text(), "text": Text(),
        },
        record=_record,
    ),
    gives=BasicCogRollRecord,
    place=Place("Construction"),
)
