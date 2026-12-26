"""``Module:Companion/data.json``: every companion the game has released (`CompanionRepo`), in its
``CompanionDB`` order; a shelved row (its bonus the developer's sentence saying it is not in the game)
is left out, since nobody can obtain it."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.repos.account.pets import index as pets


class CompanionShown(d.Shown[pets.Companion]):
    """A companion's name as a Cargo query carries it."""

    name_key: str

    @classmethod
    def of(cls, one: pets.Companion, source: Source, **given: object) -> CompanionShown:
        return super().of(one, source, name_key=name_key(one.shown_name))


class Companion(d.Subject):
    """``Module:Companion/data.json``'s rows as a data-only table: ``Module:Companion`` draws them itself."""

    place = d.Place("Pets")

    companions = d.Table(
        pets.CompanionRepo, key="name", row=CompanionShown, where="released", order="order", notes=False,
        names={"id": "internalName", "bonus2": "bonusUpgraded", "pool": "groupOrder"},
        caps=(pets.CompanionRepo, "internalName"),
        hidden=("desc", "desc2", "sprite_offset_y", "large_sprite_offset_y", "sprite_offset_x", "display_name",
                "released"),
        written=("bonus2", "tournament_power_plus", "upgrade_cost", "group", "pool", "band",
                 "chances", "bundle"))
