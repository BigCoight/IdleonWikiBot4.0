"""The Jelly Operator screen's own words for its cells and fevers.

The screen draws them from lists written into its code, indexed by the cell
under the mouse (``this._DN1``) or by the fever picked (``Research[7][13]``)::

    this._DT1=""+"Amoeba Plasmid ... Bruhollio".split(" ")[0|this._DN1], ...MainAtkCD...
    this._DT2=""+("_,_,_,Boosts_SPD_of_Adjacent_Cells_by_"+JellyOperation("OrganelleSPD",0,99)
                  +"x,Takes_Aggro_during_Critical_Condition,...").split(",")[0|this._DN1]
    this._DT1=""+"+10%_All_DMG +15%_All_SPD ...".split(" ")[0|this._DN1],this._DT1="PASSIVE;"+...
    "COLD RASH SEPSIS NAUSEA RABIES PLAGUE".split(" ")[0|c.asNumber(...("Research")[7][13])]
    this._DT1=""+"{1.01x_DMG|every_second 2.00x_DMG ...".split(" ")[0|...[7][13]],this._DL2=this._DT1.split("|")

**A cell's special is ``_`` where it has none**, and the screen draws nothing
for it. The Organelle's is joined around the ``OrganelleSPD`` rule; the record
keeps ``{`` where that rule's value goes. **A fever's effect is lines joined by
``|``**, drawn one under the other. The first fever's effect opens with a ``{``
the screen replaces with nothing and draws as it stands.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

FEVER = r'\.split\(" "\)\[0\|c\.asNumber\(a\.engine\.getGameAttribute\("Research"\)\[7\]\[13\]\)\]'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"Jelly screen {what}: {len(found)} different matches")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def read_jelly_screen(root: Node, source: bytes) -> Record:
    """``cell_names``, ``cell_specials``, ``cell_passives``, ``fever_names`` and
    ``fever_effects`` (each a list of lines).

    Raises:
        FactNotFound: If a list is missing or not the shape above.
    """
    text = text_of(root, source)
    names = _one(
        r'this\._DT1=""\+"([A-Za-z ]+)"\.split\(" "\)\[0\|this\._DN1\],'
        r'1e6>q\._customBlock_JellyOperation\("MainAtkCD"',
        text,
        "cell names",
    )[0].split(" ")
    special = _one(
        r'this\._DT2=""\+\("([^"]*)"\+q\._customBlock_JellyOperation\("OrganelleSPD",0,99\)\+"([^"]*)"\)'
        r'\.split\(","\)\[0\|this\._DN1\]',
        text,
        "cell specials",
    )
    passives = _one(
        r'this\._DT1=""\+"([^"]+)"\.split\(" "\)\[0\|this\._DN1\],this\._DT1="PASSIVE;"\+this\._DT1',
        text,
        "cell passives",
    )[0].split(" ")
    fevers = _one(r'"([A-Z ]+)"' + FEVER, text, "fever names")[0].split(" ")
    effects = _one(
        r'this\._DT1=""\+"([^"]+)"' + FEVER + r',this\._DL2=this\._DT1\.split\("\|"\)', text, "fever effects"
    )[0].split(" ")
    specials = (special[0] + "{" + special[1]).split(",")
    if len(specials) != len(names):
        raise FactNotFound(f"Jelly screen: {len(names)} cell names and {len(specials)} specials")
    if len(passives) > len(names):
        raise FactNotFound(f"Jelly screen: {len(names)} cell names and {len(passives)} passives")
    if len(effects) != len(fevers):
        raise FactNotFound(f"Jelly screen: {len(fevers)} fever names and {len(effects)} effects")
    return {
        "cell_names": names,
        "cell_specials": specials,
        "cell_passives": passives,
        "fever_names": fevers,
        "fever_effects": [effect.split("|") for effect in effects],
    }


class JellyScreenRecord(Model):
    """The ``jelly_screen`` record."""

    cell_names: list[str]
    cell_specials: list[str]
    cell_passives: list[str]
    fever_names: list[str]
    fever_effects: list[list[str]]


JELLY_SCREEN = Fact(
    name="jelly_screen",
    at=WHOLE_FILE,
    about="the Jelly Operator screen's cell names, passives and specials, and its fevers",
    read=read_jelly_screen,
    gives=JellyScreenRecord,
)
