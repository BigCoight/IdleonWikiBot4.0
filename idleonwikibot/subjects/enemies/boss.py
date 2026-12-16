"""``Module:Bosses/data.json``: the boss fights (`BossEntryRepo`), the world bosses' spawns (`WorldBossRepo`),
the Emperor's showdowns (`ShowdownsRepo`).

- **A boss's page is its first difficulty's monster's**, as the wiki names it. The Chaotic and third
  difficulties are labelled with what the game's name for their monster adds to the boss's (``Chaotic Amarok``
  is ``Chaotic``); the first is the wiki's ``Normal``. Images are the wiki's files. Attacks carry no names: the
  game ships none, and the wiki's are the editors' notes on ``Data:Boss Notes``.
- **Showdowns**: each reward as the game's screen writes it (``$`` and ``{`` the value, ``}`` the multiplier),
  the health of any showdown ``L`` and the position in ``rewards`` (one cycle) of its reward as formulas in the
  calculator gadget's language, and each showdown of the cycles listed.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.numbers import multiplier
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.enemies.bosses.boss_entry import (
    BossDifficulty,
    BossEntry,
    BossHit,
    Showdowns,
    WorldBossEntry,
)
from idleonwikibot.models.enemies.numbers import positional as number
from idleonwikibot.repos.enemies.bosses.boss_entry_repo import (
    BossEntryRepo,
    ShowdownsRepo,
    WorldBossRepo,
)

#: The wiki's name for the first difficulty; the game names only the others.
FIRST = "Normal"
#: The cycles of rewards the showdowns table lists, numbered from 1.
CYCLES = d.page_rows(1, 3, why="Module:Bosses lists the first two cycles of rewards; the Emperor's showdowns have no last")
#: The wiki's image for each difficulty, by position.
IMAGES = ("{page} (boss).png", "{page} (Chaotic boss).png", "{page} (Nightmare boss).png")


class DifficultyShown(d.Shown[BossDifficulty]):
    """A difficulty's label, the wiki's name for its monster, and its image."""

    label: str
    name: str
    image: str


class HitShown(d.Shown[BossHit]):
    """A minion's name, as the wiki names the monster."""

    name: str | None = None

    @classmethod
    def of(cls, one: BossHit, source: Source, **given: object) -> HitShown:
        return super().of(one, source, name=source.enemy_name(one.id) if one.id else None)


class BossShown(d.Shown[BossEntry]):
    """A boss's page, its hit, and its difficulties as the wiki names them."""

    page: str
    hit: HitShown | None
    difficulties: list[DifficultyShown]

    @classmethod
    def of(cls, one: BossEntry, source: Source, **given: object) -> BossShown:
        names = [source.enemy_name(row.id) for row in one.difficulties]
        boss = names[1].split(" ", 1)[1] if len(names) > 1 and " " in names[1] else names[-1]
        labels = [FIRST] + [name.removesuffix(boss).strip() or name for name in names[1:]]
        return super().of(one, source, page=names[0], hit=HitShown.of(one.hit, source) if one.hit else None,
                          difficulties=[DifficultyShown.of(row, source, label=label, name=name,
                                                           image=IMAGES[at].format(page=names[0]))
                                        for at, (row, label, name) in enumerate(zip(one.difficulties, labels, names,
                                                                                    strict=True))])


class WorldBossShown(d.Shown[WorldBossEntry]):
    """A world boss's name, as the wiki names the monster."""

    name: str

    @classmethod
    def of(cls, one: WorldBossEntry, source: Source, **given: object) -> WorldBossShown:
        return super().of(one, source, name=source.enemy_name(one.id))


class ShowdownsShown(d.Shown[Showdowns]):
    """The formulas, each reward's words, and each showdown listed."""

    health_formula: str
    reward_formula: str
    rewards: list[str | None]
    rows: list[dict[str, object]]

    @classmethod
    def of(cls, one: Showdowns, source: Source, **given: object) -> ShowdownsShown:
        said = [reward.text.replace("$", "{").replace("{", number(reward.value)).replace(
            "}", multiplier(Percent.to_factor(reward.value))) if reward is not None else None for reward in one.rewards]
        return super().of(
            one, source,
            health_formula=cost_formula.check(
                f"{cost_formula.number(one.base)} * pow({cost_formula.number(one.ratio)}, L - 1)"),
            reward_formula=cost_formula.check(f"(L - 1) % {one.cycle}"), rewards=said,
            rows=[{"showdown": won + 1, "health": one.health.after(won), "reward": said[won % one.cycle]}
                  for won in range((CYCLES.start - 1) * one.cycle, (CYCLES.stop - 1) * one.cycle)])


class Bosses(d.Subject):
    """The boss fights and world bosses as data-only tables, and the showdowns as the page's values:
    ``Module:Bosses`` draws them itself."""

    place = d.Place("Bosses")

    bosses = d.Table(BossEntryRepo, key="boss", row=BossShown, notes=False)
    worldBosses = d.Table(WorldBossRepo, key="name", row=WorldBossShown, notes=False)  # noqa: N815 - the module's name for the table
    showdowns = d.Values(ShowdownsRepo, row=ShowdownsShown, one=True)
