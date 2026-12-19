"""The event screen: its minigame, the minigame's prizes and odds, and the shop lineup.

All of it is in one behaviour, the screen asking whether the minigame may be
left (``CanExitEventMinigame``). Its ``init`` builds
the actor's ``_GenINFO`` by ``push`` from an empty list, so an entry's index is
its push's position, and three of them are the event's:

- ``[38]``, the shop's lineup (``"10 7 53 30 …".split(" ")``), the
  ``NinjaInfo[39]`` upgrades on sale, four to a page; from 1.27 what the branch
  ``RunCodeOfType("EventShop_Rotation")`` returns, kept as a rule
  (``event_shop_rotation``) and named here by ``lineup_from``;
- ``[213]``, the minigame on offer (0 to 4);
- ``[242]``, the odds the screen shows for the minigame's prizes
  (``"1.318%,2.561%,…"``). A build without it wrote the odds as a draw-time
  literal (``this._DT1="1.108%,…"``) instead; that form is read where the push
  is absent.

**The wheel** draws no odds string before the selector existed: it lands by a
chain of angle tests, read as its slices (``wheel``).

**An index is read where the code uses it**: the lineup and the Event Points
slot (``OptionsListAccount[310]``) in the purchase that spends the one on the
other, the minigame where the screen asks whether it may be left, the odds in
the loop that shows them.

**A prize chain** is a chain of tests on the minigame's score -- conditionals,
or an ``if``/``else`` chain, or the one running into the other -- each arm naming
its row on the prize card (``this._DN4 = n``, absent on the wheel, whose arms
test the slot it landed on) and paying out: account slots
raised (``OptionsListAccount[310] += 10``), items given, a cooking ribbon. A
ribbon is given in one of two forms: the action
(``_customBlock_ActionBlock("GiveCookRibbon","none",16,0)``), or, in 1.04, the
ribbon's number set into ``DummyNumber2`` by an arm whose loop places it on the
``Ribbon`` shelf. Each
chain is tied to the minigame it pays for by the code: the selector test
around it (``1 == this._GenINFO[213]``), or, where it is reached by a trigger
letter (``"l" == this._TRIGGEREDtext``), the selector tests around the code that
sets that letter.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.events.event_shop_rotation import ROTATION, SEPARATOR
from idleonwikibot.facts.shapes.anchors import Literal, Screen
from idleonwikibot.facts.shapes.atoms import Enclosing
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.composite import Entry, OneOf, Within
from idleonwikibot.facts.shapes.holes import Int, Number, Raw, Text
from idleonwikibot.facts.shapes.inside import After, Every, Readings
from idleonwikibot.facts.shapes.join import Join, Part
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.facts.shapes.tiers import ChainOf, Tiers
from idleonwikibot.facts.shapes.values import dug, number, rows, table
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.facts.shapes.written import WrittenNumber
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Tier(Model):
    """One of ``Chain.tiers``."""

    test: str | None
    row: int | None
    slots: dict[str, float]
    items: list[tuple[str, int | float]]
    ribbons: list[int]
    #: Daily Gifts boxes given, each as ``[skill type, box type]``.
    gifts: list[tuple[int, int]] = []
    computed: list[str]


class Chain(Model):
    """One of ``EventScreenRecord.chains``."""

    method: str
    #: None in a build whose screen offers the wheel alone.
    selector: int | None
    trigger: str | None
    tiers: list[Tier]


class Wheel(Model):
    """``EventScreenRecord.wheel``."""

    slot: int
    slices: list[list[int | float]]


class EventScreenRecord(Model):
    """The ``event_screen`` record."""

    #: The upgrades on sale, where the screen lists them; None where it pushes what ``lineup_from``
    #: returns (``facts.events.event_shop_rotation``).
    lineup: list[int] | None = None
    lineup_from: str | None = None
    #: None, as the odds, in a build whose screen offers the wheel alone (``wheel``).
    selector: int | None = None
    odds: list[str] | None = None
    chains: list[Chain]
    wheel: Wheel | None = None


#: The event screen: the behaviour whose code asks whether the minigame may be left.
SCREEN = Screen(holds=(Literal("CanExitEventMinigame"),))
#: The screen's behaviour by name, for a repository telling the screen's own grants
#: from others; the fact finds the screen by what its code names.
SCREEN_NAME = "scripts.ActorEvents_670"
#: The minigame on offer: read where the screen asks whether it may be left.
OFFERED = 'Thingies("CanExitEventMinigame", this._GenINFO[$selector], 0)'
#: The loop showing the odds of the minigame's prizes.
ODDS = 'for (this._DT1 = "" + this._GenINFO[$odds], $$$; $_; ) { $$$ }'
#: A purchase spends the Event Points the shop's lineup prices.
PURCHASE = ("OptionsListAccount[$points] = round(OptionsListAccount[$points]"
            " - CustomLists.h.NinjaInfo[39][round(this._GenINFO[$lineup][this._GenINFO[$_]] * 2 + 1)])")
#: The lineup pushed as what ``EventShop_Rotation`` returns, rather than as a list in the code.
ROTATED = f'("" + RunCodeOfType("{ROTATION}")).split("{SEPARATOR}")'
#: An arm's payout: its row on the prize card, slots raised, items, ribbons and gift boxes given.
PAYOUT = Readings({
    "row": Entry(Within("$_._DN4 = $row", {"row": Int()}, absent=True), "row"),
    "raised": Every(("OptionsListAccount[$slot] = round(OptionsListAccount[$slot] + $by)",
                     "OptionsListAccount[$slot] = OptionsListAccount[$slot] + $by"), {"slot": Int(), "by": Number()},
                    least=0, whole=("code", Raw())),
    "assigned": Every("OptionsListAccount[$_] = $_", {}, least=0, whole=("code", Raw())),
    "items": Every("GiveItem($item, $count, $$$)", {"item": Text(), "count": WrittenNumber()}, least=0,
                   whole=("code", Raw())),
    "given": Every("GiveItem($_, $_, $$$)", {}, least=0, whole=("code", Raw())),
    "ribbons": Every('ActionBlock("GiveCookRibbon", $_, $ribbon, $$$)', {"ribbon": WrittenNumber()}, least=0, flat=True),
    # The 1.04 form: the ribbon's number set where the arm places it on the shelf.
    "shelved": Every("DummyNumber2 = $ribbon", {"ribbon": WrittenNumber()}, least=0, flat=True),
    "shelf": Every("Ribbon[$_] = 1", {}, least=0),
    # A Daily Gifts box, pushed onto the boxes waiting to be opened as its skill type and box type.
    "gifts": Every('ActionBlock("GiveGiftbox", $_, $skill, $box)', {"skill": WrittenNumber(), "box": WrittenNumber()},
                   least=0, whole=("code", Raw())),
    "boxed": Every('ActionBlock("GiveGiftbox", $$$)', {}, least=0, whole=("code", Raw())),
})
#: The tests the screen guards a chain or a trigger with: the minigame on offer, the trigger letter.
GUARDS = (("$value == $_._GenINFO[$index]", {"value": Int(), "index": Int()}),
          ("$letter == this._TRIGGEREDtext", {"letter": Text()}))
#: A full turn of the wheel: the last slice's bound.
TURN = 360

PARTS: dict[str, Part] = {
    # The odds the screen shows, where a build pushes them.
    "slots": Variants(tuple(
        Pieces(anchor=SCREEN, pieces=(Same(PURCHASE), Same(OFFERED), Each(ODDS, least=0)), holes={
            "points": Int(), "lineup": lineup, "selector": Pushed(index="offered"), "odds": Pushed(split=",")})
        for lineup in (Pushed(shaped=ROTATED, code=True), Pushed(constant=True)))),
    "drawn": Collect("this._DT1 = $odds", {"odds": Text()}, anchor=SCREEN, least=0),
    # A chain is found from an arm: one naming its row on the card, or raising the Event Points.
    "chains": Collect(("$_._DN4 = $row", "OptionsListAccount[$slot] = round(OptionsListAccount[$slot] + $_)",
                       "OptionsListAccount[$slot] = OptionsListAccount[$slot] + $_"),
                      {"row": Int(), "slot": Int()},
                      whole=("chain", Readings({"chain": ChainOf(Tiers(Raw(), PAYOUT)), "guards": Enclosing(GUARDS)},
                                               spread=("guards",))), anchor=SCREEN, by=Method(), least=0),
    "triggers": Collect("this._TRIGGEREDtext = $set", {"set": Text()}, anchor=SCREEN, least=0,
                        whole=("guards", Enclosing(GUARDS)), spread=("guards",)),
    "wheel": Collect("this._DN2 = $chain", {"chain": Tiers(Entry(OneOf((("bound", "$bound >= this._DN1", {"bound": Number()}),),
                                                                       key=None), "bound"),
                                                           OneOf((("slot", "$slot", {"slot": Int()}),), key=None))},
                     whole=("landed", After(Entry(Within("this._GenINFO[$slot] = this._DN2", {"slot": Int()}), "slot"),
                                            block=True)), anchor=SCREEN, least=0),
}


def _guarded(one: dict[str, Json], selector: int | None) -> tuple[int | None, str | None]:
    """The minigame and the trigger letter the nearest guards name."""
    offered = [value for value, index in zip(dug(one, list, "value"), dug(one, list, "index"), strict=True)
               if index == selector]
    letters = dug(one, list, "letter")
    return (dug(offered[0], int) if offered else None), (dug(letters[0], str) if letters else None)


def _triggers(parts: dict[str, Json], selector: int | None) -> dict[str, int]:
    """For each trigger letter, the one minigame that guards setting it: a letter set
    by the handler of another letter takes that letter's."""
    direct: dict[str, set[int]] = {}
    inherits: dict[str, set[str]] = {}
    for one in rows(parts, "triggers"):
        offered, letter = _guarded(one, selector)
        name = dug(one, str, "set")
        if offered is not None:
            direct.setdefault(name, set()).add(offered)
        elif letter is not None and letter != name:
            inherits.setdefault(name, set()).add(letter)
    changed = True
    while changed:
        changed = False
        for name, parents in inherits.items():
            for parent in parents:
                before = len(direct.get(name, set()))
                direct.setdefault(name, set()).update(direct.get(parent, set()))
                changed = changed or len(direct[name]) != before
    return {letter: next(iter(values)) for letter, values in direct.items() if len(values) == 1}


