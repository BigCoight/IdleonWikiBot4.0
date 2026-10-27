"""One monster's page: what it is, where it stands, and what it drops.

The infobox is three of this project's models read in a fixed order -- the
monster's own
numbers, the map it is on, and the two neighbours a reader walks the world by --
and the order is what the wiki's template expects rather than anything derived.

The paragraph under it comes from none of them. The game does not say how a boss
is summoned or that a monster only spawns thirty times a day; a person wrote
that on the wiki, and `prose.py` is where it is read from.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import drops, template
from idleonwikibot.core.wiki.prose import for_enemy
from idleonwikibot.core.wiki.source import Source, chest_name
from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo

#: How close the solver has to get before the answer is rounded to two places.
TOLERANCE = 0.1


def defence_for_no_damage(attack: int) -> float:
    """The defence at which this monster's hit does nothing.

    The wiki shows it beside the monster's own defence, because it is the number
    a player is actually shopping for. It is the root of the game's own damage
    curve, found by Newton's method: the curve has no closed form, and the two
    functions here are its value and its slope.
    """

    def value(x: float) -> float:
        return float(x**2.5 + 500 * attack * x**0.8 - 200 * attack**2 + 100 * attack)

    def slope(x: float) -> float:
        return float(2.5 * x**1.5 + 400 * attack * x**-0.2)

    guess = 1.0
    while abs(value(guess) / slope(guess)) > TOLERANCE:
        guess = guess - value(guess) / slope(guess)
    return round(guess, 2)


def infobox(enemy: Enemy, source: Source) -> str:
    """The block at the top of the page.

    Returns:
        The template call, or nothing at all for a monster the game registers
        and says nothing else about. A page of empty fields would read as a
        monster with no health rather than as an entry nothing describes.
    """
    details = enemy.details
    if details is None:
        return ""
    place = enemy.map_data
    walk = enemy.navigation
    attack = details.damages[0] if details.damages else 0
    notes = for_enemy(enemy.internal_name)
    return template.block(
        "InfoEnemy",
        [
            ("image", f"{details.name} Walking.gif"),
            ("attack", attack),
            ("health", details.monster_hp_total),
            ("defence", details.defence),
            ("speed", details.move_speed),
            ("exp", details.exp_given),
            ("respawn", details.respawn_time),
            ("defence0", defence_for_no_damage(int(attack))),
            ("area", place.map.name if place else ""),
            ("world", place.world if place else ""),
            ("crystal", _yes_no(walk.has_crystal) if walk else ""),
            ("crystalname", _named(walk.crystal_name, source) if walk else ""),
            ("hascard", _yes_no(walk.has_card) if walk else ""),
            ("nextenemy", _named(walk.next, source) if walk else ""),
            ("prevenemy", _named(walk.prev, source) if walk else ""),
            ("notes", notes or ""),
        ],
        # A monster that deals no damage and one whose damage nobody recorded
        # are different claims, and the template shows the first as a zero.
        # `notes` joins them where the page carries the parameter, which is 109
        # of the 138 monsters read: an empty one is a line, and no line is not.
        always=("attack", "health", "defence") + (("notes",) if notes is not None else ()),
    )


def _yes_no(flag: bool) -> str:
    return "yes" if flag else "no"


def _named(internal: str | None, source: Source) -> str:
    """A neighbour, by the name a reader knows it by rather than its id."""
    return source.enemy_name(internal) if internal else ""


def page(enemy: Enemy, source: Source) -> str:
    """The whole page for one monster."""
    out = infobox(enemy, source)
    if enemy.details is None or enemy.drops is None or not enemy.drops.drops:
        return out.rstrip("\n")
    out += template.inline("DropTable/head", f"Droptable for {enemy.details.name}") + "\n"
    out += "".join(drops.row(one, source) for one in enemy.drops.drops)
    return out.rstrip("\n")


def pages(source: Source) -> list[tuple[str, str]]:
    """Every monster's page, by the name the wiki files it under.

    **Everything the game registers gets a page here**, companions and forges
    and nests included. What reaches the wiki is decided at upload, by
    `omit.py`, so the export stays the full picture a person can diff.
    """
    return [
        (
            chest_name(
                enemy.internal_name, str(enemy.display_name or enemy.internal_name)
            ),
            page(enemy, source),
        )
        for _key, enemy in source.repo(EnemyRepo).items()
    ]
