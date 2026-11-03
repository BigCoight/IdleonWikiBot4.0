"""``Module:ItemSource/data.json``: every way the game gives out an item (`ItemSourceEntryRepo`), as the wiki
names and links it.

- **A drop is named as the wiki spells its monster** (`Source.enemy_name`: ``Dewdrop Bronze Chest`` for the
  game's ``Bronze Chest(W1)``); a monster nothing names, or named by a placeholder, is left unnamed, never
  published by its id. A skilling node is labelled with its skill (``Mining Copper``) and links the skill's
  Drops section, the skill being the game's (`EnemyArticleRepo`).
- **A quest's reference is its NPC's page**; a condition naming a quest links the NPC's section offering it.
- **A Gem Shop or Limited Special offer keeps its title only where it says more than the item's name**,
  capitalised as a title; a Liquid Shop purchase is capitalised too. A bubble links its cauldron's page at its
  own heading; a vendor its town's section of the vendors page. A drop or dungeon the game leaves unnamed
  takes the name and page ``overrides/wiki/source_names.toml`` gives its reference.
- ``when`` is the editions or periods a time-limited source ran in; ``gone`` is 1 where the current build no
  longer gives the item that way; ``runtime`` is 1 where the game picks the item when it runs.

A source no route reads from the game is written on the item's own page (``{{ItemWrittenSourceStore}}``).
"""

from __future__ import annotations

import string

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.items.item_source import ItemSource as SourceRow
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import load, placeholder_names
from idleonwikibot.repos.items import index as items
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.views.enemies.enemy_articles import EnemyArticleRepo

#: The kinds named by an offer title the game writes in capitals.
SHOP_TITLED = frozenset({SourceKind.GemShop, SourceKind.LimitedSpecial})
#: The shop's own name, which a title adds nothing to.
SHOP_WORDS = frozenset({"gem", "shop"})
#: Where a bubble's cauldron page lives: ``Alchemy/<cauldron>``.
CAULDRON_PAGE = "Alchemy/{cauldron}"
#: The wiki's page of every town's shop; each town is a section of it, under the town's name.
VENDOR_PAGE = "Vendors"


def _skilling(source: Source, one: SourceRow) -> tuple[str, str] | None:
    """The page and label a skilling node's drops link to, or None."""
    if one.kind != SourceKind.Drop or not one.reference:
        return None
    article = source.repo(EnemyArticleRepo).get(one.reference)
    if article is None or article.skill_page is None or article.skill_label is None:
        return None
    return article.skill_page, article.skill_label


def _source_name(source: Source, one: SourceRow) -> str:
    """A drop's source as the wiki spells it, and every other kind's name unchanged."""
    was = one.name.strip()
    if one.kind != SourceKind.Drop or not one.reference:
        return was
    known = source.repo(DisplayNameRepo).resolved(NameSource.MONSTER, one.reference)
    if known is None or known.strip().lower() in placeholder_names():
        return ""
    found = source.enemy_name(one.reference).strip() or was
    skill = _skilling(source, one)
    return f"{skill[1]} {found}" if skill and found else found


def _condition(source: Source, condition: str) -> str:
    """What a source waits on: a quest linked to the NPC's section offering it, other words as the game wrote them."""
    found = source.quest(condition) if condition else None
    if found is None:
        return condition
    npc, title = found
    return f"([[{npc}#{title}|{npc}]])"


def _words(text: str) -> set[str]:
    """A label's words, lowercased, punctuation dropped."""
    return {"".join(c for c in word if c.isalnum()) for word in text.lower().split()} - {""}


def _unnamed_sources() -> dict[str, tuple[str, str]]:
    """`overrides/wiki/source_names.toml`: a drop reference to its name and page."""
    return {
        str(one["reference"]): (str(one["name"]), str(one["page"]))
        for one in load("source_names").get("source", [])
    }


def presented(source: Source, item: str, one: SourceRow) -> tuple[str, str]:
    """A source's name and page as the item's sources list publishes them (module docstring)."""
    skill = _skilling(source, one)
    return _presented(source, item, one, _source_name(source, one), one.page or (skill[0] if skill else ""))


def _presented(source: Source, item: str, one: SourceRow, name: str, page: str) -> tuple[str, str]:
    """A shop offer's, bubble's, vendor's or unnamed source's name and page, over its ``name`` and ``page``."""
    if one.kind in SHOP_TITLED:
        title = string.capwords(one.name)
        mine, theirs = _words(title), _words(source.item_name(item))
        name = "" if not mine or mine <= SHOP_WORDS or mine <= theirs or theirs <= mine else title
    elif one.kind == SourceKind.LiquidShop:
        name = string.capwords(one.name)
    elif one.kind == SourceKind.Bubble and one.reference:
        name = string.capwords(one.name)
        page = CAULDRON_PAGE.format(cauldron=one.reference) + "#" + name.replace(" ", "_")
    elif one.kind == SourceKind.Vendor and one.name:
        page = VENDOR_PAGE + "#" + one.name.replace(" ", "_")
    elif one.kind in (SourceKind.Drop, SourceKind.Dungeon) and one.reference in _unnamed_sources():
        name, page = _unnamed_sources()[one.reference]
    return name, page


class SourceShown(d.Shown[items.ItemSourceEntry]):
    """A source's reference, name, page and condition as the page writes them, and its editions and flags as
    Cargo holds them."""

    reference: str | None = None
    name: str | None = None
    page: str | None = None
    condition: str | None = None
    runtime: int | None = None
    when: str | None = None
    gone: int | None = None

    @classmethod
    def of(cls, one: items.ItemSourceEntry, source: Source, **given: object) -> SourceShown:
        it = one.source
        name, page = presented(source, one.item, it)
        reference = source.npc_name(it.reference) if it.kind == SourceKind.Quest and it.reference else it.reference
        return super().of(one, source, reference=reference or None, name=name or None, page=page or None,
                          condition=_condition(source, it.condition) or None, runtime=1 if it.runtime else None,
                          when=", ".join(it.when) or None, gone=None if it.available else 1)


class ItemSource(d.Subject):
    """Every source of every item, for the Cargo store ``ItemSource``."""

    place = d.Place("Items")

    sources = d.Listed(items.ItemSourceEntryRepo, row=SourceShown,
                       counts={"items": items.ItemSourceRepo, "sources": None})
