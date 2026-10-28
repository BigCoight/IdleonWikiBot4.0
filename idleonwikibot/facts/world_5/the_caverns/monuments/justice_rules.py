"""How the Justice monument picks its next case, and the marks a verdict leaves for later picks.

The monument keeps its state in its screen's ``_GenINFO``: a slot per currency,
named by the verdict code's own loop::

    this._DT1 = "m,c,h,d,r" ... I[Math.round(132 + s + 4 * Math.floor(s / 4))] += JusticeAccept(letter)

so ``m`` is slot 132, ``c`` 133, ``h`` 134, ``d`` 135 and ``r`` 140. The case
being heard is the slot ``HolesInfo[62]`` is read at; the cases heard so far the
slot the picker counts with ``0 == (heard + 1) % N``. Marks live on
``_GenINFO[143].h``: ``TimmyRejections``, ``ChestMag`` and the rest.

The picker splits on ``0 == (heard + 1) % N`` (every ``N``-th case is the
harbinger's) and, in each branch, sets the case: a number, a ``randomInt``
range, a list, or a redraw (``for (; <excluded>; ) case = randomInt(0, cases - 1)``
draws again while any excluded part holds). Each pick is read with the tests
guarding it (``core.extract.guards``) as **atoms**:

- ``{"every": N, "at": r}``: the cases heard plus one leave ``r`` over ``N``;
- ``{"stat": letter, "op": op, "value": n}``: a currency compared with a number;
- ``{"mark": name, "op": op, "value": n}``: a mark's count compared;
- ``{"mark": name, "held": bool}``: a mark held, or not;
- ``{"case": op, "value": n}``: the case drawn compared (a redraw's exclusions),
  ``"plus": mark`` where the number is offset by a mark's count;
- ``{"heard": op, "value": n}``: the cases heard compared;
- ``{"npc": n}``: the case's speaker (``HolesInfo[62][case]``'s first field);
- ``{"verdict": n}``: the verdict given (``this._DN1``: 0 approve, 1 reject);
- ``{"chance": expression}``: ``randomFloat() < expression``, its slots named by letter;
- ``{"not": [atoms]}``: a test negated whole;
- ``{"code": text}``: a test of no known kind, kept as its canonical code.

The changes: every assignment to a currency or a mark, in the code reading the
cases, under one of the monument's own tests (the screen's map and menu tests
are left out). An expression is written as the code writes it, its slots named
by letter, its marks by name and a verdict's amount as ``approve_<letter>`` or
``reject_<letter>``.
"""

from __future__ import annotations

import re
from collections.abc import Mapping

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Indexed, Name
from idleonwikibot.facts.shapes.atoms import Alternatives, Atom, Atoms, Guards
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, MemberOf, OneOf, Within
from idleonwikibot.facts.shapes.grants import Preceding
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.values import dug, number, rows, table
from idleonwikibot.facts.shapes.written import Written
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class JusticeRulesRecord(Model):
    """The ``justice_rules`` record."""

    #: Each currency letter and its slot.
    letters: dict[str, int]
    #: The harbinger's turn: every this many cases.
    every: int
    #: Each pick: the case, range or list, and its tests.
    picks: list[dict[str, Json]]
    #: Each part of the redraw: a case drawn while it holds is drawn again.
    redraws: list[dict[str, Json]]
    #: Each change to a currency (``stat``) or a mark under a case, speaker or verdict test.
    changes: list[dict[str, Json]]


#: A slot of the screen's list, and a mark kept on one of its slots.
SLOT = "this._GenINFO[$slot]"
MARK = MemberOf(None, owner=("this._GenINFO[$_].h",))
#: A case drawn from all of them.
ANY = "random.randomInt(0, round(CustomLists.h.HolesInfo[62].length - 1))"
#: The picker's test: every ``N``-th case heard.
TURN = "0 == (this._GenINFO[$_] + 1) % $_"
#: An expression's parts, named: a slot as ``slot<n>`` (named by letter in the record), a mark, a verdict's amount.
WRITTEN = Written((
    (SLOT, {"slot": Int()}, "slot{slot}"),
    ("$mark", {"mark": MARK}, "{mark}"),
    ('RunCodeOfTypeXforThingY("JusticeAccept", $letter)', {"letter": Text()}, "approve_{letter}"),
    ('RunCodeOfTypeXforThingY("JusticeReject", $letter)', {"letter": Text()}, "reject_{letter}"),
))
#: Each comparison as the code may write it: the operator, and as read with the subject on the left.
COMPARED = (("==", "=="), ("===", "=="), ("!=", "!="), ("!==", "!="), (">", ">"), (">=", ">="))
#: Each as read with the subject on the right; a match of ``==`` binds its sides one way only, so both are written.
MIRRORED = {">": "<", ">=": "<=", "==": "==", "===": "==", "!=": "!=", "!==": "!="}


