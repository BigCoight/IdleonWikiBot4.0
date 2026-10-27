"""When a mob drops an Omega Arcade Ball, which the game keeps in the kill handler::

    in a scene that is not the tutorial, on a map but 216, outside the Lava Ahole,
    1 == MenagerieStuff("UnlockOwned", 6, 0)
    && MenagerieStuff("OmegaArcBallChance", 0, 0) * TotalStats("Drop_Rarity") > random()
    && (OptionsListAccount[625] += 1, OptionsListAccount[626] += 1, DropSomething("ArcBallOmega", ...))

so Drop Rarity multiplies the chance, and each ball found (``OptionsListAccount[626]``) makes the
next rarer, through the chance's own rule.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.world_2.arcade.omega_ball_drop import OmegaBallDrop
from idleonwikibot.repos._core.places import Place

OMEGA_BALL_DROP = Fact(
    name="omega_ball_drop",
    at=WHOLE_FILE,
    about="when a kill drops an Omega Arcade Ball: the unlock it needs and the count the chance falls with",
    read=Pieces(
        anchor=Literal("ArcBallOmega"),
        pieces=(
            Same(
                'engine.getCurrentSceneName().indexOf("Tutorial") == -1 && CurrentMap != $map'
                ' && engine.getCurrentSceneName().indexOf("wLavaAhole") == -1'
                ' && MenagerieStuff("UnlockOwned", $unlock, 0) == 1'
                ' && MenagerieStuff("OmegaArcBallChance", 0, 0) * TotalStats("Drop_Rarity") > random.randomFloat()'
                " && (OptionsListAccount[$_] = round(OptionsListAccount[$_] + 1),"
                " OptionsListAccount[$found] = round(OptionsListAccount[$found] + 1),"
                ' DropSomething("ArcBallOmega", 1, 0, 0, 0, $_, 0, $_, $_))'
            ),
        ),
        holes={"map": Int(0, 999), "unlock": Int(0, 99), "found": Int(0, 999)},
        record=lambda holes: dict(holes),
    ),
    gives=OmegaBallDrop,
    publish=OneRow("omega_ball_drop", place=Place("Arcade")),
)
