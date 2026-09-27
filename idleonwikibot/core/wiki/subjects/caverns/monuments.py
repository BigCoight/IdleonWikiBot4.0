"""The monuments (Bravery, Justice, Wisdom) and the Dawg Den's amplifiers.

Monuments read three `HolesInfo` entries: the hours at which bonuses unlock
(``[30]``), the bonuses themselves, eight per monument (``[31]``), and the
rewards a run can give, ten per monument (``[32]``). A reward's value per level
is ``HolesInfo[37][10 * monument + i]`` (``MonumentROGbonuses``): below 30 it
is linear, that much per level; at 30 and above it decays toward a cap,
``0.1 * ceil(level / (250 + level) * 10 * value)``, so the value is the cap.

The Bravery monument's lines are ``[33]`` to ``[36]``.
"""

from __future__ import annotations

from itertools import zip_longest
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.caverns.holes_info import (
    MONUMENT_HOURS,
    MONUMENT_REWARDS,
    MONUMENT_UNLOCKS,
    holes_info,
    number,
    said,
)

#: The monuments with pages, in the game's order (``HolesInfo[41]``).
MONUMENTS = ("Bravery", "Justice", "Wisdom")
#: Unlock bonuses and rewards per monument.
UNLOCKS_EACH, REWARDS_EACH = 8, 10
#: Each reward's value per level, or its cap.
REWARD_VALUES = 37
#: A reward value at or above this decays toward it rather than adding per level.
DECAYS_FROM = 30

#: The Bravery monument's lines: the foes, what each says, and the story's
#: endings when the run is lost and when it is fled.
BRAVERY_FOES, BRAVERY_FOE_LINES, BRAVERY_DEFEAT, BRAVERY_FLED = 33, 34, 35, 36

#: The Dawg Den's amplifiers: name and effect, two entries each.
AMPLIFIERS = 28
#: Score multi per amplifier level, in hundredths (``AmpMulti``'s coefficients).
AMP_SCORE = (11, 9, 8, 10, 8, 7, 10, 7)
#: Each amplifier's most levels (``AmpStoneMAX``).
AMP_MAX = (100, 100, 20, 100, 30, 20, 24, 40)


def monument_rows(source: Source) -> list[dict[str, Any]]:
    """Each monument: its unlocks by hours, and its rewards with value and kind."""
    info = holes_info(source)
    hours = [number(h) for h in info[MONUMENT_HOURS]]
    monuments = []
    for at, name in enumerate(MONUMENTS):
        unlocks = info[MONUMENT_UNLOCKS][at * UNLOCKS_EACH : (at + 1) * UNLOCKS_EACH]
        rewards = []
        for i in range(REWARDS_EACH):
            spot = at * REWARDS_EACH + i
            if spot >= len(info[MONUMENT_REWARDS]):
                break
            value = number(info[REWARD_VALUES][spot])
            rewards.append({
                "bonus": said(info[MONUMENT_REWARDS][spot]),
                "decays": value >= DECAYS_FROM,
                "value": value,
            })
        monuments.append({
            "monument": at,
            "name": name,
            "unlocks": [{"hours": h, "bonus": said(b)} for h, b in zip(hours, unlocks, strict=False)],
            "rewards": rewards,
        })
    return monuments


def bravery_lines(source: Source) -> dict[str, Any]:
    """The Bravery monument's foes and their lines, and its two endings.

    The game holds one more line than foe names; that line's foe is left blank.
    """
    info = holes_info(source)
    foes, lines = info[BRAVERY_FOES], info[BRAVERY_FOE_LINES]
    return {
        "foes": [
            {"foe": said(f), "line": said(line)}
            for f, line in zip_longest(foes, lines, fillvalue="")
        ],
        "defeat": [said(line) for line in info[BRAVERY_DEFEAT]],
        "fled": [said(line) for line in info[BRAVERY_FLED]],
    }


def amplifier_rows(source: Source) -> list[dict[str, Any]]:
    """The Dawg Den's amplifiers: name, effect, score multi per level, most levels."""
    entries = holes_info(source)[AMPLIFIERS]
    return [
        {
            "amplifier": at,
            "name": said(entries[2 * at]),
            "effect": said(entries[2 * at + 1]),
            "scorePerLevel": AMP_SCORE[at] / 100,
            "maxLevel": AMP_MAX[at],
        }
        for at in range(len(entries) // 2)
    ]
