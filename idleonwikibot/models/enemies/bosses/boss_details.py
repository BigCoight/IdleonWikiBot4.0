"""A boss's statistics at one difficulty."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ShippedName


class BossAttack(Model):
    """One of a boss's attacks.

    ``index`` is the attack's position in the game's damage list and is the only
    identity it has: the game ships the numbers with no names attached. ``name``
    is filled in from `overrides/tables/enemy_tables.toml` where somebody has worked
    out what the attack is called, and is left off where nobody has.

    **The number is the identity the game gives; the name is an annotation.**
    Keying attacks by name and padding the unknowns with the word ``filler``
    makes the duplicates collide and discards **19 of the game's 122 damage
    values** -- `Boss4A` publishing two attacks where the game ships seven.
    """

    index: Count
    damage: Count
    name: str | None = None

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name or f'Attack {self.index + 1}'}: {self.damage}"


class BossDetails(Model):
    """One boss at one difficulty, keyed by the monster's internal name.

    ``BossDetails`` is six bosses, each holding four three-wide ladders --
    health, defence, experience, keys -- and then one damage list per
    difficulty. So a row of the section is a boss and an entry here is a boss
    *and* a difficulty: `wolfA`, `wolfB`, `wolfC`.
    """

    internal_name: str
    health: Count
    defence: Count
    exp: Count
    keys: Count
    attacks: list[BossAttack] = []

    #: The boss's shipped name -- `wolfA` is `Amarok`. The same for all three
    #: difficulties, because the difficulty is this project's key, not the
    #: game's.
    display_name: ShippedName = None

    class Meta:
        match_on = "internal_name"
        show = ("keys",)
        hide = ("internal_name",)

    def render(self) -> str:
        return f"{self.internal_name}: {self.health} HP"
