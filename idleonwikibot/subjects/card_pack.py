"""``Module:CardPack/data.json``: each card pack's odds per card, for a new account.

- **Odds** (`CardPackOddsRepo`): one pack's roll (``pack=``, ``roll=``): each card a new account can draw,
  its chance, the copies its pulls give, and its chance under each player state its outcomes test (a boss
  card's level, an account slot); the roll's border shares, and what the pack's odds depend on.
- **Sets** (`CardPackSetRepo`): each card set's share of each pack's first pulls, the packs heading the
  columns.
- **Bosses** (`CardPackBossRepo`): each boss card's share of each pack's last roll's boss pulls; a pack's
  head says how often a first pull is a boss card at all.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.card_pack_words import (
    Given,
    StateShown,
    border_shares,
    boss_head,
    depends_on,
    pulls_given,
    roll_key,
    set_heading,
    states_shown,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Notes
from idleonwikibot.repos.cards.card_packs import index as packs


class OddsShown(d.Shown[packs.CardPackOdds]):
    """A card by its name, the copies its pulls give, its chance under each player state, the roll's border
    shares and note key, and what the pack's odds depend on."""

    card: str
    given: list[Given]
    states: list[StateShown] = []
    shares: str
    note_list: str
    depends: str

    @classmethod
    def of(cls, one: packs.CardPackOdds, source: Source, **given: object) -> OddsShown:
        return super().of(
            one, source, card=source.item_name(one.item), given=pulls_given(one.pulls),
            states=states_shown(source.enemy_name, one.player_states), shares=border_shares(one.borders), note_list=roll_key(one.pack, one.roll),
            depends=depends_on(source.enemy_name, one.reads_cards, one.reads_slots))


class SetShown(d.Shown[packs.CardSetShares]):
    """A card set's name and its heading."""

    set: str
    set_name: str

    @classmethod
    def of(cls, one: packs.CardSetShares, source: Source, **given: object) -> SetShown:
        return super().of(one, source, set=one.category, set_name=set_heading(one.category))


class BossShown(d.Shown[packs.BossCardShares]):
    """A boss card by its name."""

    card: str

    @classmethod
    def of(cls, one: packs.BossCardShares, source: Source, **given: object) -> BossShown:
        return super().of(one, source, card=source.item_name(one.item))


class PackHeadShown(d.Shown[packs.CardPackSummary]):
    """A pack's column heads: its name, and in the boss cards' table how often a first pull is a boss card."""

    name: str
    boss_head: str

    @classmethod
    def of(cls, one: packs.CardPackSummary, source: Source, **given: object) -> PackHeadShown:
        name = source.item_name(one.pack)
        return super().of(one, source, name=name, boss_head=boss_head(name, one))


class CardPack(d.Subject):
    """Each card pack's odds per card, each card set's share and each boss card's."""

    place = d.Place("Card Packs")

    # One pack's roll: pack= and roll= (its first pass) choose it. A note is named by the pack and the roll
    # (CardPack3:3) and the card.
    odds = d.Table(packs.CardPackOddsRepo, key="card", row=OddsShown, filters=("pack", "roll"),
                   notes=Notes(page="Data:Card Pack Notes", keys=("note_list", "card")),
                   hidden=("item", "category", "passes", "pulls", "borders", "player_states", "reads_cards",
                           "reads_slots"),
                   names={"note_list": "note_list"})
    # Each card set's share of each pack's first pulls, a column per pack.
    sets = d.Table(packs.CardPackSetRepo, key="set", row=SetShown, files={"image_file": "{set} Cardset.png"},
                   hidden=("category",), names={"set_name": "set_name"})
    set_heads = d.Values(packs.CardPackSummaryRepo, table="sets", under="pack_heads", row=PackHeadShown, field="name")
    # Each boss card's share of each pack's last roll's boss pulls.
    bosses = d.Table(packs.CardPackBossRepo, key="card", row=BossShown, hidden=("item",))
    boss_heads = d.Values(packs.CardPackSummaryRepo, table="bosses", under="pack_heads", row=PackHeadShown,
                          field="boss_head")
