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
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import label_of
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
from idleonwikibot.repos._core.row_paths import ABBREVIATIONS, cased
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
from idleonwikibot.views.plumbing.bonus_index.bonus_wordings import BonusWordings


class BonusName(Model):
    """How the page lists one bonus: its name (told apart), the name before that, its system, family and page."""

    name: str
    base: str
    system: str
    family: str
    page: str
    #: Whether its system's ``{`` is the player's own save, not a curve of the row (``[[system]] reads_save``).
    reads_save: bool | None = None

    class Meta:
        # What the code reads, not what the bonus gives.
        hide = ("reads_save",)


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
    wordings: BonusWordings

    def build(self) -> None:
        wiki = override_file(BonusSystemsFile)
        told = self._told(wiki)
        self._drawn = drawn = _Drawn(wiki, Loader.for_version(self.version), _families(wiki))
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

    def unlisted(self, entry: BonusEntry) -> BonusName:
        """How the page would list a bonus the index holds none of, under its base name."""
        return self._named(self._drawn, entry, self._base(self._drawn.wiki, entry))

    def _told(self, wiki: BonusSystemsFile) -> dict[BonusKey, str]:
        """Each bonus's name on the page: its base name, told apart where several share it."""
        bases = {one.bonus: self._base(wiki, one) for one in self.entries.as_list}
        words = {one.bonus: self._words(one) for one in self.entries.as_list}
        loader = Loader.for_version(self.version)
        apart = {one.bonus: self._apart(wiki, loader, one) for one in self.entries.as_list}
        return bonus_names(bases, feeds_of(self.stats.as_list), words, apart)

    def _words(self, entry: BonusEntry) -> tuple[object, ...]:
        """What a bonus says, at its slot: its text, and what a worn item adds and when. A slot is a bonus of
        its own, its curve the slot's, though its row's text is shared."""
        row = f"{entry.repository}|{entry.key}"
        worded = self.wordings.get(row)
        text = worded.words(entry.text) if worded is not None else entry.text
        worn = self.worn_rows.get(row)
        if worn is None:
            return (entry.slot, text)
        return (entry.slot, text, *worn.amounts.items(), worn.gate, worn.in_dungeon)

    def _apart(self, wiki: BonusSystemsFile, loader: Loader, entry: BonusEntry) -> tuple[str, str, str]:
        """What tells a bonus from another of its name, in turn: an item's type (``Ring``), its system's words,
        its row's own words (`label_of`), title-cased."""
        item = self.item_rows.get(entry.key) if entry.repository == ItemRepo.__name__ else None
        kind = str(item.specific.type) if item is not None and item.specific is not None else ""
        system = wiki.entry_for(entry.repository).system or place_of(by_name(entry.repository)).name
        return kind, system, cased(label_of(loader.get(by_name(entry.repository)).get(entry.key)), ABBREVIATIONS)

    def _base(self, wiki: BonusSystemsFile, entry: BonusEntry) -> str:
        """The name the page lists the bonus by before it is told apart: an item's title, the wiki's name for a
        row the game names nowhere (`[names]`, by the row's place), else the file's pattern."""
        if entry.repository == ItemRepo.__name__:
            return title_of(self.titles, self.names, NameSource.ITEM, entry.key)
        named = wiki.names.get(entry.repository, [])
        keys = [key for key, _ in Loader.for_version(self.version).get(by_name(entry.repository)).items()] if named else []
        if entry.key in keys and keys.index(entry.key) < len(named):
            return named[keys.index(entry.key)]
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
        return BonusName(name=name, base=base, system=words, family=drawn.families.get(words, family), page=page,
                         reads_save=system.reads_save or None)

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
    """The name a row is listed by: the file's pattern over the row's own name (its key where it gives
    none, nothing where it gives ""), in the file's case."""
    own = entry.key if entry.name is None else entry.name
    name = (system.name.replace("{}", own) if "{}" in system.name else system.name).strip() or entry.key
    return cased(name, ABBREVIATIONS) if system.case == "title" else name


