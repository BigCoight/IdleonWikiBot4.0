"""The calls a map's ``init`` makes that are neither a position nor a size.

Three of them: a hue filter, a depth measured from another actor, and taking
back a hiding. Each is read here rather than in the renderer, so what the map
says and what a picture does with it stay separable.
"""

from __future__ import annotations

from test_scene_code import bundle, scene

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.scene_code.arrangement import (
    Arrangement,
    find_scene_arrangement,
)


def arranged(statements: str, identifier: int = 3) -> dict[int, Arrangement]:
    """What one scene's ``init`` says about each of its actors."""
    found = find_scene_arrangement(parse(bundle(scene("Hs", identifier, statements))))
    return dict(found.get(identifier, {}))


class TestATintIsRead:
    def test_a_hue_filter_is_read_as_its_degrees(self) -> None:
        one = arranged("c.getActor(6).setFilter([c.createHueFilter(200)])")[6]
        assert one.hue == 200.0

    def test_a_filter_of_another_kind_is_refused_rather_than_read_as_a_hue(self) -> None:
        # Recording a brightness filter as a rotation of nothing would draw the
        # actor in a colour nothing asked for, which is worse than not tinting
        # it: a wrong colour reads as the game's.
        assert arranged("c.getActor(3).setFilter([c.createBrightnessFilter(25)])") == {}

    def test_a_filter_outside_init_is_animation_and_is_not_read(self) -> None:
        source = (
            'Hs.__name__="scripts.SceneEvents_3",'
            "Hs.prototype=E(ea.prototype,{_event_Drawing:function(){"
            "c.getActor(6).setFilter([c.createHueFilter(200)])}});"
        )
        assert find_scene_arrangement(parse(source.encode())) == {}


class TestADepthMeasuredFromAnotherActor:
    def test_a_depth_one_more_than_another_actor_is_read_as_that_actor(self) -> None:
        one = arranged("c.getActor(7).setZIndex(c.getActor(6).getZIndex()+1)")[7]
        assert one.beside == (6, 1)

    def test_a_step_the_other_way_keeps_its_sign(self) -> None:
        # `- 1` is behind and `+ 1` is in front, and a reader that took the
        # absolute value would put an actor on the wrong side of its neighbour
        # while looking like it had honoured the call.
        one = arranged("c.getActor(3).setZIndex(c.getActor(5).getZIndex()-1)")[3]
        assert one.beside == (5, -1)

    def test_a_depth_measured_from_the_player_is_refused(self) -> None:
        # `OriginPixelActor[0]` is the player, who is not in the map file and
        # not in a picture of one. Five calls in the game are this shape.
        assert (
            arranged(
                "c.getActor(2).setZIndex("
                'a.engine.getGameAttribute("OriginPixelActor")[0].getZIndex()+1)'
            )
            == {}
        )

    def test_no_call_in_the_game_gives_a_number_so_a_number_is_not_read(self) -> None:
        # Kept as a statement about the game rather than about this code: if a
        # patch ever writes `setZIndex(4)`, this test is what says so.
        assert arranged("c.getActor(2).setZIndex(4)") == {}


class TestHidingCanBeTakenBack:
    def test_an_init_that_hides_and_shows_again_draws_the_actor(self) -> None:
        one = arranged(
            "c.getActor(5).disableActorDrawing(),c.getActor(5).enableActorDrawing()"
        )[5]
        assert (one.drawn, one.removed) == (True, "")

    def test_the_order_of_the_two_calls_decides_it(self) -> None:
        # The later call wins, exactly as it would when the handler runs. One
        # actor in the game is hidden and shown; none is shown and hidden, and
        # reading either as a flag rather than in order would settle neither.
        one = arranged(
            "c.getActor(5).enableActorDrawing(),c.getActor(5).disableActorDrawing()"
        )[5]
        assert (one.drawn, one.removed) == (False, "disableActorDrawing")

    def test_a_conditional_show_takes_nothing_back(self) -> None:
        # The hiding was kept as a candidate rather than applied, so there is
        # nothing to take back and the actor was being drawn anyway. Three
        # actors of `vSpiritaTown` are the two arms of one question written
        # this way.
        one = arranged(
            "0==q._customBlock_Ninja(\"EmporiumBonus\",1,0)&&"
            "c.getActor(13).disableActorDrawing(),"
            "1==q._customBlock_Ninja(\"EmporiumBonus\",1,0)&&"
            "c.getActor(13).enableActorDrawing()"
        )[13]
        assert (one.drawn, one.removed, one.removed_maybe) == (
            True,
            "",
            "disableActorDrawing",
        )
