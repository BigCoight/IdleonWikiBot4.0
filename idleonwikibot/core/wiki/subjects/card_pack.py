"""``Module:CardPack/data.json``: each card pack's odds per card, for a new account.

`CardPackFacts` holds the five packs the inventory opens itself and
`EventBoxFacts` the one it opens as an event box (Smolderin). Each outcome is
one card, or one card of a set, with one border, behind the tests its path
passes.

**The odds are a new account's.** A test of the player's state -- a boss
card's level, an account slot -- is run as the game writes it with that state
at its starting value (0); the pass number is bound to each pass in turn.
A set's chance is shared evenly by its cards. **A pull gives one card or a
tier's worth**: a second draw (the card's border) sets the copies, 1 or
``N * k^2 + 1`` with ``N`` the card's first-star requirement; each card
carries the amounts and the share of its pulls that give each. A card
a new account cannot draw is left out: one behind another state, and one
behind a draw range the game can never hit (Galaxy's boss roll gives nine cards
``randomInt(64,133) < 2``). A card the game gives no name (``CardsF1``) is a
placeholder and left out. Each distribution names what its odds depend on:
the boss cards whose level a test reads, and any account slot.
"""

from __future__ import annotations

import json
import math
import re
from collections import defaultdict
from typing import Any

from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.misc.roll_outcome import RollOutcome
from idleonwikibot.repos.card.card_repo import CardRepo
from idleonwikibot.repos.misc.card_pack_facts import CardPackFacts
from idleonwikibot.repos.misc.event_box_facts import EventBoxFacts

#: Every term a pack's state tests read, at a new account's value: no card
#: levelled, every account slot 0.
NEW_ACCOUNT: dict[str, Any] = {
    "RunCodeOfTypeXforThingY(...)": lambda *_: 0,
    "OptionsListAccount": [0] * 1000,
}

#: The names the code gives a pack's pass counter.
PASS_COUNTERS = ("s", "u")

#: A test of the pass number: ``3!=s``, ``2==u``.
PASS_TEST = re.compile(r"[!=]=(?:" + "|".join(PASS_COUNTERS) + r")\b")


def _holds(test: str, at: int) -> bool:
    bindings = {**NEW_ACCOUNT, **dict.fromkeys(PASS_COUNTERS, at)}
    return bool(run_rule(test, bindings=bindings))


def _cards(one: RollOutcome) -> list[str]:
    if one.item:
        return [str(one.item)]
    if one.family is None or one.family_low is None or one.family_high is None:
        return []
    return [
        f"{one.family}{at}"
        for at in range(int(one.family_low), int(one.family_high) + 1)
        if f"{one.family}{at}" not in one.family_except
    ]


def _player_tests(one: RollOutcome) -> list[str]:
    """The outcome's tests that read the player's state, not the pass number."""
    return [test for test in one.states if not PASS_TEST.search(test)]


#: The card whose level a test reads: ``RunCodeOfTypeXforThingY("CardLv","wolfC")``.
CARD_LEVEL = re.compile(r'RunCodeOfTypeXforThingY\("CardLv","(\w+)"\)')

#: The account slot a test reads: ``getGameAttribute("OptionsListAccount")[71]``.
ACCOUNT_SLOT = re.compile(r'getGameAttribute\("OptionsListAccount"\)\[(\d+)\]')


def _depends_on(source: Source, test: str) -> str:
    """What a player test reads, in words: a card's level or an account slot.

    A test this does not know is given as the game writes it.
    """
    found = CARD_LEVEL.search(test)
    if found:
        return f"the {source.enemy_name(found.group(1))} Card's level"
    found = ACCOUNT_SLOT.search(test)
    if found:
        return f"account slot {found.group(1)}"
    return test


#: A name a quantity rule reads, other than ``Math``: the card's first-star
#: requirement, which the pack's code reads into it just before
#: (``_ = c.asNumber(DummyList2[2])``, the card's ``CardStuff`` column 2).
NAME = re.compile(r"\b(?!Math\b|pow\b)([A-Za-z_]\w*)\b")


def _amount_rule(one: RollOutcome) -> str:
    """How many copies an outcome gives, as the code writes it."""
    if one.quantity_computed:
        return one.quantity_computed
    return f"{one.quantity if one.quantity is not None else 1:g}"


def _set(cards: CardRepo, item: str) -> str:
    """The card's set, as `CardRepo` names it (the card album's heading)."""
    card = cards.by_key.get(item.removeprefix("Cards"))
    return card.category if card is not None else ""


def _given(cards: CardRepo, item: str, rules: dict[str, float], total: float) -> list[dict[str, Any]]:
    """Each amount the card's pull gives, with the share of its pulls that give it.

    A rule is run with its one name bound to the card's first-star
    requirement; a rule that reads anything else gives no amount.
    """
    card = cards.by_key.get(item.removeprefix("Cards"))
    found = []
    for rule, chance in rules.items():
        names = set(NAME.findall(rule))
        try:
            amount = (float(run_rule(rule, bindings={names.pop(): float(card.tier_requirement)}))
                      if names and card is not None and len(names) == 1 else float(rule))
        except ValueError:
            amount = None
        found.append({"cards": amount, "share": chance / total if total else 0.0})
    return sorted(found, key=lambda one: (one["cards"] is None, one["cards"] or 0))


