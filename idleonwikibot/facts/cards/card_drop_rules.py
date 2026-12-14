"""How often a card drops, from the game's rules for its chance and the screens that time it.

``CardChanceMulti`` (kept in ``_customBlock_ArbitraryCode``) is the card drop multiplier::

    1.2 + (bribe + star signs + card bonus + vial + Card Stamp + talent + guild bonus + etc bonus
           + bubble) / 100, times (1 + talent / 100)

The drop tables are set up once a session: a card's chance (not a ``CardsZ`` card) is raised while
the card is not yet found (``CardUnfoundChance``), then multiplied by ``CardChanceMulti``
(``CardTableChance``). A kill rolls that chance times the Drop Rate (``_customBlock_DropOdds``,
``CardKillChance``). The AFK screens time a card as one in so many hours (``CardHours_<skill>``):
fighting by the AFK target's table chance, kills, AFK rate and survivability; a gathering skill by the
table chance, its hourly actions and AFK rate; fishing by ``CardChanceMulti`` itself; cooking by the
table chance and its AFK rate.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.rules import SiteRule
from idleonwikibot.facts.shapes.site_rules import site_rules_fact
from idleonwikibot.repos._core.places import Place

#: The card drop multiplier's terms, by the name the page gives each.
MULTI_TERMS = {
    "bribe": 'GetBribeBonus("10")',
    "starSign": "DNSM.h.StarSigns.h.pctCardDrop",
    "cardBonus": "CardBonusREAL(12)",
    "vial": "DNSM.h.AlchVials.h.CardDrop",
    "cardStamp": 'StampBonusOfTypeX("CardDrop")',
    "talent": "GetTalentNumber(1,28)",
    "guildBonus": "GuildBonuses(12)",
    "etcBonus": 'EtcBonuses("26")',
    "bubble": "DNSM.h.AlchBubbles.h.CardDropz",
    "talentMulti": "GetTalentNumber(1,628)",
}
#: The page's name for the card's own chance, the multiplier, the table chance and the Drop Rate, which later rules read.
BASE, MULTI, TABLE, DROP_RATE = "baseChance", "cardChanceMulti", "tableChance", "dropRate"
#: The multiplier as the sites read it.
MULTI_CALL = 'ArbitraryCode("CardChanceMulti")'

CARD_CHANCE_RULES = rules_fact(
    "card_chance_rules", "ArbitraryCode", ("CardChanceMulti",),
    "the card drop multiplier",
    page_inputs={"CardChanceMulti": MULTI_TERMS},
    place=Place("Cards"),
)

#: The AFK screens' card timing: per skill, the pattern of its site and its terms by the page's name
#: (each skill's rates its own: a page shows every skill at once).
_HOURS = {
    "Fighting": ("max(1, 1 / ($_ * $_ * $_ * ($_ / 100)))",
                 {TABLE: "this._dummynumber3", "fightingKills": "this._AFKnumberCalcs[1]",
                  "fightingAfkRate": "this._AFKnumberCalcs[3]", "survivability": "this._AFKnumberCalcs[2]"}),
    "Mining": ('max(1, 1 / ($_ * HourlyKillRate("Mining") * AFKgainrates("Mining")))',
               {TABLE: "this._dummynumber3", "miningActions": 'HourlyKillRate("Mining")',
                "miningAfkRate": 'AFKgainrates("Mining")'}),
    "Fishing": (f'max(1, 1 / ($_ * {MULTI_CALL} * HourlyKillRate("Fishing") * AFKgainrates("Fishing")))',
                {MULTI: MULTI_CALL, "fishingActions": 'HourlyKillRate("Fishing")',
                 "fishingAfkRate": 'AFKgainrates("Fishing")'}),
    "Cooking": ('max(1, 1 / ($_ * $_ * AFKgainrates("Cooking")))',
                {TABLE: "this._dummynumber3", "cookingAfkRate": 'AFKgainrates("Cooking")'}),
}
#: The skills whose AFK screens time a card, in the order a page shows them.
HOUR_SKILLS = tuple(_HOURS)

CARD_DROP_SITES = site_rules_fact(
    "card_drop_sites",
    {
        "CardUnfoundChance": SiteRule(Literal("CardsZ"), "5 * $_", alike=True),
        "CardTableChance": (Literal("CardsZ"), f"$_ * {MULTI_CALL}"),
        "CardKillChance": (Name("ChanceREALdrprt"), '$_ * TotalStats("Drop_Rarity")'),
        **{f"CardHours_{skill}": (Literal("1_in_"), wanted) for skill, (wanted, _terms) in _HOURS.items()},
    },
    "how often a card drops: its chance in a drop table, on a kill, and the AFK screens' hours per card",
    page_inputs={
        "CardUnfoundChance": {BASE: "l[1]"},
        "CardTableChance": {BASE: "l[1]", MULTI: MULTI_CALL},
        "CardKillChance": {TABLE: "t", DROP_RATE: 'TotalStats("Drop_Rarity")'},
        **{f"CardHours_{skill}": terms for skill, (_wanted, terms) in _HOURS.items()},
    },
    place=Place("Cards"),
)
