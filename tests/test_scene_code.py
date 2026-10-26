"""What a map's own code says about how it looks: its ground, and its actors."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.scene_code.animations import (
    find_scene_animations,
    find_scene_platforms,
)
from idleonwikibot.core.extract.scene_code.arrangement import (
    Arrangement,
    find_scene_arrangement,
)
from idleonwikibot.core.extract.scene_code.backgrounds import find_map_backgrounds
from idleonwikibot.core.extract.scene_code.creations import Creation, find_scene_creations
from idleonwikibot.core.extract.scene_code.growth import (
    find_actor_animation_growth,
    find_actor_growth,
)
from idleonwikibot.core.extract.scene_code.portals import find_portal_pictures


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


def arranged(source: bytes) -> dict[int, dict[int, Arrangement]]:
    return find_scene_arrangement(parse(source))


def elsewhere(alias: str, identifier: int, statements: str) -> str:
    """A scene whose statements sit in a handler that is not ``init``."""
    return (
        f'{alias}.__name__="scripts.SceneEvents_{identifier}",'
        f"{alias}.prototype=E(ea.prototype,"
        f"{{_event_Drawing:function(){{{statements}}}}});"
    )


def test_the_code_moves_an_actor_the_file_placed() -> None:
    source = bundle(scene("Hs", 3, "c.getActor(14).setX(212),c.getActor(14).setY(374)"))
    one = arranged(source)[3][14]
    assert (one.x, one.y) == (212.0, 374.0)


def test_a_growTo_reads_its_factors_and_not_its_duration() -> None:
    # `growTo(2, 2, .3, t.linear)` -- how long the change takes and how it eases
    # follow the two factors, and neither is a size.
    source = bundle(scene("Hs", 3, "c.getActor(9).growTo(2,2,.3,t.linear)"))
    one = arranged(source)[3][9]
    assert (one.grow_x, one.grow_y) == (2.0, 2.0)


def test_a_negative_factor_is_kept_because_it_is_a_flip() -> None:
    source = bundle(scene("Hs", 3, "c.getActor(9).growTo(-2,2,0)"))
    assert arranged(source)[3][9].grow_x == -2.0


def test_an_actor_is_read_where_it_is_the_argument_rather_than_the_subject() -> None:
    # `c.recycleActor(c.getActor(31))`, which is how the game writes this one.
    source = bundle(scene("Hs", 3, "c.recycleActor(c.getActor(31))"))
    one = arranged(source)[3][31]
    assert one.drawn is False
    assert one.removed == "recycleActor"


def test_a_removal_inside_a_branch_is_a_candidate_and_not_a_fact() -> None:
    # 51 of the 54 actors an init hides are hidden conditionally, so applying
    # them all empties maps of furniture a player can see.
    source = bundle(
        scene("Hs", 3, "a.engine.getGameAttribute('X')&&c.getActor(11).disableActorDrawing()")
    )
    one = arranged(source)[3][11]
    assert one.drawn is True
    assert one.removed_maybe == "disableActorDrawing"


def test_a_call_outside_init_is_animation_and_not_layout() -> None:
    source = bundle(elsewhere("Hs", 3, "c.getActor(14).setY(374)"))
    assert arranged(source) == {}


def test_where_a_reordering_was_said_is_kept_so_the_order_survives() -> None:
    # Each sendToBack puts that actor behind everything at the moment it runs,
    # so of two the later call ends up further back.
    source = bundle(scene("Hs", 3, "c.getActor(4).sendToBack(),c.getActor(9).sendToBack()"))
    found_ = arranged(source)[3]
    assert found_[4].to_back and found_[9].to_back
    assert found_[9].ordered_at > found_[4].ordered_at


def test_a_value_the_game_works_out_while_it_runs_is_refused() -> None:
    # `setZIndex(getGameAttribute("OriginPixelActor")[0].getZIndex())` -- all 13
    # of the bundle's setZIndex calls take a value this cannot know.
    source = bundle(
        scene("Hs", 3, 'c.getActor(2).setZIndex(a.engine.getGameAttribute("O")[0].getZIndex())')
    )
    assert arranged(source) == {}


def actor_behaviour(alias: str, type_id: int, statements: str) -> str:
    """One actor type's own behaviour. The number is the actor **type's** id."""
    return (
        f'{alias}.__name__="scripts.ActorEvents_{type_id}",'
        f"{alias}.prototype=E(ua.prototype,{{init:function(){{{statements}}}}});"
    )


def test_an_actor_type_that_resizes_itself_is_read() -> None:
    # The NPCs double themselves in their own behaviour, which is why they come
    # out half size in a picture built from the map file and the scene alone.
    source = bundle(actor_behaviour("Vl", 83, "this.actor.growTo(2,2,.01,t.linear)"))
    assert find_actor_growth(parse(source)) == {83: (2.0, 2.0)}


def test_a_type_that_resizes_itself_several_ways_is_refused() -> None:
    # Sixteen of the nineteen do this and which one runs depends on state that
    # cannot be seen here. A plausible size is worse than none.
    source = bundle(
        actor_behaviour("Vl", 358, "this.actor.growTo(2,2,0),this.actor.growTo(3,3,0)")
    )
    assert find_actor_growth(parse(source)) == {}


def test_a_map_takes_its_parallax_picture_from_its_group() -> None:
    # `_AllMapsForAnimationX[i]` holding the map means `<i>bg.png` is its sky,
    # so the group's position is the number in the filename.
    source = bundle(
        actor_behaviour(
            "Bi",
            81,
            "this._DummyList=[],this._DummyList.push(6),this._DummyList.push(7),"
            "this._AllMapsForAnimationX.push(this._DummyList),"
            "this._DummyList=[],this._DummyList.push(50),"
            "this._AllMapsForAnimationX.push(this._DummyList)",
        )
    )
    assert find_map_backgrounds(parse(source)) == {6: 0, 7: 0, 50: 1}


def test_a_created_actor_is_read_where_it_states_its_place() -> None:
    # 2 portals are placed across every map file and 303 are made this way.
    source = bundle(scene("Hs", 3, "c.createRecycledActor(c.getActorType(47),288,316,0)"))
    assert find_scene_creations(parse(source)) == {3: (Creation(type_id=47, x=288.0, y=316.0),)}


def test_a_created_actor_whose_place_is_worked_out_is_refused() -> None:
    source = bundle(
        scene("Hs", 3, "c.createRecycledActor(c.getActorType(47),this._X,316,0)")
    )
    assert find_scene_creations(parse(source)) == {}


def test_a_type_that_resizes_only_certain_pictures_is_read_by_name() -> None:
    # `Scenery3` doubles a `Event_cardo` and leaves a `filler` alone, and says
    # which by writing the names out.
    source = bundle(
        actor_behaviour(
            "Ye",
            672,
            'D.contains("Wheelz Event_cardo Chesto".split(" "),""+this.actor.getAnimation())'
            "&&this.actor.growTo(2,2,.01,t.linear)",
        )
    )
    assert find_actor_animation_growth(parse(source)) == {
        672: {
            "Wheelz": (2.0, 2.0),
            "Event_cardo": (2.0, 2.0),
            "Chesto": (2.0, 2.0),
        }
    }


def test_one_named_picture_is_read_the_same_way() -> None:
    source = bundle(
        actor_behaviour(
            "Ye", 672, '"fillerzzz"==this.actor.getAnimation()&&this.actor.growTo(2,2,.1)'
        )
    )
    assert find_actor_animation_growth(parse(source)) == {672: {"fillerzzz": (2.0, 2.0)}}


def test_a_branch_guarded_by_names_grows_those_pictures() -> None:
    source = bundle(
        actor_behaviour(
            "Ye",
            358,
            'if("Skulls"==this.actor.getAnimation()||"Skull"==this.actor.getAnimation()){this.actor.growTo(2,2,0,t.linear)}',
        )
    )
    assert find_actor_animation_growth(parse(source)) == {358: {"Skulls": (2.0, 2.0), "Skull": (2.0, 2.0)}}


def test_a_list_that_is_not_asked_about_the_animation_is_not_a_size() -> None:
    # A list of strings the guard never compares to `getAnimation()` is some
    # other list, and reading it would attach a size to names picked at random.
    source = bundle(
        actor_behaviour(
            "Ye",
            672,
            'D.contains("Wheelz Chesto".split(" "),""+this._Type)'
            "&&this.actor.growTo(2,2,.01)",
        )
    )
    assert find_actor_animation_growth(parse(source)) == {}


def test_a_call_in_a_test_runs_and_is_read() -> None:
    # The minifier packs whole runs of statements into an `if` condition --
    # `GrasslandaTown` creates its three portals inside one 387 expressions
    # long. A condition is always evaluated, so those calls always run.
    source = bundle(
        scene(
            "Hs",
            3,
            "if(c.createRecycledActor(c.getActorType(47),3,234,2),"
            '"On"==p._customBlock_eventStatus()){c.getActor(1).setX(9)}',
        )
    )
    assert find_scene_creations(parse(source)) == {
        3: (Creation(type_id=47, x=3.0, y=234.0),)
    }


def test_a_call_in_a_branch_is_refused() -> None:
    source = bundle(
        scene(
            "Hs",
            3,
            'if("On"==p._customBlock_eventStatus())'
            "{c.createRecycledActor(c.getActorType(47),3,234,2)}",
        )
    )
    assert find_scene_creations(parse(source)) == {}


def test_the_left_of_an_and_runs_and_the_right_does_not() -> None:
    left = bundle(scene("Hs", 3, "c.getActor(11).disableActorDrawing()&&x"))
    right = bundle(scene("Hs", 4, "x&&c.getActor(11).disableActorDrawing()"))
    assert arranged(left)[3][11].drawn is False
    assert arranged(right)[4][11].drawn is True


def test_a_created_actor_carries_the_settings_pushed_for_it() -> None:
    # A portal reads `[portalID, flip, killsLeft]` out of the list, and the
    # list is emptied between one actor and the next.
    source = bundle(
        scene(
            "Hs",
            3,
            "a.engine.gameAttributes.h.dummyActor=i,"
            'c.getGameAttribute("dummyActor").push(-1),'
            'c.getGameAttribute("dummyActor").push(0),'
            "c.createRecycledActor(c.getActorType(47),3,234,2),"
            "a.engine.gameAttributes.h.dummyActor=i,"
            'c.getGameAttribute("dummyActor").push(0),'
            'c.getGameAttribute("dummyActor").push(1),'
            "c.createRecycledActor(c.getActorType(47),800,131,1)",
        )
    )
    assert find_scene_creations(parse(source)) == {
        3: (
            Creation(type_id=47, x=3.0, y=234.0, parameters=(-1.0, 0.0)),
            Creation(type_id=47, x=800.0, y=131.0, parameters=(0.0, 1.0)),
        )
    }


def test_a_size_guarded_by_the_instance_is_not_the_type_s() -> None:
    # `1 == this._FlipPortal` holds only for the portals a map asks to flip, so
    # reading it as the type's own turned every portal in the game back to front.
    source = bundle(
        actor_behaviour("Qa", 47, "1==this._FlipPortal&&this.actor.growTo(-1,1,.01)")
    )
    assert find_actor_growth(parse(source)) == {}


def test_a_size_guarded_against_one_name_is_the_type_s() -> None:
    # `"Secretkeeper" != this._NPCname` holds for every NPC but one.
    source = bundle(
        actor_behaviour(
            "Vl", 83, '"Secretkeeper"!=this._NPCname&&this.actor.growTo(2,2,.01)'
        )
    )
    assert find_actor_growth(parse(source)) == {83: (2.0, 2.0)}


def test_a_created_actor_shows_the_picture_the_scene_names() -> None:
    # `GrasslandaTown` writes "Smile" into the attribute and then makes a
    # `Scenery3`; drawing that one as its sprite's default put a campfire on a
    # map that has none.
    source = bundle(
        scene(
            "Hs",
            3,
            'a.engine.gameAttributes.h.DummyText3="Smile",'
            "c.createRecycledActor(c.getActorType(672),188,71,1)",
        )
    )
    assert find_scene_creations(parse(source))[3][0].animation == "Smile"


def test_the_picture_names_one_actor_and_not_the_next() -> None:
    # The attribute is not cleared by the game -- the new actor reads it as it
    # starts -- so a type that does not read it would inherit whatever the last
    # one was told.
    source = bundle(
        scene(
            "Hs",
            3,
            'a.engine.gameAttributes.h.DummyText3="Smile",'
            "c.createRecycledActor(c.getActorType(672),188,71,1),"
            "c.createRecycledActor(c.getActorType(47),3,234,2)",
        )
    )
    made = find_scene_creations(parse(source))[3]
    assert [one.animation for one in made] == ["Smile", ""]


def test_a_portal_takes_its_colour_from_its_map_and_its_own_id() -> None:
    # `GrasslandaTown` is map 0 and its portal 0 is orange where its others are
    # green, so drawing them all as the sprite's default paints one wrongly.
    source = bundle(
        actor_behaviour(
            "Qa",
            47,
            "50>a.engine.getGameAttribute('CurrentMap')?"
            "0==a.engine.getGameAttribute('CurrentMap')&&0==this._PortalID?"
            'this.actor.setAnimation("orange"):this.actor.setAnimation("green"):'
            "100>a.engine.getGameAttribute('CurrentMap')?"
            'this.actor.setAnimation("blue"):this.actor.setAnimation("red")',
        )
    )
    found = find_portal_pictures(parse(source), maps=120)
    assert found[(0, 0)] == "orange"
    assert found[(0, 1)] == "green"
    assert found[(20, 0)] == "green"
    assert found[(60, 0)] == "blue"
    assert found[(110, 0)] == "red"
