"""How high a book's level can go: what raises it, and the library's levels."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from idleonwikibot.facts.talents.talent_book_library.library_book_max import (
    LIBRARY_BOOK_MAX,
)
from idleonwikibot.facts.talents.talent_max_routes import TALENT_MAX_ROUTES
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.talents.talent_book_library.talent_book import TalentBook
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos.talents.talent_book_library.talent_library_vip_repo import (
    TalentLibraryVipRepo,
)

if TYPE_CHECKING:
    from pydantic import BaseModel

    from idleonwikibot.core.extract.facts import Fact
    from idleonwikibot.repos._core.version import Version
    from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
        TaskShopUpgradeRepo,
    )
    from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import (
        VaultUpgradeRepo,
    )
    from idleonwikibot.repos.world_3.construction.salt_lick.salt_lick_repo import (
        SaltLickRepo,
    )
    from idleonwikibot.repos.world_5.sailing.artifacts.sailing_artifact_repo import (
        SailingArtifactRepo,
    )
    from idleonwikibot.repos.world_6.summoning.summoning_win_bonus_repo import (
        SummoningWinBonusRepo,
    )


class TalentBookLevels:
    """How high a book's level can go: what raises it, and the library's levels."""

    if TYPE_CHECKING:
        artifacts: SailingArtifactRepo | None
        def fact[M: BaseModel](self, fact: Fact[M]) -> M | None: ...
        merits: TaskShopUpgradeRepo | None
        salts: SaltLickRepo | None
        vault: VaultUpgradeRepo | None
        version: Version
        wins: SummoningWinBonusRepo | None

    def _raised(self, found: dict[int, list[TalentBook]]) -> None:
        """The routes that set a talent's most levels without a book: a merit, a dream cloud, a vault upgrade."""
        routes = self.fact(TALENT_MAX_ROUTES)
        for route in [] if routes is None else routes.routes:
            talent, kind = int(route["talent"]), str(route["kind"])
            if kind == "merit" and self.merits is not None:
                row = self.merits.get(f"{route['shop']}:{route['row']}")
                if row is None:
                    self.version.problem(f"TalentBookRepo: merit shop {route['shop']} has no row {route['row']}")
                    continue
                per = int(route["per"])
                found[talent].append(TalentBook(
                    kind=SourceKind.Code, reference=f"merit {route['shop']}:{route['row']}",
                    name=f"World {int(route['shop']) + 1} Merit Shop", named_by=SourceNamedBy.World,
                    low=per, high=per * int(float(row.max_level)), origin=TALENT_MAX_ROUTES.name))
            elif kind == "dream":
                level = int(route["level"])
                found[talent].append(TalentBook(
                    kind=SourceKind.Code, reference=f"dream {route['cloud']}", name=f"Dream Cloud #{route['cloud']}",
                    named_by=SourceNamedBy.Row, low=level, high=level, origin=TALENT_MAX_ROUTES.name))
            elif kind == "vault" and self.vault is not None:
                upgrades = self.vault.as_list
                at = int(route["upgrade"])
                if at >= len(upgrades):
                    self.version.problem(f"TalentBookRepo: the Upgrade Vault has no upgrade {at}")
                    continue
                upgrade = upgrades[at]
                most = int(float(upgrade.value) * float(upgrade.max_level))
                found[talent].append(TalentBook(
                    kind=SourceKind.Code, reference=f"vault {at}", name=f"Upgrade Vault: {upgrade.name}",
                    named_by=SourceNamedBy.Row, low=int(float(upgrade.value)), high=most,
                    origin=TALENT_MAX_ROUTES.name))

    def _library(self, found: dict[int, list[TalentBook]]) -> None:
        """The VIP shelf's books, at the Library's highest book level."""
        rule = self.fact(LIBRARY_BOOK_MAX)
        if rule is None:
            return
        # Built only where the rule is read: an older build's lists lack the shelf.
        vip = Loader.for_version(self.version).get(TalentLibraryVipRepo)
        most, more = rule.base, ""
        for term in rule.terms:
            highest = self._highest(term)
            if highest is None:
                more = more or self._grows(term)
            else:
                most += highest
        for shelf in vip.as_list:
            found[int(shelf.talent_id)].append(TalentBook(
                kind=SourceKind.Code, reference=f"vip {shelf.index}",
                name=f"Talent Book Library, VIP shelf at {float(shelf.membership_required):g}% VIP membership",
                named_by=SourceNamedBy.Row, low=None, high=most, more=more, origin=LIBRARY_BOOK_MAX.name))

    def _highest(self, term: dict[str, int | str]) -> int | None:
        """A term of the Library's highest book level at its own highest; None for one with no top."""
        kind, index = term["kind"], int(term.get("index", 0))
        if kind in ("atom", "achievement"):
            return int(term["levels"])
        if kind == "salt_lick" and self.salts is not None and index < len(self.salts.as_list):
            lick = self.salts.as_list[index]
            return int(float(lick.base_bonus) * int(lick.max_level))
        if kind == "merit" and self.merits is not None:
            row = self.merits.get(f"{term['shop']}:{term['row']}")
            return None if row is None else int(float(row.bonus_per_level) * float(row.max_level))
        if kind == "artifact" and self.artifacts is not None and index < len(self.artifacts.as_list):
            artifact = self.artifacts.as_list[index]
            return int(float(artifact.base_bonus) * _best_form(artifact))
        if kind != "win_bonus":
            self.version.problem(f"TalentBookRepo: the Library's {kind} term has no highest read")
        return None

    def _grows(self, term: dict[str, int | str]) -> str:
        """How the game words a term with no top: the summoning win bonus's own text."""
        if term["kind"] == "win_bonus" and self.wins is not None:
            for bonus in self.wins.as_list:
                if int(bonus.index) == int(term["index"]):
                    return str(bonus.description).replace("_", " ")
        return str(term["kind"])


#: What each form's main-bonus line multiplies the artifact's bonus by.
FORM_TIMES = {"doubled": 2, "tripled": 3, "quadrupled": 4, "quintupled": 5, "sixtupled": 6, "seventupled": 7}


def _best_form(artifact: Any) -> int:
    """The most an artifact's forms multiply its main bonus by, as their lines say (1 for none)."""
    best = 1
    for form in ("ancient", "eldritch", "sovereign", "omnipotent", "transcendent", "verisimilitude"):
        line = str(getattr(artifact, f"{form}_bonus", "") or "")
        for word, times in FORM_TIMES.items():
            if f"main bonus is {word}" in line.replace("_", " "):
                best = max(best, times)
    return best
