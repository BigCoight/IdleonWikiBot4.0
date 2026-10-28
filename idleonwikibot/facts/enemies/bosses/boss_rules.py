"""What the game's code decides about a boss fight that ``BossDetails`` does not say.

``BossDetails[b]`` holds a boss's health, defence, EXP and keys per difficulty,
and damage lists. The door (``_event_BossDoor2``) copies the chosen
difficulty's health and defence into ``BossInfo[b]``; each boss scene's
``init`` then sets ``BossHP``. Six rules are read where the engine applies
them:

**Health** (each scene's ``init``). ``BossHP`` is ``BossInfo[b][1]``, the row's
health; or that times a multiplier per difficulty (Kattlekruk); or a
``Thingies`` formula on a save counter (the Emperor)::

    BossHP = base * ratio ** OptionsListAccount[counter]

**Difficulties** (the door). Only the bosses the door names can be raised
above the first difficulty.

**Damage row** (each scene). ``BossDmgValuesZ``, the list the attacks index,
is ``BossDetails[row][4 + difficulty]``; the door loads the boss's own row, and a
scene may load another.

**Hits that are not a damage list.** The Emperor's hit takes
``PlayerHPmax / divisor`` (at most ``cap``) and heals it ``heal`` of its
health; a minion alive ``delay`` milliseconds on Kattlekruk's map heals it
``percent`` of its health per difficulty; on one map a hit ends the round.

**Kills** (``MonsterKill``). Each kill handler rolls ``MonsterDrops[key]``
``rolls`` times, ``key`` chosen by difficulty, then splices items into the
drops: a crystal always, and others on a merit purchased
(``Tasks[2][world][index] / per > random + offset``), some only while a save
counter is below a limit.

**World-boss spawns.** A world boss spawns
``min(cap, ⌊(OptionsListAccount[counter] - offset) ** power⌋)`` times.

Each rule is found from a name or string its code holds and read on the syntax
and canonical trees; a scene's span is a byte range between tree nodes.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.enemies.bosses.boss_rules_reader import BossFightRules
from idleonwikibot.models.enemies.bosses.boss_rules import BossRules
from idleonwikibot.repos._core.places import Place

BOSS_RULES = Fact(
    name="boss_rules",
    at=WHOLE_FILE,
    about="boss fight health, difficulties, damage rows and hits, the drops each kill rolls and splices, and world-boss spawns",
    read=BossFightRules(),
    gives=BossRules,
    place=Place("Bosses"),
)
