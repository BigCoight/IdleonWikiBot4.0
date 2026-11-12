"""Reaching a save slot the game does not choose with a literal."""

from __future__ import annotations

from idleonwikibot.core.extract.index_expressions import Shape, shape_of
from idleonwikibot.core.extract.indexes import find_indirect_slots
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.writes import find_slot_writes


def slots(source: bytes) -> dict[tuple[str, tuple[int, ...]], str]:
    """Every slot the indirect finder reaches, and how it says it got there."""
    found = find_indirect_slots(parse(source))
    reached = {(write.container, write.path): write.reached for write in found.writes}
    for slot in found.reads:
        reached.setdefault(slot, "read")
    return reached


def test_a_slot_a_loop_walks_is_reached_at_every_number_the_loop_takes() -> None:
    # `save.TowerInfo` is written fourteen times in the real bundle and once with
    # a literal index. Without this the container holding every tower's level
    # looks, to the only code that inspects it, like one the game never writes.
    source = (
        b'for(s=0;3>s;)a.engine.getGameAttribute("TowerInfo")[54+s]=-1,s++'
    )
    assert sorted(slots(source)) == [
        ("TowerInfo", (54,)),
        ("TowerInfo", (55,)),
        ("TowerInfo", (56,)),
    ]


def test_a_loop_whose_bound_is_not_a_literal_reaches_nothing() -> None:
    # `for (i = 0; save.Holes.length > i;)` walks whatever that account happens
    # to hold. Enumerating it would record slot numbers that are a fact about one
    # player's save file rather than about the game.
    source = (
        b'for(s=0;a.engine.getGameAttribute("Holes").length>s;)'
        b'a.engine.getGameAttribute("Holes")[s]=0,s++'
    )
    assert slots(source) == {}


def test_an_index_the_loop_does_not_fix_is_left_alone() -> None:
    # `getGameAttribute("MonsterHP")[0 | this._MonsterID]` picks a slot that
    # exists only while the game runs. 266 of the 273 writes to MonsterAlive are
    # that shape, and a number invented for one would be indistinguishable in the
    # atlas from one that was worked out.
    source = (
        b'for(s=0;3>s;)a.engine.getGameAttribute("MonsterHP")[0|this._MonsterID]=1,s++'
    )
    assert slots(source) == {}


def test_two_brackets_moving_at_once_is_a_grid_and_is_refused() -> None:
    # `save.Research[i][j]` resolves to 880 cells on 1.20d, and no cell of a grid
    # is a subject anybody can name: what means something is the row or the
    # column, and this pass cannot tell which. Recording all 880 would bury the
    # 227 slots the atlas does name.
    source = (
        b'for(i=0;2>i;){for(j=0;2>j;)'
        b'a.engine.getGameAttribute("Research")[i][j]=0,j++;i++}'
    )
    assert slots(source) == {}
    reasons = find_indirect_slots(parse(source)).reach.declined
    assert "two of the brackets move, so the access walks a grid" in reasons


def test_a_literal_row_with_a_walked_column_is_still_reached() -> None:
    # The counterpart to the grid refusal: only one bracket moves, so each slot
    # of one known row is a slot, and `save.Holes[11][37]` is exactly the shape
    # the atlas already records names at.
    source = (
        b'for(s=0;2>s;)a.engine.getGameAttribute("Holes")[11][36+s]=0,s++'
    )
    assert sorted(slots(source)) == [("Holes", (11, 36)), ("Holes", (11, 37))]


def test_a_local_holding_a_container_is_followed_to_the_write() -> None:
    # `var v = getGameAttribute("X"); v[3] = 1` never names the container at the
    # write, so the write inference saw nothing at all there.
    source = (
        b'var v=a.engine.getGameAttribute("Holes");'
        b'for(s=0;2>s;)v[3+s]=1,s++'
    )
    assert sorted(slots(source)) == [("Holes", (3,)), ("Holes", (4,))]


def test_a_local_rebound_inside_one_function_takes_its_nearest_binding() -> None:
    # The minifier reuses one temporary for several containers inside a function
    # -- 622 of 2,555 names on 1.20d. Taking any binding of the name would
    # attribute a write to whichever container happened to be bound first, which
    # is a wrong container on a real slot number.
    source = (
        b'function f(){'
        b'v=a.engine.getGameAttribute("Holes");'
        b'for(s=0;1>s;)v[3]=1,s++;'
        b'v=a.engine.getGameAttribute("Sushi");'
        b'for(t=0;1>t;)v[4]=1,t++}'
    )
    assert sorted(slots(source)) == [("Holes", (3,)), ("Sushi", (4,))]


def test_a_use_before_any_binding_is_not_attributed_to_a_later_one() -> None:
    # The value in the name here came from somewhere this pass cannot see.
    # Reading the binding below it would say the write went to a container the
    # code had not yet put in the name.
    source = (
        b'function f(){for(s=0;1>s;)v[3]=1,s++;'
        b'v=a.engine.getGameAttribute("Holes")}'
    )
    assert slots(source) == {}


