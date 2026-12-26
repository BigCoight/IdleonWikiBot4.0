"""Every bonus the game stops counting, on one list: the rows `HiddenCaps` notes and those of the upgrade
systems that note their own caps (`views/upgrade_caps.py`), each as the pages list a bonus.

A row the bonus index lists is its entry there. One it does not (no stat's formula reads it) is made from the
row's own face, with the words the code that caps it reads. A row is listed by its name before it was told
apart, unless another capped row of its system has that name.
"""

from __future__ import annotations

from collections import Counter

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, face_of
from idleonwikibot.models._core.term_row import words_of
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.joined_view import JoinedView
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import by_name
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import BonusCapRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
from idleonwikibot.views.picture_index import RowPictures
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import BonusListingRow
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusName, BonusRows
from idleonwikibot.views.plumbing.bonus_index.bonus_wordings import BonusWordings
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import (
    HiddenCap,
    HiddenCaps,
    Loaded,
)
from idleonwikibot.views.upgrade_cap_parts import Part
from idleonwikibot.views.upgrade_caps import Cap, system_caps, system_parts


class HeldCaps(Model):
    """One row's hidden caps: those `HiddenCaps` notes, or its upgrade system's own."""

    hidden_caps: list[HiddenCap] = Field(default=[], exclude=True)
    upgrade_caps: tuple[Cap, ...] = Field(default=(), exclude=True)
    #: Each place an upgrade's amount is capped in on its own.
    cap_parts: tuple[Part, ...] = Field(default=(), exclude=True)


class HeldCapsOfRow(View[HeldCaps]):
    """Every capped row's caps, by ``<repository>|<key>``."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    noted: HiddenCaps

    def build(self) -> None:
        source = Loaded(self.version)
        parts = system_parts(source)
        for row, held in self.noted.items():
            self.add(row, HeldCaps(hidden_caps=held.caps))
        for row, caps in system_caps(source).items():
            self.add(row, HeldCaps(upgrade_caps=caps, cap_parts=parts.get(row, ())))


def _slot(one: BonusEntry) -> int:
    """Which of its row's effects a bonus is, the first where the row has one."""
    return one.slot or 0


class CappedEntries(View[BonusEntry]):
    """Each capped row as the bonus index holds it, by ``<repository>|<key>``: of its effects, the one capped."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    held: HeldCapsOfRow
    entries: BonusEntryRepo
    caps: BonusCapRepo

    def build(self) -> None:
        listed: dict[str, list[BonusEntry]] = {}
        for one in self.entries.as_list:
            listed.setdefault(f"{one.repository}|{one.key}", []).append(one)
        for row, held in self.held.items():
            repository, _, key = row.partition("|")
            effects = sorted(listed.get(row) or [self._unlisted(repository, key)], key=_slot)
            capped = [one for one in effects if one.slot is not None and one.slot in [cap.slot for cap in held.hidden_caps]]
            self.add(row, (capped or effects)[0])

    def _unlisted(self, repository: str, key: str) -> BonusEntry:
        """A row no stat's formula reads, from its own face."""
        row = Loaded(self.version).repo(by_name(repository)).get(key)
        text = next((bonus.grant.text for cap in self.caps.as_list for bonus in cap.bonuses
                     if (bonus.grant.repository, bonus.grant.key) == (repository, key) and bonus.grant.text), "") or words_of(row)
        face = BonusFace(text=text) if row is None else face_of(row, None, text)
        return BonusEntry.given(BonusKey(repository, key, None, text), face)


class CappedNames(View[BonusName]):
    """How each capped row is listed, by ``<repository>|<key>``."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    capped: CappedEntries
    names: BonusRows

    def build(self) -> None:
        found = [(row, self.names.get(one.bonus.listed) or self.names.unlisted(one)) for row, one in self.capped.items()]
        shared = Counter((one.system, one.base) for _, one in found)
        for row, one in found:
            self.add(row, BonusName(name=one.name if shared[(one.system, one.base)] > 1 else one.base, base=one.base,
                                    system=one.system, family=one.family, page=one.page, reads_save=one.reads_save))


class CappedListing(BonusListingRow):
    """A bonus with a hidden cap, as the pages list it."""

    cap_parts: tuple[Part, ...] | None = Field(default=None, exclude=True)

    @property
    def per_level(self) -> float:
        """What its amount grows by a level; 0 where it does not grow evenly."""
        return 0 if self.curve is None else self.curve.curve.per


class CappedBonuses(JoinedView[CappedListing]):
    """Each bonus with a hidden cap, by ``<repository>|<key>``, as the pages list it."""

    primary = CappedEntries
    joins = (
        Join(CappedNames, rename={"name": "listed_name"}),
        Join(RowPictures, on="{repository}|{key}", rename={"file": "picture", "item": "picture_item"}),
        Join(WornItemRepo, on="{repository}|{key}", into="worn_item"),
        Join(BonusWordings, on="{repository}|{key}", into="wiki_words"),
        Join(HeldCapsOfRow),
    )