def _rolls(source: Source, outcomes: list[RollOutcome], passes: int | None) -> list[dict[str, Any]]:
    """The pack's distinct distributions, each with the passes it applies to.

    A pack whose record does not say how many passes it makes is tried up to
    the highest pass its own tests name.
    """
    named = [int(n) for one in outcomes for test in one.states if PASS_TEST.search(test)
             for n in re.findall(r"\d+", test)]
    cards_held = source.repo(CardRepo)
    found: list[dict[str, Any]] = []
    for at in range(passes or (max(named) + 1 if named else 1)):
        chance: dict[str, float] = defaultdict(float)
        given: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
        reads: set[str] = set()
        for one in outcomes:
            cards = _cards(one)
            reads.update(_depends_on(source, test) for test in _player_tests(one))
            if all(_holds(test, at) for test in one.states):
                for card in cards:
                    chance[card] += (one.chance or 0) / len(cards)
                    given[card][_amount_rule(one)] += (one.chance or 0) / len(cards)
        # A card this pass can give under some player state: its pass tests hold.
        here = [one for one in outcomes
                if all(_holds(test, at) for test in one.states if PASS_TEST.search(test))]
        rows = [
            {"card": source.item_name(card), "item": card, "chance": chance.get(card, 0.0),
             "set": _set(cards_held, card),
             "given": _given(cards_held, card, given[card], chance.get(card, 0.0))}
            for card in dict.fromkeys([c for one in here for c in _cards(one)])
            if chance.get(card, 0.0) > 0 and source.item_name(card) != card
        ]
        same = next((one for one in found if one["cards"] == rows), None)
        if same is not None:
            same["passes"].append(at)
            continue
        found.append({"passes": [at], "cards": rows, "dependsOn": sorted(reads)})
    return found


def _packs(source: Source) -> dict[str, tuple[list[RollOutcome], int | None]]:
    """Each pack's outcomes, and its passes where its record says."""
    packs: dict[str, tuple[list[RollOutcome], int | None]] = {}
    for one in source.repo(CardPackFacts).as_list:
        packs.setdefault(one.pack, ([], one.passes))[0].append(one)
    for box in source.repo(EventBoxFacts).as_list:
        if box.box.startswith("CardPack"):
            packs.setdefault(box.box, ([], None))[0].append(box)
    return packs


#: The card set whose cards are the boss cards.
BOSS_SET = "Bosses"


def _ordinal(at: int) -> str:
    if at % 100 in (11, 12, 13):
        return f"{at}th"
    return f"{at}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(at % 10, 'th')}"


def _level(amount: float, requirement: float) -> int:
    """The card level a pull's copies reach: ``N * k^2 + 1`` copies is level ``k + 1``."""
    return 1 + round(math.sqrt(max(amount - 1, 0) / requirement)) if requirement else 1


def pack_summary(source: Source, pack: str) -> str | None:
    """The pack in one line, from its code, for a new account.

    How many cards it gives, from which sets (largest share first), whether a
    pass is always a boss card or else how often one card at least is, and
    each border's share with the card level its copies reach. The game's shop
    shows the same as a picture, rounded (Spirit: 30% / 35% / 35% against the
    code's 29% / 35% / 36%), and its text field holds ``Blah``.

    `None` for a pack the code does not open.
    """
    found = _packs(source).get(pack)
    if found is None:
        return None
    rolls = _rolls(source, *found)
    by_pass = {at: rolled for rolled in rolls for at in rolled["passes"]}
    # Largest share of the first pulls first, as the shop's picture lists them.
    share: dict[str, float] = defaultdict(float)
    for rolled in rolls:
        for card in rolled["cards"]:
            share[card["set"]] += card["chance"] if rolled is rolls[0] else 0.0
    named = sorted(share, key=lambda one: -share[one])
    sentence = [f"Contains {len(by_pass)} cards from these sets: "
                f"{', '.join(named[:-1])} and {named[-1]}." if len(named) > 1
                else f"Contains {len(by_pass)} cards from the {named[0] if named else ''} set."]
    boss = {at: sum(card["chance"] for card in rolled["cards"] if card["set"] == BOSS_SET)
            for at, rolled in sorted(by_pass.items())}
    always = [at for at, chance in boss.items() if chance >= 1 - 1e-9]
    if always:
        sentence.append(f"The {' and '.join(_ordinal(at + 1) for at in always)} is always a Boss card.")
    elif any(boss.values()):
        none = math.prod(1 - chance for chance in boss.values())
        sentence.append(f"At least one is a Boss card {(1 - none) * 100:.0f}% of the time.")
    first = rolls[0]["cards"][0] if rolls and rolls[0]["cards"] else None
    card = source.repo(CardRepo).by_key.get(first["item"].removeprefix("Cards")) if first else None
    if first and card is not None:
        borders = [f"{one['share'] * 100:.0f}% Lv {_level(one['cards'], float(card.tier_requirement))}"
                   for one in first["given"] if one["cards"] is not None]
        sentence.append(f"Borders: {', '.join(borders)}.")
    return " ".join(sentence)


def card_pack_data(source: Source, version: str) -> DataPage:
    """Every card pack's odds per card, per pass."""
    packs = _packs(source)
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        # The card album's sets, in its order.
        "sets": list(dict.fromkeys(one.category for one in source.repo(CardRepo).as_list if one.category)),
        "packs": [
            {"pack": pack, "name": source.item_name(pack), "passes": passes,
             "rolls": _rolls(source, outcomes, passes)}
            for pack, (outcomes, passes) in sorted(packs.items())
        ],
    }
    return DataPage(
        title="Module:CardPack/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="CardPack-data.json",
    )

