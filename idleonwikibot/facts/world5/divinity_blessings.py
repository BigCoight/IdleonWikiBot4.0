"""What a Divinity blessing is paid in, and the most level it is bought to.

The blessing screen prices a god's next level at ``GodsInfo[g][4] *
GodsInfo[g][5] ^ level`` and takes it from the currency the god's index picks::

    0==g||8==g||4==g||2==g ? (Gaming[0] ...)       Bits
    : 1==g ? (Sailing[1][0] ...)                   Treasure
    : 3==g||6==g ? (Money ...)                     Coins
    : (Divinity[39] ...)                           Atoms (``GiveAtoms`` adds to it)

while the level is under ``Divinity("BlessingMaxLV")``, ``round(100 + ...)``:
100 before the Coral Kid, Minehead, vault and jelly bonuses that raise it.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The game's store each currency is taken from, as the purchase reads it.
CURRENCIES = {
    'getGameAttribute("Gaming")[0]': "Bits",
    'getGameAttribute("Sailing")[1][0]': "Treasure",
    'getGameAttribute("Money")': "Coins",
    'getGameAttribute("Divinity")[39]': "Atoms",
}

_GUARD = '"BlessingMaxLV",0,0)&&('
_BRANCH = re.compile(r"((?:\d+==\w+\._GenINFO\[\d+\]\|\|)*\d+==\w+\._GenINFO\[\d+\])\?\(\w+\._DN2=([^,]+?),")
_OTHERWISE = re.compile(r":\(\w+\._DN2=([^,]+?),")
_MOST = re.compile(r'"BlessingMaxLV"==\w+\)return Math\.round\((\d+)\+')


def _currency(read: str) -> str:
    for store, name in CURRENCIES.items():
        if read.endswith(store) or read.endswith(store + ")"):
            return name
    raise FactNotFound(f"a blessing is paid from {read[:80]!r}, which is no currency named here")


def read_divinity_blessings(root: Node, source: bytes) -> Record:
    """``{"currencies": {"0": "Bits", ...}, "otherwise": "Atoms", "maxLevel": 100}``.

    Raises:
        FactNotFound: If the purchase or the max level is not where it is read.
    """
    return read_blessings_in(text_of(root, source))


def read_blessings_in(text: str) -> Record:
    """:func:`read_divinity_blessings` on the code's text."""
    at = text.find(_GUARD)
    most = _MOST.search(text)
    if at < 0 or most is None:
        raise FactNotFound("the blessing purchase or BlessingMaxLV is not in this build's code")
    purchase = text[at + len(_GUARD):at + len(_GUARD) + 2500]
    currencies: dict[str, str] = {}
    last = 0
    for branch in _BRANCH.finditer(purchase):
        name = _currency(branch.group(2))
        for god in re.findall(r"(\d+)==", branch.group(1)):
            currencies[god] = name
        last = branch.end()
    otherwise = _OTHERWISE.search(purchase, last)
    if not currencies or otherwise is None:
        raise FactNotFound("the blessing purchase picks no currency by god")
    return {"currencies": dict(sorted(currencies.items(), key=lambda one: int(one[0]))),
            "otherwise": _currency(otherwise.group(1)), "maxLevel": int(most.group(1))}


class DivinityBlessingsRecord(Model):
    """The ``divinity_blessings`` record."""

    currencies: dict[str, str]
    otherwise: str
    max_level: int


DIVINITY_BLESSINGS = Fact(
    name="divinity_blessings",
    at=WHOLE_FILE,
    about="what a Divinity blessing is paid in, and the most level it is bought to",
    read=read_divinity_blessings,
    gives=DivinityBlessingsRecord,
)
