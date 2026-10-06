"""``Module:Equinox/data.json``: the Equinox's dream upgrades and challenges.

- **Upgrades** (`EquinoxUpgradeRepo`): each dream upgrade, in the game's order, with
  its text, its highest level before dream clouds raise it, and what a level adds.
  The Equinox font draws ``{`` as a plus sign; ``}`` is the level times what a
  level adds, where it adds anything.
- **Dreams** and **Nightmares** (`EquinoxChallengeRepo`): every dream cloud
  challenge, in the game's order, with its reward. The game keeps dreams and
  nightmares in one list and draws the challenges from position 37 on in its
  nightmare font; the tables split them there.
- **The bar** (`EquinoxBarRepo`): what the Equinox bar takes to fill, by the
  upgrade levels bought, from the game's ``BarFillReq``.

The keys the unconverted ``Module:Equinox`` reads (``upgrades``,
``challenges``, ``bar``) are published beside the declared tables until
nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.equinox.equinox_bar_repo import EquinoxBarRepo
from idleonwikibot.repos.equinox.equinox_challenge_repo import EquinoxChallengeRepo
from idleonwikibot.repos.equinox.equinox_upgrade_repo import EquinoxUpgradeRepo

#: The first challenge the game draws as a nightmare, counted from 1.
NIGHTMARES = 37


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


class Equinox(Subject):
    """The Equinox's dream upgrades, its dreams and nightmares, and its bar."""

    upgrades = Table(
        EquinoxUpgradeRepo, key="name", caption="Dream Upgrades", style="text-align:center",
        columns=[
            col.picture("Upgrade", file="Dream Upgrade {position}.png", id="upgrade", name="name", sep="<br>"),
            col.text("Description", "upgrade", id="description", without_totals=True,
                     fill={"{": "+", "}": col.per_level(field="added_per_level")}),
            col.note("Unlocks", id="unlocks"),
        ],
    )
    dreams = Table(
        "dream_challenges", key="number", caption="Dream Clouds",
        columns=[
            col.number("№", "number"),
            col.text("Dream", "challenge", id="dream"),
            col.text("Upgrade/Unlock", "reward"),
        ],
    )
    nightmares = Table(
        "nightmare_challenges", key="number", caption="Equinox Nightmares",
        columns=[
            col.text("Nightmare", "challenge", id="nightmare"),
            col.text("Upgrade/Unlock", "reward"),
        ],
    )
    bar = Table(
        EquinoxBarRepo, key="upgrade_levels",
        columns=[
            col.number("Upgrade Number", "upgrade_levels", id="upgrade"),
            col.amount("Requirement", "fill_required", id="fill"),
        ],
    )

    def added_per_level(self, one: Any) -> float | None:
        """What a level adds, None where it adds nothing (its mark then stays unfilled)."""
        return one.bonus_per_level or None

    def challenges(self) -> list[dict[str, Any]]:
        """Every challenge with its place in the game's list, from 1."""
        return [{"number": at, "challenge": one.challenge, "reward": one.reward}
                for at, one in enumerate(self.source.repo(EquinoxChallengeRepo).as_list, 1)]

    def dream_challenges(self) -> list[dict[str, Any]]:
        return [one for one in self.challenges() if one["number"] < NIGHTMARES]

    def nightmare_challenges(self) -> list[dict[str, Any]]:
        return [one for one in self.challenges() if one["number"] >= NIGHTMARES]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Equinox`` reads until its tables are drawn from ``_tables``."""
        return {
            "upgrades": [
                {"name": said(one.name), "text": said(one.upgrade), "maxLevel": one.max_level,
                 "perLevel": one.bonus_per_level}
                for one in self.source.repo(EquinoxUpgradeRepo).as_list
            ],
            "challenges": [
                {"text": said(one.challenge), "reward": said(one.reward)}
                for one in self.source.repo(EquinoxChallengeRepo).as_list
            ],
            "bar": [
                {"upgrades": one.upgrade_levels, "fill": one.fill_required}
                for one in self.source.repo(EquinoxBarRepo).as_list
            ],
        }
