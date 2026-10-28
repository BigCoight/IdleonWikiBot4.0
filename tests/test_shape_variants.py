"""A fact whose code the game rewrote keeps its old shape behind the new one."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, read_facts, retired
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.update_day import fact_breaks
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.variants import Variants
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

OLD = b'function f(){var a="CogSm";for(d=0;9>d;d++)b+=1}'
NEW = b'function f(){var a="CogSm";for(d=0,e=Math.round(9+g(21));e>d;d++)b+=1}'


class Climbs(Model):
    climbs: int
    unlock: int | None = None


def _fact(read: Variants | Pieces, retired_in: str | None = None) -> Fact[Climbs]:
    return Fact(name="climbs", about="climbs", at=WHOLE_FILE, read=read, gives=Climbs, retired_in=retired_in, place=Place("Rules"))


NEWER = Pieces(("for ($_, $_ = round($climbs + g($unlock)); $_ > $_; $_) $_",), holes={"climbs": Int(0, 99), "unlock": Int(0, 99)},
               anchor=Literal("CogSm"))
OLDER = Pieces(("for ($_; $climbs > $_; $_) $_",), holes={"climbs": Int(0, 99)}, anchor=Literal("CogSm"))
BOTH = _fact(Variants((NEWER, OLDER)))


@pytest.mark.parametrize(("source", "record"), [(OLD, {"climbs": 9}), (NEW, {"climbs": 9, "unlock": 21})])
def test_each_build_reads_through_the_shape_of_its_own_code(source: bytes, record: dict[str, int]) -> None:
    records, refused = read_facts(parse(source), source, (BOTH,))
    assert refused == {} and records["climbs"] == record


def test_where_no_shape_reads_the_newest_shapes_refusal_is_told() -> None:
    source = b'function f(){var a="CogSm";while(x)y()}'
    _records, refused = read_facts(parse(source), source, (BOTH,))
    assert "piece 1" in refused["climbs"]


def test_one_shape_is_not_variants() -> None:
    with pytest.raises(ValueError, match="two shapes"):
        Variants((OLDER,))


def test_a_retired_facts_refusal_is_a_removal_not_a_break() -> None:
    gone = _fact(OLDER, retired_in="1.23")
    source = b'function f(){var a="CogSm";while(x)y()}'
    _records, refused = read_facts(parse(source), source, (gone,))
    assert refused["climbs"].startswith("retired in 1.23: the game removed this rule (")
    assert retired(_fact(OLDER), "x") == "x"
    # Neither refused nor lost on the checklist.
    assert fact_breaks({}, ["climbs"], [], {}, retired=["climbs"]) == []


ARMS = b'function f(){var a="Arm";0==t?x(1):1==t?x(2):3==t?x(4):y()}'


def test_an_each_missing_an_arm_refuses_instead_of_reading_short() -> None:
    from idleonwikibot.core.extract.facts import FactNotFound
    from idleonwikibot.facts.shapes.pieces import Each

    def arms(arms: str | None) -> Pieces:
        return Pieces((Each("t == $at ? x($v) : $_", arms=arms),), holes={"at": Int(0, 99), "v": Int(0, 99)},
                      anchor=Literal("Arm"))

    tree = parse(ARMS)
    assert arms(None)(tree.root_node, ARMS) == {"at": [0, 1, 3], "v": [1, 2, 4]}
    with pytest.raises(FactNotFound, match=r"missing \[2\]"):
        arms("at")(tree.root_node, ARMS)
    with pytest.raises(ValueError, match="not a hole"):
        arms("v2")
