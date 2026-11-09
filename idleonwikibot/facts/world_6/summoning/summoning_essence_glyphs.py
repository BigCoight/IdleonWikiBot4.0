"""The Summoning essences' icons, read from the list the Summoning screen builds.

The screen draws each unlocked essence's icon as one character of a bitmap font,
taken by the essence's number from a text its behaviour pushes onto its own
``_GenINFO`` when it starts, and its count beside it::

    e.setFont(getFont(628)), this._DT1 = ("" + this._GenINFO[139]).charAt(_), e.drawString(this._DT1, ...)

It draws ``round(7 + Spelunk("DoWeHaveLoreN1", 4, 0))`` of them: the base count,
and one more once a lore boss is beaten (the lore read is 1 or 0). So the
essences are the text's first ``base + 1`` characters.

The screen draws from the same text in the same font again (the selected
upgrade's essence); every draw must agree. The record holds the font and the
whole text: the essence numbered ``n`` (from 0, the stones' order) is its
``n``-th character. The text runs past the essences; the screen reads its later
characters elsewhere.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Json]) -> Record:
    """The one font and text every draw reads.

    Raises:
        FactNotFound: If two draws read another font or text.
    """
    draws = {(str(one["font"]), str(one["glyphs"])) for one in rows(holes, "draws")}
    if len(draws) != 1:
        raise FactNotFound(f"the Summoning screen draws its essence icons from {sorted(draws)}, not one font and text")
    ((font, glyphs),) = draws
    essences = int(str(holes["base"])) + 1
    if len(glyphs) < essences:
        raise FactNotFound(f"the Summoning screen draws {essences} essences from a text of {len(glyphs)} characters")
    return {"font": int(font), "glyphs": glyphs[:essences]}


class SummoningEssenceGlyphsRecord(Model):
    """The ``summoning_essence_glyphs`` record."""

    #: The bitmap font the icons are drawn in.
    font: int
    #: One character per essence, the essence numbered ``n`` at position ``n``.
    glyphs: str


SUMMONING_ESSENCE_GLYPHS = Fact(
    name="summoning_essence_glyphs",
    at=WHOLE_FILE,
    about="the character and font each Summoning essence's icon is drawn as",
    read=Pieces(
        anchor=Literal("SummRockUnlocked"),
        pieces=(
            '$_ = round($base + Spelunk("DoWeHaveLoreN1", $_, 0))',
            Each('$_.setFont($_.getFont($font)), this._DT1 = ("" + this._GenINFO[$glyphs]).charAt($_)', into="draws"),
        ),
        holes={"base": Int(), "font": Int(), "glyphs": Pushed()},
        record=_record,
    ),
    gives=SummoningEssenceGlyphsRecord,
    place=Place("Summoning"),
)
