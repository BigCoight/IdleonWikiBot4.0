"""``Module:SkeletonKey/data.json``: what using a Skeleton Key gives (`SkeletonKeyPrizeRepo`), each prize an
amount of an account slot with its chance per use; a slot is named by the event pages' ``[[currency]]``
table, which quotes the game's own word for it."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.overrides.wiki.event_editions import EventEditionsFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos.items import index as items


class PrizeShown(d.Shown[items.SkeletonKeyPrize]):
    """A prize named, pictured and linked as the event pages show its currency."""

    prize: str
    icon: str
    link: str | None

    @classmethod
    def of(cls, one: items.SkeletonKeyPrize, source: Source, **given: object) -> PrizeShown:
        shown = override_file(EventEditionsFile).currency_of(one.account_slot)
        return super().of(one, source, prize=shown.name, icon=shown.icon, link=shown.item or shown.link)


class SkeletonKey(d.Subject):
    """What using a Skeleton Key gives."""

    place = d.Place("Items")

    prizes = d.Table(items.SkeletonKeyPrizeRepo, key="position", row=PrizeShown, notes=False,
                     files={"icon_file": "{icon}.png"})
