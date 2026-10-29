"""Boss statistics."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import FigureRows, values_of, whole_of
from idleonwikibot.models.enemies.bosses.boss_details import BossAttack, BossDetails
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import boss_attacks, bosses, difficulties
from idleonwikibot.repos._core.places import Place

#: Lists at the start of a boss's row, one per statistic, each holding the three
#: difficulties in order.
HEALTH = section_column(0)
DEFENCE = section_column(1)
EXP = section_column(2)
KEYS = section_column(3)

#: Where the per-difficulty damage lists begin. One list per difficulty, in the
#: same order as the ladders above.
FIRST_DAMAGE = section_column(4)


class BossDetailRepo(Repository[BossDetails]):
    """Each boss at each difficulty, keyed by the monster's internal name.

    The section is six bosses; an entry here is a boss *and* a difficulty, so
    six rows become eighteen -- `wolfA` through `Boss6C`.

    **Attacks keep their damage whether or not anyone knows the attack's
    name.** Keying them by a hand-written name and padding the unknowns with the
    word `filler` makes the duplicates collide and loses 19 of the 122 values.
    """

    boss_rows = Section(FigureRows, "BossDetails")
    place = Place("Bosses")
    names_from = NameSource.MONSTER

    def build(self) -> None:
        names = bosses()
        letters = difficulties()
        rows = values_of(self.boss_rows)
        if len(rows) != len(names):
            self.version.problem(
                f"BossDetails holds {len(rows)} boss/bosses but "
                f"overrides/tables/enemy_tables.toml names {len(names)}"
            )
        for index, row in enumerate(rows):
            if index >= len(names):
                continue
            self._read_boss(names[index], letters, row)

    def _read_boss(self, boss: str, letters: tuple[str, ...], row: list[list[int | float]]) -> None:
        needed = FIRST_DAMAGE + len(letters)
        if len(row) < needed:
            self.version.problem(
                f"BossDetails[{boss}] holds {len(row)} list(s); expected at "
                f"least {needed} -- four ladders and one damage list per "
                f"difficulty"
            )
            return
        attack_names = boss_attacks().get(boss, ())
        longest = max((len(row[FIRST_DAMAGE + tier]) for tier in range(len(letters))), default=0)
        if len(attack_names) > longest:
            self.version.problem(
                f"enemy_tables names {len(attack_names)} attack(s) for {boss} and its "
                f"longest damage list holds {longest}; the names are by position"
            )
        for tier, letter in enumerate(letters):
            ladders = (row[HEALTH], row[DEFENCE], row[EXP], row[KEYS])
            if any(len(ladder) <= tier for ladder in ladders):
                self.version.problem(
                    f"BossDetails[{boss}] has no {letter} value in one of its "
                    f"four statistic ladders"
                )
                continue
            self.add(
                f"{boss}{letter}",
                BossDetails(
                    internal_name=f"{boss}{letter}",
                    health=whole_of(row[HEALTH][tier]),
                    defence=whole_of(row[DEFENCE][tier]),
                    exp=whole_of(row[EXP][tier]),
                    keys=whole_of(row[KEYS][tier]),
                    attacks=[
                        BossAttack(
                            index=position,
                            damage=whole_of(damage),
                            name=(
                                attack_names[position]
                                if position < len(attack_names)
                                else None
                            ),
                        )
                        for position, damage in enumerate(row[FIRST_DAMAGE + tier])
                    ],
                ),
            )
