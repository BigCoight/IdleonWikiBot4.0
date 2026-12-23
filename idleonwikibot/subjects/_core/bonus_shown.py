"""A bonus's words as the pages write them: the rows Bonuses, Upgrade Vault, Divinity and the max-level
pages share (`BonusShown` over a listed bonus, `FeedShown` over a stat's feed, `GroupShown` over a group).

A worn item with no words of its own is written from the amounts it adds, through the number writer, and
when its slot is not always summed. A row whose screen draws no words takes the wiki's (``wording``); its
generated notes and whether its ``{`` is the player's own save are carried beside its words.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.effect_notes import summed_note, total_note
from idleonwikibot.core.wiki.numbers import signed_amounts
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.upgrade_caps import cap_fields, hidden_cap_note
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models._core.types import spaced
from idleonwikibot.views.plumbing.bonus_index import index as bonus_views

#: The fields of a bonus that tell it apart in its repository and no module reads.
HIDDEN = ("repository", "key", "slot", "grant_text", "worn")

#: The joined columns a page draws from and does not carry.
JOINED = ("listed_name", "base", "picture_item", "worn_item", "wiki_words", "summed", "multiplies", "last_only", "hidden_caps", "upgrade_caps")


class BonusShown(d.Shown[bonus_views.BonusListingRow]):
    """The name a bonus is listed by, its system, family, words, page and picture."""

    name: str
    system: str
    family: str = ""
    text: str = ""
    page: str = ""
    picture: str | None = None
    curve: CountedCurve | None = None
    growth: str | None = None
    fixed: float | None = None
    reads_save: bool | None = None
    effect_note: str | None = None
    note: str | None = None

    @classmethod
    def of(cls, one: bonus_views.BonusListingRow, source: Source, **given: object) -> BonusShown:
        # A worn item with no words of its own is written from what it adds to the stats worn items total.
        text = " ".join([signed_amounts(one.worn_stats), *one.worn_when]) if one.worn_stats else one.words
        shown = one.shown_curve
        return super().of(one, source, name=one.listed_name, text=text, curve=shown.curve, fixed=shown.fixed,
                          growth=one.growth, reads_save=one.reads_save or None,
                          effect_note=summed_note(one.summed), note=" ".join(filter(None, (total_note(one.multiplies, one.last_only),
                                                      hidden_cap_note(one.hidden_caps or []),
                                                      cap_fields(one.upgrade_caps or ())["capNote"]))) or None)

class FeedShown(d.Shown[bonus_views.BonusListingRow]):
    """A bonus feeding one stat: its system, family, words, page and picture, with the name it has among
    that stat's bonuses and the one it had before it was told apart handed in (``StatFeed.name``, ``.item``)."""

    name: str
    system: str | None = None
    family: str | None = None
    text: str = ""
    page: str | None = None
    picture: str | None = None
    item: str | None = None

    @classmethod
    def of(cls, one: bonus_views.BonusListingRow, source: Source, **given: object) -> FeedShown:
        return super().of(one, source, text=BonusShown.of(one, source).text, **given)



class GroupShown(d.Shown[bonus_views.StatGroup]):
    """A term reading several bonuses, labelled by its system and the game's words for its key, where it
    reads through a table that has them (``Items: % MINING EFFICINCY``); its system alone otherwise."""

    label: str
    bonuses: list[str]

    @classmethod
    def of(cls, one: bonus_views.StatGroup, source: Source, **given: object) -> GroupShown:
        return super().of(one, source, label=": ".join(filter(None, (one.system, spaced(one.words)))))
