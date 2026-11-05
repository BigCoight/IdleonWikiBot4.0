"""Which animation a map's portal is drawn with, from the portal behaviour's own code.

The behaviour that tests ``"isEtcPortal"`` picks the portal's animation by the
map and the portal's ``_PortalID``, each arm an animation of the Portal sprite::

    50 > CurrentMap ? (0 == CurrentMap && 0 == this._PortalID ? setAnimation("orange") : setAnimation("green"))
    : 100 > CurrentMap ? ... : 350 > CurrentMap && ...

The behaviour writes the choice twice: in ``init``, as the portal is made, and
again where a portal opens as its map's kills are reached. The two differ in the
last world's town alone, where the second tests map 250 inside the band from
300 and so never applies; a town has no kills to reach. The rule is the copy
``init`` runs, the one testing map 300, as the bundle writes it; a repository
runs it for each portal, with ``this.actor.setAnimation("<animation>")`` bound to the
animation's name. The class's buff that turns a portal white is a separate
step after it and is not part of the rule.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.anchors import Literal, Screen
from idleonwikibot.facts.shapes.rules import ExpressionRule, RuleSet
from idleonwikibot.repos._core.places import Place

#: The portal behaviour: the one whose code tests a portal made for an event and draws the last world's portal.
PORTAL = Screen(holds=(Literal("isEtcPortal"), Literal("w7")))

PORTAL_ANIMATION = Fact(
    name="portal_animation",
    about="the animation each map's portal is drawn with, by the map and the portal's ID",
    at=WHOLE_FILE,
    read=RuleSet(
        {
            "animation": ExpressionRule(
                "a portal's animation",
                (("50", ">"), ("CurrentMap",), ("_PortalID",), ("setAnimation", "(", '"', "green"), ("300", "==")),
                kind="ternary_expression",
                within=PORTAL,
            ),
        },
    ),
    gives=Rules,
    place=Place("Maps"),
)
