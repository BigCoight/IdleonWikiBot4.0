"""``Module:Enemy/data.json``: every fighting monster, its stats, places and drops (`EnemyEntryRepo`), as the wiki
titles, links and places it (`EnemyArticleRepo`); the shared drop tables once each (`DropTableEntryRepo`); and the
pictures a drop row draws that are not the drop's own (`DropPicturesRepo`).

A drop is named as the page writes it, and each quest gate is resolved to the NPC and quest that offer it; a class
drop says the class it is for (the Royal Guardian by the game's class name, every other by the page's).
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.animation_files import wiki_file_of
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.drops import drop_gate, drop_name
from idleonwikibot.core.wiki.row import WRITTEN
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.enemies.enemy_entry import DropEntry
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.joined_view import JoinedView
from idleonwikibot.repos.enemies import index as monsters
from idleonwikibot.subjects.enemies.masterclass_drops import CLASS_OF_ROLL
from idleonwikibot.views.enemies import index as articles


class EnemyListingRow(monsters.EnemyEntry):
    """A monster as the game has it, then as the wiki titles, links and places it."""

    name: str | None = Field(default=None, json_schema_extra=WRITTEN)
    page: str | None = Field(default=None, json_schema_extra=WRITTEN)
    titled_by: str | None = Field(default=None, json_schema_extra=WRITTEN)
    link: str | None = Field(default=None, json_schema_extra=WRITTEN)
    label: str | None = Field(default=None, json_schema_extra=WRITTEN)
    world: str | None = Field(default=None, json_schema_extra=WRITTEN)
    area: str | None = Field(default=None, json_schema_extra=WRITTEN)
    also_areas: list[str] | None = Field(default=None, json_schema_extra=WRITTEN)
    where: str | None = Field(default=None, json_schema_extra=WRITTEN)
    placed_by: str | None = Field(default=None, json_schema_extra=WRITTEN)
    prev: str | None = Field(default=None, json_schema_extra=WRITTEN)
    next: str | None = Field(default=None, json_schema_extra=WRITTEN)
    crystal: articles.CrystalArticle | None = None


class EnemyListing(JoinedView[EnemyListingRow]):
    """Each monster joined with its article."""

    primary = monsters.EnemyEntryRepo
    joins = (Join(articles.EnemyArticleRepo, drop=("id", "skill_page", "skill_label")),)


class DropShown(d.Shown[DropEntry]):
    """A drop's name and what it waits on, as the page writes them."""

    name: str | None = None
    gate: dict[str, str] | None = None

    @classmethod
    def of(cls, one: DropEntry, source: Source, **given: object) -> DropShown:
        return super().of(one, source, name=drop_name(source, one), gate=drop_gate(source, one))


class ClassDropShown(d.Shown[monsters.ClassDrop]):
    """A class drop's class and item name, as the page writes them."""

    master_class: str = Field(alias="class")
    name: ItemId

    @classmethod
    def of(cls, one: monsters.ClassDrop, source: Source, **given: object) -> ClassDropShown:
        return super().of(one, source, master_class=one.killer_class or CLASS_OF_ROLL[one.roll], name=ItemId(one.item))


class EnemyShown(d.Shown[EnemyListingRow]):
    """A monster's drops and class drops, each as the page writes it."""

    drops: list[DropShown]
    class_drops: list[ClassDropShown]


class PicturesShown(d.Shown[articles.DropSprites]):
    """Each picture as the wiki file of the game's."""

    coin: str | None
    talent_book: str | None

    @classmethod
    def of(cls, one: articles.DropSprites, source: Source, **given: object) -> PicturesShown:
        return super().of(one, source, coin=wiki_file_of(one.coin_sprite), talent_book=asset_file(one.talent_book_sprite))


class Enemy(d.Subject):
    """The monsters and the shared drop tables."""

    place = d.Place("Enemies")

    enemies = d.Listed(EnemyListing, row=EnemyShown,
                       counts={"enemies": None, "pages": "page", "tables": monsters.DropTableRepo})
    drop_tables = d.Keyed(monsters.DropTableEntryRepo, key="of_table", group=True, row=DropShown, under="tables")
    drop_pictures = d.Keyed(articles.DropSpritesRepo, key=None, row=PicturesShown, under="pictures",
                            hidden=("coin_sprite", "talent_book_sprite"))
