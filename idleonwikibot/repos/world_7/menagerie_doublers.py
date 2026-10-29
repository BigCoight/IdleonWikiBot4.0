"""The Menagerie's upgrade doublers, by the save list each one fills.

A player puts a doubler on an upgrade, and the game pushes the upgrade's row onto
a save list (``Spelunk[52]`` for the Sushi Station); an upgrade's bonus is doubled
while its row is on it. The game's own rules say which list is which doubler:
``<Feature>DoublersLEFT`` is the owned count less that list's length, and
``<Feature>DoublersOwned`` is a Menagerie boost's quantity, whose text names it
("Sushi Station Upgrade Doublers").
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic import new_account
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import (
    MENAGERIE_DOUBLER_RULES,
)
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)

LEFT, OWNED = "LEFT", "Owned"

#: The ``MenagerieStuff`` branch a doubler's count reads its boost through.
BOOST = "BoostQTY"

#: What a boost's text starts with before its name: ``+{_``.
_LEAD = re.compile(r"^[+{_\s]+")


def _zero(*_: Any) -> int:
    return 0


def doubler_names(repo: AnyRepository, boosts: MenagerieBoostRepo) -> dict[str, str]:
    """Each save list of doubled upgrades, by term name, with the doubler's name in the game.

    Asked only where a fill has read such a list, so a build before the doublers
    does not ask for their rules.
    """
    rules = repo.rules(MENAGERIE_DOUBLER_RULES)
    if rules is None:
        return {}
    texts = {int(one.position): str(one.text) for one in boosts.as_list}
    found: dict[str, str] = {}
    for key, left in rules.items():
        owned = rules.get(key.removesuffix(LEFT) + OWNED) if key.endswith(LEFT) else None
        if owned is None:
            continue
        with new_account.recording(boundary=True) as lists:
            left.run(0, 0, bindings={"MenagerieStuff(...)": _zero})
        asked: list[tuple[Evaluated, Evaluated]] = []

        def menagerie(*arguments: Evaluated, asked: list[tuple[Evaluated, Evaluated]] = asked) -> Evaluated:
            asked.append((arguments[0], arguments[1] if len(arguments) > 1 else 0))
            return 0

        owned.run(0, 0, bindings={"MenagerieStuff(...)": menagerie, "Thingies(...)": _zero})
        boost = next((whole(t) for name, t in asked if name == BOOST), None)
        if boost in texts:
            name = spaced(_LEAD.sub("", texts[boost])).strip()
            found.update(dict.fromkeys(lists, name))
    return found


def doubled_by(filled: tuple[str, ...], names: dict[str, str]) -> str | None:
    """The doubler a fill's new-account reads name (:func:`doubler_names`), or None."""
    return next((names[term] for term in filled if term in names), None)
