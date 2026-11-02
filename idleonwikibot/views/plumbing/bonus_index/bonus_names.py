"""The bonuses as the Bonuses page lists them: each under its name, with its system's words and family.

`BonusEntryRepo` holds each bonus with the game's name for its row. How the wiki writes it is
``overrides/wiki/bonus_systems.toml``'s: the system's words (an item's by its type, a system the
game shows over several pages by its page), the name a row is listed by (``{} Statue``, ``Bonus
Ballot``), its case and its family; an item is listed by its title. **A name two bonuses share is
told apart** (`bonus_names`): by the box's bonus number, the stat it feeds, its key. Where two are
told apart to one name, the later is listed.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.overrides.wiki.bonus_systems import (
    BonusSystem,
    BonusSystemsFile,
)
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.bonus_feeds import Feeds, feeds_of
from idleonwikibot.models.plumbing.bonus_index.bonus_vial import BonusVial
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.joined_view import JoinedView
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place, place_of
from idleonwikibot.repos._core.registry import by_name
from idleonwikibot.repos._core.row_paths import cased
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
from idleonwikibot.repos.plumbing.bonus_index.named_bonus_repo import NamedBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_place_repo import (
    GamingSuperbitPlaceRepo,
)
from idleonwikibot.views.item_titles import ItemTitleRepo, title_of
from idleonwikibot.views.picture_index import AssetFiles


class BonusName(Model):
    """How the page lists one bonus: its name (told apart), the name before that, its system, family and page."""

    name: str
    base: str
    system: str
    family: str
    page: str


class BonusRows(View[BonusName]):
    """How the page lists each bonus `BonusEntryRepo` holds (`BonusName`), by the bonus's key there;
    :attr:`under` is the bonus each listed name stands for."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    entries: BonusEntryRepo
    stats: StatBonusRepo
    titles: ItemTitleRepo
    names: DisplayNameRepo
    item_rows: ItemRepo
    worn_rows: WornItemRepo
    named_bonuses: NamedBonusRepo
    superbit_places: GamingSuperbitPlaceRepo

    def build(self) -> None:
        wiki = override_file(BonusSystemsFile)
        told = self._told(wiki)
        drawn = _Drawn(wiki, Loader.for_version(self.version), _families(wiki))
        #: The bonus each listed name stands for: of two told apart to one name, the later.
        self.under: dict[str, BonusEntry] = {}
        for one in self.entries.as_list:
            self.under[told[one.bonus]] = one
            self.add(one.bonus.listed, self._named(drawn, one, told[one.bonus]))

    def named(self, key: str) -> BonusName:
        """How the page lists the bonus ``key`` names in `BonusEntryRepo`.

        Raises:
            KeyError: The index holds no such bonus.
        """
        found = self.get(key)
        if found is None:
            raise KeyError(key)
        return found

    def _told(self, wiki: BonusSystemsFile) -> dict[BonusKey, str]:
        """Each bonus's name on the page: its base name, told apart where several share it."""
        bases = {one.bonus: self._base(wiki, one) for one in self.entries.as_list}
        return bonus_names(bases, feeds_of(self.stats.as_list))

    def _base(self, wiki: BonusSystemsFile, entry: BonusEntry) -> str:
        """The name the page lists the bonus by before it is told apart: an item's title, else the file's pattern."""
        if entry.repository == ItemRepo.__name__:
            return title_of(self.titles, self.names, NameSource.ITEM, entry.key)
        return listed_name(wiki.entry_for(entry.repository), entry)

    def _named(self, drawn: _Drawn, entry: BonusEntry, name: str) -> BonusName:
        """The bonus under ``name``, with its name before that, its system's words, its family and its page."""
        system = drawn.wiki.entry_for(entry.repository)
        placed = place_of(by_name(entry.repository))
        own = self.named_bonuses.get(entry.key) if entry.repository == NamedBonusRepo.__name__ else None
        label = _own(system.system, own.system if own else "") or placed.name
        page = _own(system.page, own.page if own else "")
        family = _own(system.family, own.family if own else "") or placed.area.family
        base = self._base(drawn.wiki, entry)
        words = self._paged(system, drawn.loader, entry, label)
        if entry.repository == ItemRepo.__name__:
            item = self.item_rows.get(entry.key)
            kind = drawn.wiki.item_types.get(str(item.specific.type)) if item is not None and item.specific else None
            words, page = (kind.system or label, kind.page) if kind else (label, page)
        return BonusName(name=name, base=base, system=words, family=drawn.families.get(words, family), page=page)

    def _paged(self, system: BonusSystem, loader: Loader, entry: BonusEntry, label: str) -> str:
        """The system's words with the page the row sits on, where the game shows the system over several.

        Raises:
            ValueError: The file names pages from a repository other than the Superbits' places.
        """
        if not system.pages_from:
            return label
        if system.pages_from != GamingSuperbitPlaceRepo.__name__:
            raise ValueError(f"bonus_systems: pages_from {system.pages_from!r}: only GamingSuperbitPlaceRepo holds pages")
        rows = loader.get(by_name(entry.repository))
        place = next((at for at, (key, _) in enumerate(rows.items()) if key == entry.key), None)
        held = self.superbit_places.get(str(place)) if place is not None else None
        if held is None or not 0 <= held.page < len(system.pages):
            return label
        return f"{label} ({system.pages[held.page]})"