def _tier(read: dict[str, Json]) -> dict[str, Json]:
    """One arm as the record gives it: its test, row, slots raised, items, ribbons and gift boxes given."""
    slots: dict[str, Json] = {}
    for one in rows(read, "raised"):
        slots[str(one["slot"])] = number(slots.get(str(one["slot"]), 0)) + number(one, "by")
    raised = {dug(one, str, "code") for one in rows(read, "raised")}
    items = rows(read, "items")
    given = {dug(one, str, "code") for one in items}
    ribbons = [*dug(read, list, "ribbons"), *(dug(read, list, "shelved") if dug(read, list, "shelf") else [])]
    computed: list[Json] = [code for code in (dug(one, str, "code") for one in rows(read, "assigned")) if code not in raised]
    computed += [code for code in (dug(one, str, "code") for one in rows(read, "given")) if code not in given]
    gifts = rows(read, "gifts")
    boxed = {dug(one, str, "code") for one in gifts}
    computed += [code for code in (dug(one, str, "code") for one in rows(read, "boxed")) if code not in boxed]
    return {"test": read["test"], "row": read["row"], "slots": slots, "items": [[one["item"], one["count"]] for one in items],
            "ribbons": ribbons, "gifts": [[one["skill"], one["box"]] for one in gifts], "computed": computed}


