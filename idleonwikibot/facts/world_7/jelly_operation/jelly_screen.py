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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Text, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The cell under the mouse, and the fever picked.
CELL = "this._DN1"
FEVER = "Research[7][13]"


def _record(holes: dict[str, Json]) -> Record:
    """The lists, the Organelle's special joined around ``{``, each effect split
    into its lines.

    Raises:
        FactNotFound: If the cells' or fevers' lists differ in length.
    """
    names, passives, fevers = entries(holes, "names"), entries(holes, "passives"), entries(holes, "fevers")
    specials: list[Json] = [*(dug(holes, str, "special_head") + "{" + dug(holes, str, "special_tail")).split(",")]
    effects = entries(holes, "effects")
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
        "fever_effects": [[*dug(effect, str).split("|")] for effect in effects],
    }


class JellyScreenRecord(Model):
    """The ``jelly_screen`` record."""

    cell_names: list[str]
    cell_specials: list[str]
    cell_passives: list[str]
    fever_names: list[str]
    fever_effects: list[list[str]]


#: Each list is the one the screen writes where it is drawn: the names before
#: a cell's damage, the passives before ``PASSIVE;``, the fevers' names before
#: they are drawn and their effects before they are split into lines.
JELLY_SCREEN = Fact(
    name="jelly_screen",
    at=WHOLE_FILE,
    about="the Jelly Operator screen's cell names, passives and specials, and its fevers",
    read=Pieces(
        anchor=Literal("PASSIVE;"),
        pieces=(
            f'this._DT1 = "" + $names.split(" ")[{CELL}], 1000000 > $_ ? $_ : $_',
            f'this._DT2 = "" + ($special_head + JellyOperation("OrganelleSPD", 0, 99) + $special_tail).split(",")[{CELL}]',
            f'this._DT1 = "" + $passives.split(" ")[{CELL}], this._DT1 = "PASSIVE;" + this._DT1',
            f'this._DT1 = "" + $fevers.split(" ")[{FEVER}], $_.drawString(this._DT1, $$$)',
            f'this._DT1 = "" + $effects.split(" ")[{FEVER}], this._DL2 = this._DT1.split("|")',
        ),
        holes={
            "names": Words(" "), "special_head": Text(), "special_tail": Text(), "passives": Words(" "),
            "fevers": Words(" "), "effects": Words(" "),
        },
        record=_record,
    ),
    gives=JellyScreenRecord,
    place=Place("Jelly Operation"),
)
