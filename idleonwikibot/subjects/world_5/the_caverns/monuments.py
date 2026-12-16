"""The monuments (Bravery, Justice, Wisdom) and the Dawg Den's amplifiers.

A monument has bonuses that unlock by hours, eight each
(`MonumentUnlockRepo`), and rewards a run can give, ten each
(`MonumentRewardRepo`). A reward's value (``MonumentROGbonuses``): below 30 it
is linear, that much per level; at 30 and above it decays toward a cap,
``0.1 * ceil(level / (250 + level) * 10 * value)``, so the value is the cap.

The Bravery monument's foes and lines are `BraveryEnemyRepo` and
`BraveryLineRepo`; the Justice monument's end-of-run lines `JusticeEndingFacts`.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Any

from idleonwikibot.core.wiki.curves import curve, fitted_curve
from idleonwikibot.core.wiki.numbers import whole_or_float
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import shipped, spaced
from idleonwikibot.models.world_5.the_caverns.monuments.monument import Monument
from idleonwikibot.models.world_5.the_caverns.monuments.monument_reward import (
    MonumentReward,
)
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_enemy_repo import (
    BraveryEnemyRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_line_repo import (
    BraveryLineRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_overflow_name_facts import (
    BraveryOverflowNameFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_case_repo import (
    JusticeCaseRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_ending_facts import (
    JusticeEndingFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_rule_facts import (
    JusticeRuleFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_repo import MonumentRepo
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_repo import (
    MonumentRewardRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_wave_facts import (
    MonumentRewardWaveFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_rules import MonumentRules
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_unlock_repo import (
    MonumentUnlockRepo,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.amp_debuff_facts import (
    AmpDebuffFacts,
)
from idleonwikibot.repos.world_5.the_caverns.the_den.den_amplifier_repo import (
    DenAmplifierRepo,
)

#: What the game writes in every slot of a monument it has not made yet.
UNMADE = re.compile(r"Monument \d+")


def made(source: Source) -> list[Monument]:
    """The monuments the build has made, in the game's order: those whose rewards are not all
    the placeholder text of an empty slot. Names are ``HolesInfo[41]``."""
    return [
        one for one in source.repo(MonumentRepo).as_list
        if any(not UNMADE.fullmatch(reward.description) for reward in one.rewards)
    ]
#: A reward value at or above this decays toward it rather than adding per level,
#: as its repository row holds it.
DECAYS_FROM = MonumentReward.DECAYS_FROM

#: Score multi per amplifier level, in hundredths (``AmpMulti``'s coefficients).
AMP_SCORE = pending((11, 9, 8, 10, 8, 7, 10, 7))
#: Each amplifier's most levels (``AmpStoneMAX``).
AMP_MAX = pending((100, 100, 20, 100, 30, 20, 24, 40))


#: How a stacking kind reads on a reward card: summed with others, or a factor of its own.
BUFF_TYPES = {"added": "Additive", "percent group": "Additive", "multiplier group": "Additive",
              "percent": "Multiplicative", "multiplier": "Multiplicative"}

#: The rule a monument's rewards are worked in, which reads its own reward
#: ``Holes("MonumentROGbonuses", t, n)`` (the Bonuses Multi) for the others.
MONUMENT_RULE = "Holes.MonumentROGbonuses"
SELF_READ = re.compile(r"^Holes\('MonumentROGbonuses', [^,]+, (\d+)\)$")


def buff_types(source: Source) -> dict[str, str]:
    """How each reward stacks in the stat it feeds, by ``<monument>:<reward>``,
    read from the stat's formula (`StatBonusRepo`): "Additive" where it is
    summed with other bonuses, "Multiplicative" where it is a factor of its
    own, and the stat it feeds. A reward the monument's own rule reads (its
    Bonuses Multi) is read there, for every monument."""
    found: dict[str, set[tuple[str, str]]] = {}
    own: dict[int, set[str]] = {}
    for stat in source.repo(StatBonusRepo).as_list:
        name = stat.name or ""
        for grant in stat.grants:
            if grant.repository == "MonumentRewardRepo":
                found.setdefault(grant.key, set()).update(
                    (BUFF_TYPES[one], name) for one in grant.stacks if one in BUFF_TYPES)
        if stat.id == MONUMENT_RULE:
            for term in stat.unresolved:
                matched = SELF_READ.match(term.term)
                if matched:
                    own.setdefault(int(matched.group(1)), set()).update(
                        BUFF_TYPES[one] for one in term.stacks if one in BUFF_TYPES)
    # A way read in an unnamed rule says no more than the same way in a named stat.
    out = {key: "; ".join(f"{word} ({where})" if where else word for word, where in sorted(ways)
                          if where or not any(other == word and named for other, named in ways))
           for key, ways in found.items() if ways}
    for reward, words in own.items():
        for monument in (one.index for one in made(source)):
            out.setdefault(f"{monument}:{reward}", " / ".join(sorted(words)) + " (its sum multiplies the other rewards)")
    return out


def monument_rows(source: Source) -> list[dict[str, Any]]:
    """Each monument: its unlocks by hours, and its rewards with value and kind.

    An unlock past the list of hours has no hours and is left out. A reward's
    ``wave`` is the first wave it can be offered at (`MonumentRewardWaveFacts`).
    """
    unlocks = source.repo(MonumentUnlockRepo).as_list
    rewards = source.repo(MonumentRewardRepo).as_list
    waves = source.repo(MonumentRewardWaveFacts)
    stacking = buff_types(source)
    monuments = []
    for built in made(source):
        at, name = built.index, built.name
        mine = [one for one in rewards if one.monument == at]
        monuments.append({
            "monument": at,
            "name": name,
            "unlocks": [
                {"hours": whole_or_float(one.hours_required), "bonus": spaced(shipped(one.description))}
                for one in sorted(unlocks, key=lambda one: one.position)
                if one.monument == at and one.hours_required is not None
            ],
            "rewards": [
                {
                    "bonus": spaced(shipped(one.description)),
                    "decays": whole_or_float(one.value) >= DECAYS_FROM,
                    "value": whole_or_float(one.value),
                    **({"curve": drawn} if (drawn := fitted_curve(one.bonus_curve)) is not None else {}),
                    **_wave(waves.get(f"{at}:{one.position}")),
                    **({"stacks": stacking[key]} if (key := f"{at}:{one.position}") in stacking else {}),
                }
                for one in sorted(mine, key=lambda one: one.position)
            ],
        })
    return monuments



def _wave(found: Any) -> dict[str, int]:
    return {} if found is None else {"wave": int(found.wave)}


#: A formula linear in the level: ``5 * L``, ``1 + L``, ``L / 10``, ``2 + 3 * L``.
LINEAR = re.compile(r"^(?:(?P<base>[\d.]+) \+ )?(?:(?P<per>[\d.]+) \* )?L(?: / (?P<under>[\d.]+))?$")


def _filled(formula: str) -> dict[str, Any]:
    """An amplifier's fill: its ``curve`` where the formula is linear in the level, else the ``formula``."""
    found = LINEAR.match(formula)
    if found is None:
        return {"formula": formula}
    per = float(found.group("per") or 1) / float(found.group("under") or 1)
    return {"curve": curve("add", per=per, base=float(found.group("base") or 0))}


