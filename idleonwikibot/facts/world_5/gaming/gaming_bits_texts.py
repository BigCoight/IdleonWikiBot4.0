"""The lines the Gaming screens draw beside a bits multiplier, as the game words them.

Each is the screen's own line around the multiplier it shows: the words before
the save's count, between the count and the value, and after the value.

    Log Book        "You have discovered " N " sprout species, which gives you a x" V "₣ multiplier"
    King Rat        "You've reclaimed " N " of the Rat King's crowns, which gives you a x" V "₣ multiplier"
    Immortal Snail  "All sprouts give x" V "₣"
    Bog Log         "x" V "₣"
    Mutation        "Sprouts have a " V "% chance to evolve", and on the next line "each growth cycle, and give more ₣"

``N`` is the count the multiplier grows with; ``V`` the multiplier. The Mutation
upgrade's chance is drawn as the rule's chance times ``mutation_scale`` (a percent,
to two places).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_5.gaming.gaming_bits_texts import GamingBitsTexts
from idleonwikibot.repos._core.places import Place

#: Each line, as the screen writes it: its words as holes.
DRAWN = (
    'this._DT = $species_before + this._DN1 + $species_between + NotateNumber(this._GenINFO[73], "Small") + $species_after',
    'this._DT = $crowns_before + Research[11].length + $crowns_between'
    ' + NotateNumber(GamingStatType("RatBitMulti", 0, 0), "Small") + $crowns_after',
    'this._DT = $snail_before + NotateNumber(GamingStatType("SnailStuff", 2, 0), "Big") + $snail_after',
    'this._DT = $log_before + NotateNumber(max(1, GamingStatType("LogGameMulti", 0, 0)), "Small") + $log_after',
    '($line = $step) == $first ? this._DT = $mutation_before'
    ' + floor(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0) * $hundredths) / $percent + $mutation_after'
    ' : $line == $second ? this._DT = $mutation_next : $rest',
)

#: The holes, by the line they belong to.
LINES = {
    "species": ("species_before", "species_between", "species_after"),
    "crowns": ("crowns_before", "crowns_between", "crowns_after"),
    "snail": ("snail_before", "snail_after"),
    "log": ("log_before", "log_after"),
    "mutation": ("mutation_before", "mutation_after", "mutation_next"),
}

#: What stands between a line's words: ``]`` the count the value grows with, ``{`` the value,
#: and a space where the screen starts a new line.
MARKS = {"species": ("]", "{"), "crowns": ("]", "{"), "snail": ("{",), "log": ("{",), "mutation": ("{", " ")}


def _marked(holes: dict[str, Json], names: tuple[str, ...], marks: tuple[str, ...]) -> str:
    """A line's words with its marks between them, spaced."""
    return spaced("".join(dug(holes, str, name) + mark for name, mark in zip(names, (*marks, ""), strict=True)))


GAMING_BITS_TEXTS = Fact(
    name="gaming_bits_texts",
    at=WHOLE_FILE,
    about="the lines the Gaming screens draw beside the Log Book's, King Rat's, the snail's, the Bog Log's and the Mutation upgrade's bits",
    read=Pieces(
        anchor=(Literal("_sprout_species,_which_gives_you_a_x"), Literal("All_sprouts_give_x")),
        pieces=DRAWN,
        holes={**{hole: Text() for holes in LINES.values() for hole in holes},
               "first": Code(), "second": Code(), "line": Code(), "step": Code(), "rest": Code(),
               "hundredths": Number(), "percent": Number()},
        record=lambda holes: {**{line: _marked(holes, names, MARKS[line]) for line, names in LINES.items()},
                              "mutation_scale": dug(holes, float, "hundredths") / dug(holes, float, "percent")},
    ),
    gives=GamingBitsTexts,
    place=Place("Gaming"),
)
