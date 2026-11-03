"""Each monster's article on the wiki, how a list of sources links it, and where the wiki places it.

**The article** is the game's name for a monster in the card order, or the title `enemy_pages.toml` gives; a
monster outside the card order has one only where that file names it, since its name may be another page's (an
item's, an area's). A boss difficulty past the first has none (the bosses are drawn elsewhere), nor a second
monster sharing a title, where the one in the card order keeps it.

**A link** is the article where there is one. A skill node has none: it links its skill's Drops section and is
labelled with the skill, as the item pages write it (``[[Mining#Drops|Mining Copper]]``, `skill_drops.toml`). A
colosseum chest links its colosseum. A monster the game gives no name to is not labelled.

**A monster no map fights is placed by the scene that spawns it**, where the wiki places it nowhere: Verminous in
the Royal Castle's cellar. **A monster the game places on no map takes the wiki's place for it**: minibosses, the
Rift's and the Caverns' monsters and the event monsters are spawned by their maps' own scripts, which no table
records. Their area and world, and the article's own words for where they appear, are the wiki's answers,
recorded in `enemy_pages.toml` and marked ``placed_by`` ``wiki``.
"""

from __future__ import annotations

import re
from typing import TypedDict

from pydantic import Field, TypeAdapter

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.enemies.enemy_entry import CrystalStats, EnemyEntry
from idleonwikibot.models.overrides.tables.colosseums import ColosseumsFile
from idleonwikibot.models.overrides.tables.enemy_pages import (
    EnemyPagesFile,
    EnemyPagesPlace,
)
from idleonwikibot.models.overrides.tables.skill_drops import (
    SkillDropsFile,
    SkillDropsSkill,
)
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import difficulties
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.enemy_entry_repo import EnemyEntryRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.views.item_titles import ItemTitleRepo, title_of

#: Who titled an article: the game's own name, or the wiki's.
GAME, WIKI = "game", "wiki"

#: A colosseum chest, by the game's own id: the tier is a letter and the trailing
#: digit is which colosseum drops it.
CHEST = re.compile(r"^Chest[A-Z](\d+)$")

#: What the game puts after a chest's name to say which world it is from. The
#: wiki names the colosseum instead, so this comes off.
WORLD_SUFFIX = re.compile(r"\(W\d+\)$")


def colosseum_of(internal: str) -> str | None:
    """The colosseum a chest is dropped in, by its id; None for anything else, or a chest past the last named."""
    found = CHEST.match(internal)
    if found is None:
        return None
    names = override_file(ColosseumsFile).names
    at = int(found.group(1)) - 1
    return names[at] if 0 <= at < len(names) else None


def chest_name(internal: str, display: str) -> str:
    """A colosseum chest as the wiki names it, and anything else unchanged.

    The game calls them ``Bronze Chest(W1)`` and the wiki calls them
    ``Dewdrop Bronze Chest`` -- the colosseum that drops it rather than the
    world it is in. Without this every chest a drop table links to is a red
    link, on pages that have nothing else to do with chests.

    **A chest past the last named colosseum keeps the game's name.** The game
    registers tiers for worlds the colosseums do not reach yet, and inventing a
    name for one would put a plausible wrong link on a page, which is worse than
    a visibly unresolved one.
    """
    colosseum = colosseum_of(internal)
    if colosseum is None:
        return display
    return f"{colosseum} {WORLD_SUFFIX.sub('', display).strip()}"


class CrystalArticle(CrystalStats):
    """A monster's crystal, with the crystal's article."""

    page: str | None


class EnemyArticle(Model):
    """A monster's name and article as the wiki has them, its link and label in a list of sources, where it is,
    and its neighbours' articles in the card order. A skill node's links go to its skill's Drops section
    (``skill_page``), labelled with the skill (``skill_label``)."""

    id: str
    name: str
    page: str | None
    titled_by: str | None
    link: str | None
    label: str | None
    world: str | None
    area: str | None
    also_areas: list[str]
    where: str | None
    placed_by: str
    prev: str | None
    next: str | None
    crystal: CrystalArticle | None = None
    skill_page: str | None = Field(default=None, exclude=True)
    skill_label: str | None = Field(default=None, exclude=True)

    class Meta:
        match_on = "id"
        show = ("id",)


def skill_of(skill: str) -> SkillDropsSkill | None:
    """The wiki's page and label for a skill node's drops, by the game's ``afkType``."""
    return next((one for one in override_file(SkillDropsFile).skill if one.afk_type == skill), None)


def placed_of(monster: str) -> EnemyPagesPlace | None:
    """Where the wiki places a monster the game places on no map."""
    return next((one for one in override_file(EnemyPagesFile).place if one.monster == monster), None)