def bravery_lines(source: Source) -> dict[str, Any]:
    """The Bravery monument's foes and their lines, and its two endings.

    The game holds more lines than foe names; a line past the names is the
    foe the game names by `BraveryOverflowNameFacts` (its text, then a number
    from 1), blank where that rule was not read.
    """
    endings = source.repo(BraveryLineRepo).as_list
    overflow = source.repo(MonumentRules).only(BraveryOverflowNameFacts)
    foes = source.repo(BraveryEnemyRepo).as_list
    named = sum(1 for one in foes if one.name is not None)

    def foe(at: int, name: Any) -> str:
        if name is not None:
            return spaced(shipped(name))
        return spaced(shipped(overflow.name(at + 1 - named))) if overflow is not None else ""

    return {
        "foes": [
            {"foe": foe(at, one.name), "line": "" if one.line is None else spaced(shipped(one.line))}
            for at, one in enumerate(foes)
        ],
        "defeat": [spaced(shipped(one.text)) for one in endings if one.kind == "defeat"],
        "fled": [spaced(shipped(one.text)) for one in endings if one.kind == "fled"],
    }


def justice_endings(source: Source) -> dict[str, str]:
    """The Justice monument's two end-of-run lines: ``none`` (no chest collected) and ``chests``."""
    return {one.kind: spaced(shipped(one.text)) for one in source.repo(JusticeEndingFacts).as_list}


def effects(field: str, scaled: str) -> list[dict[str, Any]]:
    """A verdict's effects as the game writes them (``c-1.h2``), one per letter.

    ``_`` is no effect. A letter in ``scaled`` has its amount multiplied by
    ``ceil((case_number + 1) / 5)`` when the case is heard.
    """
    out: list[dict[str, Any]] = []
    for part in field.split("."):
        if part in ("", "_"):
            continue
        letter, amount = part[0], part[1:]
        out.append({"currency": letter, "amount": whole_or_float(amount), "scaled": letter in scaled})
    return out