def _number_text(value: float) -> str:
    return f"{round(value, 6):g}"


def _compared(subject: str, holes: Mapping[str, HoleType], whole: str | None = None) -> tuple[Atom, ...]:
    """``subject`` compared with a number, each way round the code may write it."""
    found = [Atom(f"{subject} {written} $value", {**holes, "value": Number()}, {"op": op}, whole=whole)
             for written, op in COMPARED]
    found += [Atom(f"$value {written} {subject}", {**holes, "value": Number()}, {"op": MIRRORED[written]}, whole=whole)
              for written in MIRRORED]
    return tuple(found)


ATOMS = Atoms((
    Atom("$at == random.randomInt($from, $to)", {"at": Int(), "from": Int(), "to": Int()},
         made=lambda one: {"chance": f"1/{number(one, 'to') - number(one, 'from') + 1}"}),
    Atom("$at == (this._GenINFO[$turn] + 1) % $every", {"at": Int(), "turn": Int(), "every": Int()},
         whole="code"),
    Atom("Object.prototype.hasOwnProperty.call(this._GenINFO[$_].h, $mark)", {"mark": Text()}, {"held": True}),
    Atom("!Object.prototype.hasOwnProperty.call(this._GenINFO[$_].h, $mark)", {"mark": Text()}, {"held": False}),
    Atom("$chance > random.randomFloat()", {"chance": WRITTEN}),
    Atom("random.randomFloat() >= $low", {"low": Number()}, made=lambda one: {"chance": _number_text(1 - number(one, "low"))}),
    *(Atom(test, {"value": Int(), "plus": MARK}, {"case": op}) for written, op in COMPARED[:4]
      for test in (f"this._GenINFO[$_] {written} round($value + $plus)",)),
    *_compared(SLOT, {"slot": Int()}, whole="code"),
    *_compared("$mark", {"mark": MARK}),
    Atom('$value == ("" + CustomLists.h.HolesInfo[62][$_]).split("|")[0]', {"value": Number()}, {"npc": True}),
    Atom("this._DN1 == $value", {"value": Number()}, {"verdict": True}),
))

#: What a pick sets the case to.
DRAWN = OneOf((
    ("range", "random.randomInt($from, $to)", {"from": Int(), "to": Int()}),
    ("any", ANY, {}),
    ("case", "$case", {"case": Int()}),
    ("listed", 'this._DT2.split(",")[$_]', {}),
    ("other", "$_", {}),
))
PICKER = Collect(
    (f"if ({TURN.replace('$_', '$heard', 1).replace('$_', '$every')}) {{ $$$ }} else {{ $$$ }}",),
    {"heard": Int(), "every": Int()},
    whole=("body", Readings({
        "case": Entry(Within(f"{SLOT} = {ANY}", {"slot": Int()}), "slot"),
        # A sequence ending in the pick is matched by its value too: the same row twice.
        "picks": Every(f"{SLOT} = $drawn", {"slot": Int(), "drawn": DRAWN}, least=0, distinct=True, whole=("tests", Readings({
            "when": Guards(ATOMS, until=TURN),
            "lists": Preceding(Every("this._DT2 = $list", {"list": Text()}, least=0, flat=True)),
        }))),
        "redraws": Every(f"for ($_; $test; ) {{ {SLOT} = {ANY} }}", {"slot": Int(), "test": Alternatives(ATOMS)}, least=0),
    })),
    spread=("body",), anchor=Name("HolesInfo"), one=True,
)
LETTERS = Collect(
    "for ($$$, this._DT1 = $letters, $$$; $_; ) { $$$; this._GenINFO[round($base + $_ + $step * floor($_ / $size))] = $_ }",
    {"letters": Text(), "base": Int(), "step": Int(), "size": Int()}, anchor=Name("_DT1"),
)
CHANGES = Collect(
    "$target = $value",
    {"target": OneOf((("stat", SLOT, {"slot": Int()}), ("mark", "$mark", {"mark": MARK}),
                      ("mark", "$mark", {"mark": MemberOf(None, owner=("i.h",))}))), "value": WRITTEN},
    whole=("when", Guards(ATOMS)), anchor=Indexed("HolesInfo", "62"), least=0,
)