def test_the_haxe_integer_cast_is_peeled_before_the_index_is_read() -> None:
    # The compiler writes `9 + t | 0` almost everywhere. Left on, the index is a
    # bitwise-or expression rather than an offset, and every loop this pass
    # exists for would be declined for arithmetic it does not do.
    source = b'for(t=0;2>t;)a.engine.getGameAttribute("TowerInfo")[9+t|0]=1,t++'
    assert sorted(slots(source)) == [("TowerInfo", (9,)), ("TowerInfo", (10,))]


def test_the_compilers_counted_loop_shape_is_followed() -> None:
    # Haxe writes a counted loop as `for (e = 0; 9 > e;) { var t = e++; ... }`,
    # so the name in the index is never the one the header declares. Without
    # this alias every counted loop in the bundle reads as one whose index
    # mentions nothing the loop fixes.
    source = (
        b'for(e=0;2>e;){var t=e++;a.engine.getGameAttribute("Atoms")[t]=1}'
    )
    assert sorted(slots(source)) == [("Atoms", (0,)), ("Atoms", (1,))]


def test_a_prefix_increment_is_not_the_loop_variables_current_value() -> None:
    # `var t = ++e` is the *next* value. One off by one in a slot number is a
    # wrong name that looks exactly like a right one, so the shape is refused
    # rather than reasoned about.
    source = (
        b'for(e=0;2>e;){var t=++e;a.engine.getGameAttribute("Atoms")[t]=1}'
    )
    assert slots(source) == {}


def test_a_run_one_loop_walks_is_recorded_as_a_span() -> None:
    # A reader meets these slots as a run: the rendered rule says
    # `save.TowerInfo[9 + t]` under a header saying it walks `[9..11]`, and never
    # `save.TowerInfo[10]`. The run is the subject a name attaches to.
    source = b'for(t=0;3>t;)a.engine.getGameAttribute("TowerInfo")[9+t]=1,t++'
    assert find_indirect_slots(parse(source)).spans == {("TowerInfo", 9, 11): 1}


def test_a_loop_of_one_iteration_is_a_slot_and_not_a_run() -> None:
    # A run of one is a slot, and writing it as a span would name a group with
    # one member -- two different claims about the same thing.
    source = b'for(t=0;1>t;)a.engine.getGameAttribute("Atoms")[9+t]=1,t++'
    found = find_indirect_slots(parse(source))
    assert found.spans == {}
    assert [(w.container, w.path) for w in found.writes] == [("Atoms", (9,))]


def test_a_literal_index_is_left_to_the_finder_that_already_has_it() -> None:
    # Both finders reaching the same write would count it twice everywhere the
    # two are added together, and the counts in the report are meant to add up.
    source = b'for(t=0;2>t;)a.engine.getGameAttribute("Atoms")[5]=1,t++'
    assert find_indirect_slots(parse(source)).writes == []
    assert [(w.container, w.path) for w in find_slot_writes(parse(source))] == [
        ("Atoms", (5,))
    ]


def test_a_write_says_which_loop_fixed_its_slot_number() -> None:
    # A resolved slot number is a derived claim and reads in a report exactly
    # like one the bundle spells. Saying which loop is what lets a reviewer
    # check it rather than take it.
    source = b'for(t=0;3>t;)a.engine.getGameAttribute("TowerInfo")[9+t]=1,t++'
    reached = {write.reached for write in find_indirect_slots(parse(source)).writes}
    assert reached == {"the slot number is fixed by `t` over 0..2, which walks 9..11"}


def test_an_index_is_classified_by_what_chooses_the_slot() -> None:
    # The order of the test is the classification: an index that reads another
    # container is that whatever arithmetic is wrapped round it, because that is
    # what puts it out of reach.
    def index(source: bytes) -> Shape:
        node = next(
            child
            for child in _walk(parse(source).root_node)
            if child.type == "subscript_expression"
        )
        return shape_of(node.child_by_field_name("index"))

    assert index(b'a.engine.getGameAttribute("X")[5]') is Shape.LITERAL
    assert index(b'a.engine.getGameAttribute("X")[9+t|0]') is Shape.VARIABLE
    assert index(b'a.engine.getGameAttribute("X")[this._DN1]') is Shape.FIELD
    assert index(b'a.engine.getGameAttribute("X")[c.randomInt(0,9)]') is Shape.CALL
    assert (
        index(b'a.engine.getGameAttribute("X")[0|a.engine.getGameAttribute("Y")]')
        is Shape.SAVE_VALUE
    )


def _walk(node: object) -> list:  # type: ignore[type-arg]
    stack = [node]
    out = []
    while stack:
        current = stack.pop()
        out.append(current)
        stack.extend(current.children)  # type: ignore[attr-defined]
    return out
