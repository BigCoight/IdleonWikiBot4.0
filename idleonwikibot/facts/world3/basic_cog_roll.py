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

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: A tier's lowest level: the level below which the tier before it is given.
LEVEL = re.compile(r"(\d+)>\w+\.asNumber\(this\._GenINFO\[21\]\)\?this\._dummynumber2=(\d)")
#: A tier's highest body suffix.
MOST = re.compile(r'"Cog(\d)A"\+Math\.min\(\w+\._customBlock_WorkbenchStuff\("CogRewardPsuffix",'
                  r"this\._dummynumber4/\(3\+\w+\.asNumber\(this\._TRIGGEREDtext\)\),0\),(\d+)\)")
#: The code a rating below ``3 + tier`` gives.
BROKEN = re.compile(r'this\._DummyText="Cog(\d)(A\d\d)"')
#: A body's code and its name in the cog naming.
BODY = re.compile(r'"([AB]\d)"==\w+\.substring\(4,6\)\?\(\w+=[\w.]+\("DNSM"\),\w+=\w+\.string\([\w.]+\("DNSM"\)'
                  r'\.h\.KTMdznn3\)\+"(\w*?)_?Cog"\)')


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_basic_cog_roll`."""
    levels = {match.group(2): int(match.group(1)) for match in LEVEL.finditer(code)}
    # Level `n` below gives tier n - 1: the tier from `n` is the next one.
    from_level = {str(int(tier) + 1): level for tier, level in levels.items()}
    most = {match.group(1): int(match.group(2)) for match in MOST.finditer(code)}
    bodies = {match.group(1): match.group(2) or "Cog" for match in BODY.finditer(code)}
    broken = {match.group(2) for match in BROKEN.finditer(code)}
    if sorted(most) != ["0", "1", "2", "3"] or sorted(from_level) != ["1", "2", "3"] or len(bodies) != 10 or len(broken) != 1:
        raise FactNotFound(f"the basic cog roll: tiers {sorted(most)}, levels {from_level}, bodies {sorted(bodies)}, broken {broken}")
    return {"fromLevel": from_level, "most": most, "bodies": bodies, "broken": broken.pop()}


def read_basic_cog_roll(root: Node, source: bytes) -> Record:
    """``{"fromLevel": {tier: level}, "most": {tier: suffix}, "bodies": {code: name}}``.

    Raises:
        FactNotFound: If the roll is not in the shape above.
    """
    return _read(text_of(root, source))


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
    read=read_basic_cog_roll,
    gives=BasicCogRollRecord,
)