@dataclass(frozen=True, slots=True)
class _Drawn:
    """What naming the bonuses of one build reads: the wiki's file, the build's rows, each system's family."""

    wiki: BonusSystemsFile
    loader: Loader
    families: dict[str, str]


def _families(wiki: BonusSystemsFile) -> dict[str, str]:
    """The family of each system's words: systems that share words share the last one's family in the
    file, and an item type's words are the items' family."""
    out: dict[str, str] = {}
    for system in wiki.system:
        placed = place_of(by_name(system.repository))
        if not system.family.startswith("{"):
            out[system.system or placed.name] = system.family or placed.area.family
    items = place_of(ItemRepo).area.family
    return out | {kind.system: items for kind in wiki.item_types.values() if kind.system}


def _own(value: str, held: str) -> str:
    """A file value, or the row's own where the file names the row's field (``{family}``)."""
    return held if value.startswith("{") and value.endswith("}") else value



def listed_name(system: BonusSystem, entry: BonusEntry) -> str:
    """The name a row is listed by: the file's pattern over the row's own name, in the file's case."""
    own = entry.name or entry.key
    name = (system.name.replace("{}", own) if "{}" in system.name else system.name).strip() or entry.key
    return cased(name) if system.case == "title" else name


def bonus_names(bases: Mapping[BonusKey, str], feeds: Feeds) -> dict[BonusKey, str]:
    """Each bonus's name, told apart where a base name is shared.

    A bonus the formula reads is named among those it shares a base name with: by its
    box's bonus number, then the first named stat it feeds, then its key. One only stored
    (a talent's second effect that raises another's max level) or summed over what is worn
    (an item's STR) keeps the base name where nothing else has it, and otherwise takes the
    stat it feeds as its qualifier, so a name an article already uses never moves.
    """
    by_base: dict[str, list[BonusKey]] = defaultdict(list)
    for bonus, base in bases.items():
        by_base[base].append(bonus)
    names: dict[BonusKey, str] = {}
    for base, group in by_base.items():
        plain = [one for one in group if one not in feeds.secondary]
        names.update(_told_apart(base, plain, feeds.stats))
        other = [one for one in group if one in feeds.secondary]
        if not other:
            continue
        if not plain and len(other) == 1:
            names[other[0]] = base
            continue
        chosen = {bonus: f"{base} ({_qualifier(bonus, feeds)})" for bonus in other}
        counted: dict[str, int] = defaultdict(int)
        for name in chosen.values():
            counted[name] += 1
        taken = {names[one] for one in plain}
        for bonus in other:
            name = chosen[bonus]
            names[bonus] = f"{name[:-1]}, {bonus.key})" if counted[name] > 1 or name in taken else name
    return names


def _qualifier(bonus: BonusKey, feeds: Feeds) -> str:
    if bonus in feeds.worn:
        return "Stats"
    fed = feeds.stats.get(bonus, [])
    return fed[0] if fed else bonus.key


def _told_apart(base: str, group: list[BonusKey], fed: Mapping[BonusKey, list[str]]) -> dict[BonusKey, str]:
    """The names of the bonuses of one base name, qualified where there are several."""
    if len(group) <= 1:
        return dict.fromkeys(group, base)
    chosen: dict[BonusKey, str] = {}
    for bonus in group:
        if bonus.slot is not None and len({one.key for one in group}) < len(group):
            chosen[bonus] = f"Bonus {bonus.slot + 1}"
        elif fed.get(bonus):
            chosen[bonus] = fed[bonus][0]
        else:
            chosen[bonus] = bonus.key
    counted: dict[str, int] = defaultdict(int)
    for qualifier in chosen.values():
        counted[qualifier] += 1
    names: dict[BonusKey, str] = {}
    for bonus in group:
        qualifier = chosen[bonus]
        if counted[qualifier] > 1 and qualifier != bonus.key:
            qualifier = f"{qualifier}, {bonus.key}"
        names[bonus] = f"{base} ({qualifier})"
    return names


class BonusVials(View[BonusVial]):
    """The two sprites a vial's item is drawn between on a bonus list (``bonus_systems.toml``'s ``[vial]``): one row."""

    sections = ()
    place = Place("Bonus Index")
    source = "hand"

    def build(self) -> None:
        vial = override_file(BonusSystemsFile).vial
        self.add("vial", BonusVial(bottle_sprite=vial.bottle, overlay_sprite=vial.overlay))


class VialPicturesRow(BonusVial):
    """A vial's two sprites with the wiki files holding them."""

    bottle: str | None = None
    overlay: str | None = None


class VialPictures(JoinedView[VialPicturesRow]):
    """The vial's sprites joined with the wiki's files of them (`AssetFiles`)."""

    primary = BonusVials
    joins = (Join(AssetFiles, on="bottle_sprite", rename={"file": "bottle"}),
             Join(AssetFiles, on="overlay_sprite", rename={"file": "overlay"}))