class EnemyArticleRepo(View[EnemyArticle]):
    """Every monster of `EnemyEntryRepo`, as the wiki titles, links and places it."""

    sections = ()
    place = Place("Enemies")
    source = "derived"

    entries: EnemyEntryRepo
    enemies: EnemyRepo
    boss_details: BossDetailRepo
    titles: ItemTitleRepo
    names: DisplayNameRepo

    def build(self) -> None:
        pages = self.pages()
        for entry in self.entries.as_list:
            self.add(entry.id, self.article(entry, pages))

    def enemy_name(self, key: str) -> str:
        """The name a reader knows a monster by: the id unchanged where no monster has it."""
        if self.enemies.get(key) is None:
            return key
        return chest_name(key, title_of(self.titles, self.names, NameSource.MONSTER, key))

    def pages(self) -> dict[str, tuple[str, str]]:
        """Each monster's article and who titled it, for the monsters that have one."""
        titled = {one.monster: one.title for one in override_file(EnemyPagesFile).page}
        letters = difficulties()
        later_bosses = {key for key, _ in self.boss_details.items() if letters and not key.endswith(letters[0])}
        pages: dict[str, tuple[str, str]] = {}
        owner: dict[str, EnemyEntry] = {}
        for entry in self.entries.as_list:
            if entry.id in titled:
                title = titled[entry.id]
                by = GAME if title == self.enemy_name(entry.id) else WIKI
            elif not entry.carded:
                continue
            else:
                title, by = self.enemy_name(entry.id), GAME
                if entry.id in later_bosses or title == entry.id:
                    continue
            held = owner.get(title)
            if held is not None:
                # The one in the card order keeps the title.
                if not entry.carded or held.carded:
                    continue
                del pages[held.id]
            owner[title] = entry
            pages[entry.id] = (title, by)
        return pages

    def article(self, entry: EnemyEntry, pages: dict[str, tuple[str, str]]) -> EnemyArticle:
        title, skill, placed = pages.get(entry.id), skill_of(entry.skill), placed_of(entry.id)
        page = title[0] if title else None
        name = self.enemy_name(entry.id)
        link, label = self.link(entry.id, name, page, skill)
        places, world = entry.areas, entry.game_world
        if not places and placed is None and entry.spawned_areas:
            places, world = entry.spawned_areas, world or entry.spawned_world
        crystal = entry.crystal_stats
        return EnemyArticle(
            id=entry.id, name=name if title is None or title[1] == GAME else title[0], page=page,
            titled_by=title[1] if title else None, link=link, label=label,
            world=world or (placed.world if placed else None),
            area=places[0] if places else placed.area if placed else None,
            also_areas=places[1:], where=placed.where if placed else None,
            placed_by=WIKI if placed and not places and (placed.area or not world) else GAME,
            prev=self.page_of(entry.prev_monster, pages, forward=False),
            next=self.page_of(entry.next_monster, pages, forward=True),
            crystal=self.crystal(crystal, pages) if crystal is not None else None,
            skill_page=skill.page if skill else None, skill_label=skill.label if skill else None)

    def crystal(self, stats: CrystalStats, pages: dict[str, tuple[str, str]]) -> CrystalArticle:
        """A monster's crystal, with the crystal's article."""
        return CrystalArticle(attack=stats.attack, health=stats.health, defence=stats.defence, exp=stats.exp,
                              accuracy=stats.accuracy, defence0=stats.defence0, id=stats.id, exp_bonus=stats.exp_bonus,
                              coins=stats.coins, page=pages.get(stats.id, (None, None))[0])

    def link(self, key: str, name: str, page: str | None, skill: SkillDropsSkill | None) -> tuple[str | None, str | None]:
        """Where a list of sources links a monster, and what it calls it."""
        if page:
            return page, page
        if skill is not None:
            return skill.page, f"{skill.label} {name}"
        if CHEST.match(key) is not None:
            colosseum = colosseum_of(key)
            return (f"Colosseum/{colosseum}" if colosseum is not None else None), name
        return None, None if name == key else name

    def page_of(self, key: str | None, pages: dict[str, tuple[str, str]], *, forward: bool) -> str | None:
        """The nearest neighbour with an article, walking the card order."""
        seen: set[str] = set()
        while key and key not in seen:
            seen.add(key)
            if key in pages:
                return pages[key][0]
            found = self.enemies.get(key)
            walk = found.navigation if found is not None else None
            key = None if walk is None else walk.next if forward else walk.prev
        return None


#: The dropped coin's spin, as the export writes it.
COIN_SPIN = "Scenery/Sprites/ItemDrop/Coins.gif"

#: The Special Talent Book's picture in the game.
TALENT_BOOK = "assets/data/TalentBook1.png"

#: Where a build's images export sits beside its sections, and its index of the assets it wrote. Each
#: picture above is checked against it: one the build's export lacks is reported and left out.
IMAGES = "images"
IMAGES_INDEX = "_index.json"


class ImagesIndex(TypedDict, total=False):
    """The images export's index: each asset it wrote, to the file it wrote it as."""

    written: dict[str, str]


INDEX_SHAPE = TypeAdapter(ImagesIndex)


class DropSprites(Model):
    """The game's pictures a drop row draws that are not the drop's own: the dropped coin's spin and the Special
    Talent Book; empty where the build's images export lacks it."""

    coin_sprite: str
    talent_book_sprite: str


class DropSpritesRepo(View[DropSprites]):
    """The one row of `DropSprites`."""

    sections = ()
    place = Place("Enemies")
    source = "derived"

    def build(self) -> None:
        images = self.version.sections_root.parent / "exported" / self.version.version / IMAGES
        index = images / IMAGES_INDEX
        written = INDEX_SHAPE.validate_json(index.read_bytes()).get("written", {}) if index.is_file() else None
        coin = COIN_SPIN if written is None or (images / COIN_SPIN).is_file() else ""
        book = TALENT_BOOK if written is None or TALENT_BOOK in written else ""
        for held, path in ((coin, COIN_SPIN), (book, TALENT_BOOK)):
            if not held:
                self.version.problem(f"{path}: not in this build's images export; the drop picture is left out")
        self.add("pictures", DropSprites(coin_sprite=coin, talent_book_sprite=book))
