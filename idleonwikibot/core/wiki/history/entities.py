"""Which item's, enemy's or NPC's article a row is drawn on: by its key, never by a name it was drawn with.

**An entity is its kind and its key.** A row of a repository keyed by an entity is on the article its key
has in the newest build, whatever the row was called in its own. A key the newest build holds without an
article (an item not for the wiki, a colosseum's chest) is on none. A key that build no longer holds keeps the
article its name gives, unless another key has it.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.wiki import omit
from idleonwikibot.core.wiki.changelog_page.marking import gameplay, marking
from idleonwikibot.core.wiki.history.shapes import Page
from idleonwikibot.core.wiki.history.subject import not_about
from idleonwikibot.core.wiki.prose import for_npc
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_drawings import DISPLAY, DRAWN
from idleonwikibot.models._core.exported_data import ExportedRow
from idleonwikibot.repos._core.names import NameSource

#: The kind of article each namespace's entities have.
KIND = {NameSource.ITEM: "item", NameSource.MONSTER: "enemy", NameSource.NPC: "npc"}
#: The repository whose keys are items: a source names its item by one.
ITEMS = "ItemRepo"

type Row = tuple[str, str]


def kind_of(repository: str) -> str | None:
    """The kind of entity a published repository's rows are, or ``None``."""
    names = style_for(repository).names
    if names is None or repository not in gameplay() or repository in not_about():
        return None
    return KIND.get(names)


def named_by(text: str) -> str:
    """The one thing a drawn name names: a display template's argument, a link's page, or the text itself."""
    for namespace in (NameSource.ITEM, NameSource.MONSTER):
        head = "{{" + DRAWN[DISPLAY[namespace]] + "|"
        if text.startswith(head):
            return text.removeprefix(head).partition("}")[0].partition("|")[0].strip()
    return text.removeprefix("[[").removesuffix("]]")


@dataclass(frozen=True)
class Entities:
    """The newest build's entities."""

    #: Each row that is an entity, to its article.
    pages: Mapping[Row, Page] = field(default_factory=dict[Row, Page])
    #: Every row of an entity's repository, with an article or without.
    known: frozenset[Row] = frozenset()
    #: Each item's name by its key, with an article or without.
    names: Mapping[str, str] = field(default_factory=dict[str, str])

    def page_of(self, repository: str, key: str, drawn: str) -> Page | None:
        """The article a row is on, ``drawn`` being the name it was drawn with; ``None`` where it is on none."""
        kind = kind_of(repository)
        if kind is None or (repository, key) in self.known:
            return self.pages.get((repository, key))
        title = named_by(drawn)
        page = (kind, for_npc(title).title if kind == KIND[NameSource.NPC] else title)
        return None if not title or marking().sentinel(title) or page in self.held else page

    @property
    def held(self) -> frozenset[Page]:
        return frozenset(self.pages.values())

    def titles(self) -> dict[str, str]:
        """Each item's title by its key."""
        return {key: title for (repository, key), (_kind, title) in self.pages.items() if repository == ITEMS}


def entities(data: Mapping[str, Mapping[str, ExportedRow]], source: Source) -> Entities:
    """The entities of a build's exported rows, ``source`` being the build's repositories."""
    off = omit.items_off(source)
    pages: dict[Row, Page] = {}
    known: set[Row] = set()
    names: dict[str, str] = {}
    for path, rows in data.items():
        repository = path.rpartition("/")[2]
        kind = kind_of(repository)
        if kind is None:
            continue
        for key, row in rows.items():
            known.add((repository, key))
            name = style_for(repository).name_of(row)
            if kind == KIND[NameSource.NPC]:
                pages[repository, key] = (kind, for_npc(name or key).title)
                continue
            if not name or name == key:
                card = source.card_name(key)
                name = "" if card == key else card
            if kind == KIND[NameSource.ITEM] and name and not marking().sentinel(name):
                names.setdefault(key, name)
            if name and not marking().sentinel(name) and not (kind == KIND[NameSource.ITEM] and key in off):
                pages[repository, key] = (kind, name)
    return Entities(pages, frozenset(known), names)