def bonus_names(bases: Mapping[BonusKey, str], feeds: Feeds, words: Mapping[BonusKey, object] | None = None,
                apart: Mapping[BonusKey, Sequence[str]] | None = None) -> dict[BonusKey, str]:
    """Each bonus's name, told apart where a base name is shared; never by a key.

    Bonuses of one base name that say the same ``words`` are one bonus and share one name. A bonus the
    formula reads is named among those it shares a base name with: by its box's bonus number, then the first
    named stat it feeds. One only stored (a talent's second effect that raises another's max level) or summed
    over what is worn (an item's STR) keeps the base name where nothing else has it, and otherwise takes
    the stat it feeds as its qualifier, so a name an article already uses never moves. Names still shared take
    what tells each apart (``apart``, in turn), then a number in order (`_distinct`).
    """
    said = words or {}
    first: dict[tuple[str, object], BonusKey] = {}
    same = {bonus: first.setdefault((base, said[bonus]), bonus) if bonus in said else bonus
            for bonus, base in bases.items()}
    by_base: dict[str, list[BonusKey]] = defaultdict(list)
    for bonus, base in bases.items():
        if same[bonus] == bonus:
            by_base[base].append(bonus)
    names: dict[BonusKey, str] = {}
    for base, group in by_base.items():
        plain = [one for one in group if one not in feeds.secondary]
        names.update(_told_apart(base, plain, feeds.stats, apart or {}))
        other = [one for one in group if one in feeds.secondary]
        if not other:
            continue
        if not plain and len(other) == 1:
            names[other[0]] = base
            continue
        chosen = {bonus: _qualifier(bonus, feeds) for bonus in other}
        names.update(_distinct(base, chosen, apart or {}, {names[one] for one in plain}))
    return {bonus: names[same[bonus]] for bonus in bases}


def _qualifier(bonus: BonusKey, feeds: Feeds) -> str:
    if bonus in feeds.worn:
        return "Stats"
    fed = feeds.stats.get(bonus, [])
    return fed[0] if fed else ""


def _told_apart(base: str, group: list[BonusKey], fed: Mapping[BonusKey, list[str]],
                apart: Mapping[BonusKey, Sequence[str]]) -> dict[BonusKey, str]:
    """The names of the bonuses of one base name, qualified where there are several."""
    if len(group) <= 1:
        return dict.fromkeys(group, base)
    chosen: dict[BonusKey, str] = {}
    for bonus in group:
        if bonus.slot is not None and len({one.key for one in group}) < len(group):
            chosen[bonus] = f"Bonus {bonus.slot + 1}"
        else:
            chosen[bonus] = fed[bonus][0] if fed.get(bonus) else ""
    return _distinct(base, chosen, apart, set())


def _distinct(base: str, chosen: Mapping[BonusKey, str], apart: Mapping[BonusKey, Sequence[str]],
              taken: set[str]) -> dict[BonusKey, str]:
    """``base`` with each bonus's qualifier. Where a name is still shared (or ``taken``), what tells the
    bonuses apart is added, level by level (``apart``), at a level where it differs among them; then a number
    in the bonuses' order."""
    parts = {bonus: [qualifier] if qualifier else [] for bonus, qualifier in chosen.items()}

    def name(bonus: BonusKey) -> str:
        return f"{base} ({', '.join(parts[bonus])})" if parts[bonus] else base

    def shared() -> list[list[BonusKey]]:
        """The bonuses that share a name, or take one already ``taken``, by that name."""
        groups: dict[str, list[BonusKey]] = defaultdict(list)
        for one in chosen:
            groups[name(one)].append(one)
        return [group for named, group in groups.items() if len(group) > 1 or named in taken]

    for level in range(max((len(one) for one in apart.values()), default=0)):
        for group in shared():
            said = [apart[one][level] if one in apart and level < len(apart[one]) else "" for one in group]
            if len(set(said)) > 1:
                for bonus, words in zip(group, said, strict=True):
                    parts[bonus] += [words] if words else []
    for group in shared():
        for at, bonus in enumerate(group, start=1):
            parts[bonus].append(str(at))
    return {bonus: name(bonus) for bonus in chosen}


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