class _Names:
    """The screen's slots named: by letter, the case, the cases heard."""

    def __init__(self, letters: dict[str, int], case: int, heard: int) -> None:
        self.letters = {slot: letter for letter, slot in letters.items()}
        self.case, self.heard = case, heard

    def text(self, said: str) -> str:
        """``said`` with each ``slot<n>`` named by letter, or as the case."""
        def named(found: re.Match[str]) -> str:
            slot = int(found.group(1))
            return self.letters.get(slot, "case" if slot == self.case else found.group(0))
        return re.sub(r"\bslot(\d+)\b", named, said)

    def atom(self, atom: dict[str, Json]) -> dict[str, Json]:
        """An atom as the record gives it: slots named, numbers whole where they are."""
        if "all" in atom or "not" in atom:
            key = "all" if "all" in atom else "not"
            return {key: [self.atom(one) for one in rows(atom, key)]}
        if "turn" in atom:
            return {"every": atom["every"], "at": atom["at"]} if atom["turn"] == self.heard else {"code": atom["code"]}
        if "chance" in atom:
            return {"chance": self.text(dug(atom, str, "chance"))}
        value = _whole(atom["value"]) if "value" in atom else None
        if "slot" in atom:
            slot = dug(atom, int, "slot")
            if slot == self.case:
                return {"case": atom["op"], "value": value}
            if slot in self.letters:
                return {"stat": self.letters[slot], "op": atom["op"], "value": value}
            return {"heard": atom["op"], "value": value} if slot == self.heard else {"code": atom["code"]}
        for flag in ("npc", "verdict"):
            if flag in atom:
                return {flag: value}
        if "held" in atom:
            return {"mark": atom["mark"], "held": atom["held"]}
        return {"mark": atom["mark"], "op": atom["op"], "value": value} if "mark" in atom else atom


def _whole(value: Json) -> Json:
    return int(value) if isinstance(value, float) and value == int(value) else value


def _about(atom: dict[str, Json]) -> bool:
    """Whether an atom tests the monument's own state, not the screen's."""
    for key in ("not", "all"):
        if key in atom:
            return all(_about(one) for one in rows(atom, key))
    return "code" not in atom


def _letters(read: Json) -> dict[str, int]:
    """Each letter's slot: the loop's slot formula at the letter's place.

    Raises:
        FactNotFound: If no loop names single letters.
    """
    for one in rows(read):
        letters = dug(one, str, "letters").split(",")
        if all(len(letter) == 1 and "a" <= letter <= "z" for letter in letters):
            base, step, size = (dug(one, int, name) for name in ("base", "step", "size"))
            return {letter: base + at + step * (at // size) for at, letter in enumerate(letters)}
    raise FactNotFound("the Justice letters loop is not found")


def _pick(one: dict[str, Json], names: _Names) -> Json:
    """One pick: what it sets the case to, and its tests.

    Raises:
        FactNotFound: If it sets the case to none of the known kinds.
    """
    drawn, tests = table(one, "drawn"), table(one, "tests")
    kind = drawn["kind"]
    found: dict[str, Json]
    if kind == "range":
        found = {"from": drawn["from"], "to": drawn["to"]}
    elif kind == "case":
        found = {"cases": [drawn["case"]]}
    elif kind == "listed" and (lists := [said for said in (dug(n, str) for n in dug(tests, list, "lists"))
                                         if said and all(char.isdigit() or char == "," for char in said)]):
        found = {"cases": [int(case) for case in lists[-1].split(",")]}
    else:
        raise FactNotFound(f"a Justice pick is none of the known kinds: {kind}")
    return {**found, "when": [names.atom(atom) for atom in rows(tests, "when")]}


def _record(parts: dict[str, Json]) -> Record:
    letters, picker = _letters(parts["letters"]), table(parts, "picker")
    names = _Names(letters, dug(picker, int, "case"), dug(picker, int, "heard"))
    chosen = [one for one in rows(picker, "picks") if one["slot"] == names.case]
    drawn = [table(one, "drawn")["kind"] for one in chosen]
    if drawn.count("any") != len(rows(picker, "redraws")):
        raise FactNotFound("the Justice picker draws a case from all of them outside a redraw")
    picks = [_pick(one, names) for one in chosen if table(one, "drawn")["kind"] != "any"]
    if not picks:
        raise FactNotFound("the Justice picker sets no case")
    redraws: list[Json] = [{"when": [names.atom(atom) for atom in rows(part)]}
                           for one in rows(picker, "redraws") for part in dug(one, list, "test")]
    changes: list[Json] = []
    for one in rows(parts, "changes"):
        target = table(one, "target")
        if target["kind"] == "stat" and target["slot"] not in names.letters:
            continue
        when = [atom for atom in (names.atom(test) for test in rows(one, "when")) if _about(atom)]
        if when:
            what = {"stat": names.letters[dug(target, int, "slot")]} if target["kind"] == "stat" else {"mark": target["mark"]}
            changes.append({**what, "value": names.text(dug(one, str, "value")), "when": [*when]})
    return {"letters": {**letters}, "every": picker["every"], "picks": picks, "redraws": redraws, "changes": changes}


#: How the Justice monument picks its next case.
JUSTICE_RULES = Fact(
    name="justice_rules",
    at=WHOLE_FILE,
    about="how the Justice monument picks its next case, and the marks a verdict leaves for later picks",
    read=Join({"letters": LETTERS, "picker": PICKER, "changes": CHANGES}, record=_record),
    gives=JusticeRulesRecord,
    place=Place("The Caverns", "Monuments"),
)