def justice_case_rows(source: Source) -> list[dict[str, Any]]:
    """Every case the Justice monument can bring, in the game's order.

    Who brings it (`npc`, by `npcIndex`), what they say (``{`` and ``}`` are
    amounts the game fills when the case is heard), what approving and
    rejecting do, and which currency the game checks before allowing approval
    (`approveCheck`: ``coincheck``, ``popcheck``, ``chestcheck``,
    ``dismisscheck`` or ``no``).
    """
    rules = source.repo(MonumentRules).only(JusticeRuleFacts)
    rows: list[dict[str, Any]] = []
    for _key, one in sorted(source.repo(JusticeCaseRepo).items(), key=lambda item: item[1].index):
        rows.append(
            {
                "case": one.index,
                "npcIndex": one.npc_index,
                "npc": str(one.npc) if one.npc is not None else None,
                "text": spaced(shipped(one.text)),
                "approve": effects(one.approve_effects, one.scaled_currencies),
                "reject": effects(one.reject_effects, one.scaled_currencies),
                "approveCheck": one.approve_check,
                **(_chosen(one.index, _plain(rules.picks), _plain(rules.redraws)) if rules is not None else {}),
                **(_changed(one.index, _plain(rules.changes)) if rules is not None else {}),
            }
        )
    return rows


def _plain(rows: Sequence[Model]) -> list[dict[str, Any]]:
    """The rule's rows as the game's facts write them: each test's set keys only."""
    return [one.model_dump(by_alias=True, exclude_none=True) for one in rows]


def _chosen(case: int, picks: list[dict[str, Any]], redraws: list[dict[str, Any]]) -> dict[str, Any]:
    """How the picker brings a case (`JusticeRuleFacts`): ``appears``, the tests of each pick that can
    give it; ``redrawn``, the tests under which a draw of it is drawn again (empty: always).
    A case no pick names is drawn at random among the rest."""
    appears = [{"when": one["when"]} for one in picks
               if case in one.get("cases", []) or one.get("from", case + 1) <= case <= one.get("to", case - 1)]
    redrawn = []
    for one in redraws:
        plain = [atom for atom in one["when"] if "case" in atom and "plus" not in atom]
        if plain and all(_holds(case, atom["case"], atom["value"]) for atom in plain):
            redrawn.append([atom for atom in one["when"] if atom not in plain])
    out: dict[str, Any] = {}
    if appears:
        out["appears"] = appears
    if redrawn:
        out["redrawn"] = redrawn
    return out


def _changed(case: int, changes: list[dict[str, Any]]) -> dict[str, Any]:
    """The changes a verdict on this case makes beyond its own effects: ``changes``, each a currency
    (``stat``, a letter) or a mark, its new ``value`` and its other tests."""
    out = []
    for one in changes:
        about = [atom for atom in one["when"] if "case" in atom and "plus" not in atom]
        if about and all(_holds(case, atom["case"], atom["value"]) for atom in about):
            out.append({key: value for key, value in one.items() if key != "when"}
                       | {"when": [atom for atom in one["when"] if atom not in about]})
    return {"changes": out} if out else {}


def _holds(case: int, op: str, value: float) -> bool:
    return {"==": case == value, "!=": case != value, "<": case < value, "<=": case <= value,
            ">": case > value, ">=": case >= value}[op]


def justice_change_rows(source: Source) -> list[dict[str, Any]]:
    """The Justice monument's changes tied to no one case (`JusticeRuleFacts`): those a speaker's
    arrival, a mark held or each case makes. Each: a currency (``stat``, a letter) or a mark, its new
    ``value`` (the game's expression, currencies by letter and marks by name), and its tests."""
    rules = source.repo(MonumentRules).only(JusticeRuleFacts)
    if rules is None:
        return []
    loose = [one for one in _plain(rules.changes)
             if not any("case" in atom and "plus" not in atom for atom in one["when"])]
    return [{"at": at, **one} for at, one in enumerate(loose, start=1)]


def amplifier_rows(source: Source) -> list[dict[str, Any]]:
    """The Dawg Den's amplifiers: name, effect, score multi per level, most levels.

    ``formula`` is what fills the effect's ``{``, on ``L`` the amplifier's level
    (`AmpDebuffFacts`), where the game's rule was read; a formula that is linear
    in the level is published as its ``curve`` instead (`_linear`).
    """
    formulas = source.repo(AmpDebuffFacts)
    rows = []
    for one in source.repo(DenAmplifierRepo).as_list:
        found = formulas.get(str(one.index))
        rows.append({
            "amplifier": one.index,
            "name": spaced(shipped(one.name)),
            "effect": spaced(shipped(one.description)),
            "scorePerLevel": AMP_SCORE[one.index] / 100,
            "maxLevel": AMP_MAX[one.index],
            **(_filled(found.formula) if found is not None else {}),
        })
    return rows
