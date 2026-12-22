"""What a page writer is allowed to read.

A page is a join: an NPC's quest names an item by the game's internal name and
the page has to print the name a reader knows. Rather than every writer loading
its own repositories, one of these is built for a version and handed to each of
them, so the repositories are built once and a writer's dependencies are visible
in what it asks for.

**Nothing above this package knows what MediaWiki is**, and nothing inside it
reaches for a repository it has not been given.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Generator
from contextlib import contextmanager
from dataclasses import dataclass, field

from idleonwikibot.models.plumbing.text.display_name import DecidedBy
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.read_inputs import JOIN, note_folder
from idleonwikibot.repos._core.reads import Reads, note_input, recording
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.views.enemies.enemy_articles import chest_name as chest_name
from idleonwikibot.views.item_titles import ItemTitleRepo, title_of
from idleonwikibot.views.talent_links import talent_links

#: What a name resolves to when nothing holds it. The internal name, which is at
#: least a real thing that can be looked up, rather than a plausible-looking
#: guess or an empty parameter.
UNRESOLVED = ""


@dataclass
class Source:
    """One version's repositories, and the joins a page needs across them."""

    version: Version
    loader: Loader
    _recipes: dict[int, list[str]] = field(default_factory=dict)
    _quests: dict[str, tuple[str, str]] | None = None
    _card_sources: frozenset[str] | None = None
    _titles: dict[str, str] | None = None
    _item_names: Counter[str] | None = None
    _talent_links: dict[int, str] | None = None
    #: What working out each join read, by the join's name. A join is worked out once, for the first page
    #: that uses it, so each use is noted by name and what it read is found here.
    joins: dict[str, Reads] = field(default_factory=dict)
    #: Whether this is another build a page reads beside its own: its joins are part of that page's reads.
    beside: bool = False

    def _uses(self, name: str) -> None:
        """Note a use of the join ``name``."""
        if not self.beside:
            note_input(f"{JOIN}{name}")

    @contextmanager
    def _joining(self, name: str) -> Generator[None]:
        """Record what the block reads as the join ``name``'s, not as the page's."""
        if self.beside:
            yield
            return
        reads = Reads()
        with recording(reads):
            yield
        self.joins[name] = reads

    @classmethod
    def for_version(cls, version: Version) -> Source:
        return cls(version=version, loader=Loader.for_version(version))

    def sibling(self, build: str) -> Source:
        """Another build's source, for a page that shows both: the page stands while that build's sections do."""
        version = self.version.sibling(build)
        note_folder(version.directory)
        return Source(version=version, loader=Loader.for_version(version), beside=True)

    def repo[T: AnyRepository](self, repo_class: type[T]) -> T:
        """One built repository.

        Raises:
            DependencyCycle: If the repositories cannot be ordered, which the
                loader decides.
        """
        built: T = self.loader.get(repo_class)
        return built

    def titles(self) -> dict[str, str]:
        """``namespace:id`` to the wiki's title where it is not the game's name (`ItemTitleRepo`)."""
        self._uses("titles")
        if self._titles is None:
            with self._joining("titles"):
                self._titles = {key: one.title for key, one in self.repo(ItemTitleRepo).items()}
        return self._titles

    def named(self, source: NameSource, internal: str) -> str:
        """What the wiki calls one id: the game's name, then the wiki's change.

        **This is where a wiki decision is applied and the only place it is.**
        `DisplayNameRepo` says what the game calls a thing, and the exported
        data keeps saying that. A wiki has one page per title and the game does
        not care -- it ships `Goldfish` for the fish you keep and for the dungeon
        copy -- so `overrides/tables/item_tables.toml` renames the copy here, on
        the way out.

        Returns:
            The id unchanged where nothing names it. That is a real reference a
            person can look up, and it is visible as wrong on the page, which an
            invented name would not be.
        """
        return title_of(self.repo(ItemTitleRepo), self.repo(DisplayNameRepo), source, internal)

    def filler_items(self) -> list[str]:
        """Every item the game names by a shared filler, and not as its own name (`DisplayNameRepo.filler_items`)."""
        return sorted(self.repo(DisplayNameRepo).filler_items())

    def named_by_its_haul(self, internal: str) -> bool:
        """Whether an item takes its name from the Spelunking haul it counts, not its item-table row."""
        row = self.repo(DisplayNameRepo).get(f"{NameSource.ITEM.value}:{internal}")
        return row is not None and row.decided_by == DecidedBy.HAUL

    def npc_name(self, name: str) -> str:
        """What the wiki calls an NPC, from the spaced name `NpcRepo` keys it by.

        The title of its page: `Dog Bone (NPC)` where an item holds the game's
        name, `Dancing Coral` where the game abbreviates it.

        Returns:
            The name unchanged where no NPC has it.
        """
        npc = self.repo(NpcRepo).get(name)
        if npc is None:
            return name
        return self.named(NameSource.NPC, str(npc.internal_name))

    def item_name(self, internal: str) -> str:
        """The name a reader knows an item by. A card's id works here too."""
        return self.named(NameSource.ITEM, internal)

    def item_named(self, internal: str | None) -> str | None:
        """:meth:`item_name`, or None where there is no item or the item data gives it no name of its own."""
        name = self.item_name(internal) if internal else ""
        return name if name not in ("", internal) else None

    def item_name_holders(self, name: str) -> int:
        """How many items the wiki titles ``name`` (`item_name`)."""
        self._uses("item names")
        if self._item_names is None:
            prefix = f"{NameSource.ITEM.value}:"
            with self._joining("item names"):
                self._item_names = Counter(self.item_name(key.removeprefix(prefix))
                                           for key, _ in self.repo(DisplayNameRepo).items() if key.startswith(prefix))
        return self._item_names[name]

    #: A card's name: a card's id is read as an item's.
    card_name = item_name

    def enemy_name(self, internal: str) -> str:
        """The name a reader knows a monster by, from the game's own id.

        Returns:
            The id unchanged where no monster has it, for the same reason
            :meth:`item_name` does: a reference that can be looked up beats a
            name that cannot be wrong because nobody wrote it down.
        """
        if self.repo(EnemyRepo).get(internal) is None:
            return internal
        return chest_name(internal, self.named(NameSource.MONSTER, internal))

    def has_card(self, internal: str) -> bool:
        """Whether anything drops a card for this monster or resource.

        Cards are keyed by the card's own id and carry what they are a card
        *of*, so the question is asked of that field rather than of the key.
        """
        self._uses("card sources")
        if self._card_sources is None:
            with self._joining("card sources"):
                self._card_sources = frozenset(str(card.monster) for _key, card in self.repo(CardRepo).items())
        return internal in self._card_sources

    def quest(self, internal: str) -> tuple[str, str] | None:
        """Who offers the quest with this internal name, and what it is called.

        The game gates some drops on a quest and names it the way its own code
        does -- ``Mutton4``. A page wants the NPC and the quest's title so it can
        link to the section that offers it.

        Returns:
            The NPC's name and the quest's title, or ``None`` where no NPC
            offers a quest by that name. A drop gated on something that is not a
            quest reaches this too, which is why it answers rather than raises.
        """
        self._uses("quests")
        if self._quests is None:
            with self._joining("quests"):
                self._quests = {
                    str(quest.internal_name): (self.npc_name(str(npc.name)), str(quest.name))
                    for _key, npc in self.repo(NpcRepo).items()
                    for quest in npc.quests
                    if quest.name
                }
        return self._quests.get(internal)

    def recipe_at(self, tab: int, position: int) -> str:
        """The item a quest gives the recipe for, by where it sits on the anvil.

        The game names such a reward ``SmithingRecipes<tab>`` and puts the
        position in the quantity, so the reward says *which slot* rather than
        which item. The slot is resolved against the anvil's own order.

        Returns:
            The item's display name, or empty where the tab has no such slot.
                A build whose anvil is shorter than a quest expects is a real
                condition and not one to invent a name for.
        """
        self._uses(f"recipes {tab}")
        if tab not in self._recipes:
            with self._joining(f"recipes {tab}"):
                self._recipes[tab] = [
                    str(one.display_name or one.internal_name)
                    for one in self.repo(AnvilRecipeRepo).as_list
                    if one.tab == tab
                ]
        slots = self._recipes[tab]
        return slots[position] if 0 <= position < len(slots) else UNRESOLVED

    def talent_at(self, index: int | None) -> str:
        """The talent a talent book grants, by the game's own talent number.

        Returns:
            The talent's name, or empty where no talent has that number.
        """
        if index is None:
            return UNRESOLVED
        talents = self.repo(TalentRepo)
        found = talents.get(str(index))
        return str(found.name) if found is not None else UNRESOLVED

    def quest_key(self, key: str) -> str:
        """A quest's key, ``<NPC>: <quest>``, with the NPC named by the title of its page."""
        npc, _, quest = key.partition(": ")
        return f"{self.npc_name(npc)}: {quest}"

    def talent_link(self, index: int | None) -> str:
        """The link to a talent's card, by its number: the page of the first tab, in the
        game's order, that shows it (``Special Talents`` for a special tab), at its name.

        Returns:
            ``<page>#<name>``, or empty where no tab shows the talent.
        """
        self._uses("talent links")
        if self._talent_links is None:
            with self._joining("talent links"):
                self._talent_links = talent_links(self.loader)
        return self._talent_links.get(index, UNRESOLVED) if index is not None else UNRESOLVED
