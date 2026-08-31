"""What a map's own code says about how it looks: its ground, and its actors."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.scene_code import (
    find_scene_animations,
    find_scene_platforms,
)


def bundle(*bodies: str) -> bytes:
    """A bundle-shaped snippet of one or more compiled behaviours.

    Each body is ``(alias, script name, statements)`` written out the way the
    minifier does: the class is labelled with ``__name__`` and its handlers hang
    off a ``prototype`` assignment.
    """
    return "".join(bodies).encode()


def scene(alias: str, identifier: int, statements: str) -> str:
    return (
        f'{alias}.__name__="scripts.SceneEvents_{identifier}",'
        f"{alias}.prototype=E(ea.prototype,{{init:function(){{{statements}}}}});"
    )


def actor(alias: str, identifier: int, statements: str) -> str:
    return (
        f'{alias}.__name__="scripts.ActorEvents_{identifier}",'
        f"{alias}.prototype=E(ua.prototype,{{init:function(){{{statements}}}}});"
    )


def found(source: bytes) -> dict[int, dict[int, tuple[str, ...]]]:
    return find_scene_animations(parse(source))


def test_a_scene_names_the_picture_of_one_of_its_instances() -> None:
    source = bundle(scene("Hs", 3, 'c.getActor(7).setAnimation("Furnace")'))
    assert found(source) == {3: {7: ("Furnace",)}}


def test_the_number_is_the_instance_the_map_file_gives() -> None:
    # `getActor(7)` is the `aid` of the actor record, which is also the number
    # in its name. Reading it as anything else -- the actor type, or a position
    # in the list -- would put a shop where a chest is and look plausible.
    source = bundle(
        scene(
            "Hs",
            3,
            'c.getActor(7).setAnimation("Furnace"),c.getActor(2).setAnimation("Anvil")',
        )
    )
    assert found(source) == {3: {7: ("Furnace",), 2: ("Anvil",)}}


def test_a_conditional_call_keeps_both_candidates() -> None:
    # The game chooses between them while it runs. Keeping the first alone would
    # be this code making a choice the game has not made yet.
    source = bundle(
        scene(
            "Hs",
            9,
            'x?c.getActor(4).setAnimation("Tired_Mole"):c.getActor(4).setAnimation("Clown")',
        )
    )
    assert found(source) == {9: {4: ("Tired_Mole", "Clown")}}


def test_the_same_name_twice_is_recorded_once() -> None:
    source = bundle(
        scene(
            "Hs",
            9,
            'c.getActor(4).setAnimation("Clown"),c.getActor(4).setAnimation("Clown")',
        )
    )
    assert found(source) == {9: {4: ("Clown",)}}


def test_an_actor_behaviours_call_belongs_to_no_map() -> None:
    # `ActorEvents_*` runs on whichever map is loaded, so its `getActor` call is
    # not about any one of them. Attributing by whichever scene is nearest in
    # the file -- which is how this was first measured -- puts one map's
    # furniture on another's.
    source = bundle(
        scene("Hs", 3, 'c.getActor(7).setAnimation("Furnace")'),
        actor("wg", 53, 'c.getActor(1).setAnimation("Sewer")'),
    )
    assert found(source) == {3: {7: ("Furnace",)}}


def test_an_instance_worked_out_while_the_game_runs_is_not_named() -> None:
    # `getActor(this._Index)` names an instance this cannot know. Recording the
    # expression as though it were a number would put a name against an actor id
    # that does not exist.
    source = bundle(scene("Hs", 3, 'c.getActor(this._Index).setAnimation("Furnace")'))
    assert found(source) == {}


def test_a_bundle_with_no_scene_behaviours_names_nothing() -> None:
    assert found(b'var a=1;c.getActor(7).setAnimation("Furnace");') == {}


def test_a_map_names_the_ground_it_is_drawn_on() -> None:
    # `Plat13.png`. The map file says nothing at all about the ground, so
    # without this a decoded map is its furniture and its people on nothing.
    source = bundle(
        scene("Hs", 3, 'a.engine.getGameAttribute("Platforms")[1]=13')
    )
    assert find_scene_platforms(parse(source)) == {3: 13}


def test_the_slot_beside_it_is_not_the_ground() -> None:
    # Every scene sets `[0]` too and it is not what names a picture. Reading
    # the wrong slot gives a small number that is still a real filename.
    source = bundle(
        scene(
            "Hs",
            3,
            'a.engine.getGameAttribute("Platforms")[0]=1,'
            'a.engine.getGameAttribute("Platforms")[1]=13',
        )
    )
    assert find_scene_platforms(parse(source)) == {3: 13}


def test_a_map_that_names_two_grounds_names_none() -> None:
    # A second write is a map that changes its own ground while it runs.
    # Choosing either would be this deciding which, and both are wrong half
    # the time.
    source = bundle(
        scene(
            "Hs",
            3,
            'a.engine.getGameAttribute("Platforms")[1]=13,'
            'x?a.engine.getGameAttribute("Platforms")[1]=14:0',
        )
    )
    assert find_scene_platforms(parse(source)) == {}


def test_a_ground_worked_out_while_the_game_runs_is_not_named() -> None:
    source = bundle(
        scene("Hs", 3, 'a.engine.getGameAttribute("Platforms")[1]=this._n')
    )
    assert find_scene_platforms(parse(source)) == {}


def test_a_comparison_is_not_an_assignment() -> None:
    # `13 == Platforms[1]` is how the drawing code asks which map it is on, and
    # it sits beside the writes. Reading one as the other names every map after
    # whichever comparison came last.
    source = bundle(
        scene("Hs", 3, 'if(13==a.engine.getGameAttribute("Platforms")[1]){}')
    )
    assert find_scene_platforms(parse(source)) == {}
