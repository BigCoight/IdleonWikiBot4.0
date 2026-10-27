"""``Module:Lab Rotation/data.json``: what the Laboratory's Chip Repository sells each week.

The week's roll runs in ``Module:Lab Rotation`` (it depends on the date a page
is drawn on); this page holds what the roll reads, all from the game:

- **Chips** (`LabChipRepo`) and **jewels** (`LabJewelRepo`), by their place in
  the game's lists, which is what the roll draws. ``slots`` says which slots
  can roll one (chip 1 draws all but the last ``chipOneShort`` chips).
  ``swap`` is the index shown in its place, and ``swapWhen`` whether that is
  ``always`` or only ``withoutBling``.
- **The rule** (`LAB_ROTATION`): the week's length, each slot's seed, the
  reroll's step and attempts, and the swap's ranges; the Jade Emporium upgrade
  that keeps the second range (`JadeEmporiumUpgradeRepo`), its name and text.
  ``blingNote`` is the generated note where that text and the code disagree:
  the text names jewels, the code also reaches the chips in the range.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.part import said
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models.world_4.laboratory.lab_rotation import LabRotation as Rule
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.laboratory.lab_chips.lab_chip_repo import LabChipRepo
from idleonwikibot.repos.world_4.laboratory.lab_jewels.lab_jewel_repo import LabJewelRepo
from idleonwikibot.repos.world_4.laboratory.lab_rotation_facts import LabRotationFacts
from idleonwikibot.repos.world_4.laboratory.laboratory_rules import LaboratoryRules
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade import (
    JadeEmporiumUpgrade,
)

CHIP_ONE = pending(1)
CHIP_TWO = pending(2)
JEWEL = pending(3)


def rule(source: Source) -> Rule:
    found: Rule = needs(source.repo(LaboratoryRules).only(LabRotationFacts), "the lab_rotation code fact")
    return found


def swapped(rule: Rule, index: int) -> tuple[int, str] | None:
    """The index shown in place of ``index``, and when: ``always`` or ``withoutBling``."""
    shown = max(rule.swap_least, index - rule.swap_by)
    if rule.always_from <= index <= rule.always_to:
        return shown, "always"
    if rule.bling_from <= index <= rule.bling_to:
        return shown, "withoutBling"
    return None


def _rows(rule: Rule, names: list[str], slots: list[list[int]]) -> list[dict[str, Any]]:
    out = []
    for index, name in enumerate(names):
        row: dict[str, Any] = {"index": index, "name": name, "slots": slots[index]}
        swap = swapped(rule, index)
        if swap is not None and slots[index]:
            row |= {"swap": swap[0], "swapWhen": swap[1]}
        out.append(row)
    return out


class LabRotation(Subject):
    """The Chip Repository's chips, jewels and weekly roll."""

    place = Place("Laboratory")

    name = "Lab Rotation"

    chips = Table("chip_rows", key="index", files={"file": "Lab - {name}.png"})
    jewels = Table("jewel_rows", key="index", files={"file": "Console Jewel {name}.png"})
    roll = Table("_no_rows", key="key", notes=False, values="roll_values")

    def chip_rows(self) -> list[dict[str, Any]]:
        found = rule(self.source)
        names = [said(one.name) for one in self.source.repo(LabChipRepo).as_list]
        first = len(names) - found.chip_one_short
        return _rows(found, names, [[CHIP_ONE, CHIP_TWO] if at < first else [CHIP_TWO] for at in range(len(names))])

    def jewel_rows(self) -> list[dict[str, Any]]:
        names = [said(one.name) for one in self.source.repo(LabJewelRepo).as_list]
        return _rows(rule(self.source), names, [[JEWEL]] * len(names))

    def _no_rows(self) -> list[Any]:
        return []

    def roll_values(self) -> dict[str, Any]:
        found = rule(self.source)
        bling = [one for one in self.source.repo(JadeEmporiumUpgrade).as_list if int(one.image_id) == found.bling]
        assert len(bling) == 1, f"Jade Emporium upgrade {found.bling}: {len(bling)} rows"
        chips = self.chip_rows()
        reached = [one["name"] for one in chips if one.get("swapWhen") == "withoutBling"]
        text = said(bling[0].bonus)
        return {
            "weekSeconds": found.week_seconds, "rollScale": found.roll_scale, "slotSeeds": found.slot_seeds,
            "chipOneShort": found.chip_one_short, "slotStep": found.slot_step, "rerollStep": found.reroll_step,
            "rerollAttempts": found.reroll_attempts, "bling": said(bling[0].name), "blingText": text,
            "blingNote": (
                f"The game's text says {said(bling[0].name)} adds new jewels; the code also lets chip slot 2"
                f" show {listed(reached)} only with it bought, and shows the chip {found.swap_by} places"
                " earlier in the list without it."
            ) if reached else None,
        }