def _pays(tier: dict[str, Json]) -> bool:
    """Whether a tier hands anything over."""
    return bool(tier["slots"] or tier["items"] or tier["ribbons"] or tier["gifts"])


def _chains(parts: dict[str, Json], selector: int | None, points: int) -> list[Json]:
    """Each prize chain that pays, with the minigame it pays for.

    A chain reached by a trigger letter takes the minigame guarding the letter.
    """
    triggers = _triggers(parts, selector)
    found: dict[int, Json] = {}
    for method, matches in table(parts, "chains").items():
        for one in rows(matches):
            if "row" not in one and one.get("slot") != points:
                continue
            chain = table(one, "chain", "chain")
            at = dug(chain, int, "at")
            if at in found:
                continue
            tiers = [tier for tier in (_tier(read) for read in rows(chain, "tiers"))
                     if tier["row"] is not None or _pays(tier)]
            if len(tiers) < 2 or not any(_pays(tier) for tier in tiers):
                continue
            offered, letter = _guarded(table(one, "chain"), selector)
            if offered is None and letter is not None:
                offered = triggers.get(letter)
            found[at] = {"method": method.partition(".")[2], "selector": offered, "trigger": letter, "tiers": [*tiers]}
    return [found[at] for at in sorted(found)]


def _wheel(parts: dict[str, Json]) -> dict[str, Json] | None:
    """The wheel's slices, ``[upper bound, slot]`` ascending to a full turn; None where it has none.

    Raises:
        FactNotFound: If two chains land it, or its bounds do not rise to a full turn.
    """
    wheels: list[dict[str, Json]] = []
    for one in rows(parts, "wheel"):
        slices: list[Json] = [[tier["test"], tier["slot"]] for tier in rows(one, "chain") if tier["test"] is not None]
        if len(slices) < 2:  # noqa: PLR2004 -- a wheel has more than one slice
            continue
        bounds = [number(entry, 0) for entry in slices]
        if bounds != sorted(bounds) or bounds[-1] != TURN:
            raise FactNotFound(f"the wheel's slices do not rise to {TURN}: {bounds}")
        wheel: dict[str, Json] = {"slot": one["landed"], "slices": slices}
        if wheel not in wheels:
            wheels.append(wheel)
    if len(wheels) > 1:
        raise FactNotFound(f"the event screen lands its wheel by {len(wheels)} different chains")
    return wheels[0] if wheels else None


def _record(parts: dict[str, Json]) -> Record:
    slots = table(parts, "slots")
    lineup = slots["lineup"]
    record: dict[str, Json] = (
        {"lineup": None, "lineup_from": ROTATION} if isinstance(lineup, str)
        else {"lineup": [int(dug(one, str)) for one in dug(slots, list, "lineup")]}
    )
    record["selector"] = slots["selector"]
    odds = dug(slots, list, "odds")
    drawn = {said for said in (dug(one, str, "odds") for one in rows(parts, "drawn")) if "%," in said}
    if len(drawn) > 1:
        raise FactNotFound(f"the event screen draws {len(drawn)} odds strings")
    record["odds"] = odds[0] if odds else ([*drawn.pop().split(",")] if drawn else None)
    record["chains"] = _chains(parts, dug(slots, int, "offered"), dug(slots, int, "points"))
    wheel = _wheel(parts)
    if wheel is not None:
        record["wheel"] = wheel
    return record


EVENT_SCREEN = Fact(
    name="event_screen",
    at=WHOLE_FILE,
    about="the event screen's shop lineup, minigame, odds and prize chains",
    read=Join(PARTS, record=_record),
    gives=EventScreenRecord,
    place=Place("Events"),
)
