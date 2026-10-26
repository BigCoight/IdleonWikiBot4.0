"""What the renderer does with the three calls it newly reads.

The reading is pinned in ``test_scene_arrangement_reads_more``; this is what a
picture makes of it -- the order actors are drawn in, and the colours they are
drawn in.
"""

from __future__ import annotations

from PIL import Image

from idleonwikibot.core.extract.evaluate_values import js_round
from idleonwikibot.core.extract.maps import Actor, Map
from idleonwikibot.core.extract.scene_code.arrangement import Arrangement
from idleonwikibot.core.tools.scenes.map_picture.backdrops import (
    _middle_camera,
    _slid,
)
from idleonwikibot.core.tools.scenes.map_picture.paste import _turned
from idleonwikibot.core.tools.scenes.map_picture.render import _on_layer


def actor(instance: int, order: int, layer: int = 4, **fields: object) -> Actor:
    """One placed actor, with only what the ordering looks at set."""
    return Actor(
        type_id=1,
        instance_id=instance,
        name=f"Scenery {instance}",
        x=0,
        y=0,
        layer_id=layer,
        order_in_layer=order,
        angle=0.0,
        scale_x=1.0,
        scale_y=1.0,
        group_id=0,
        customized=False,
        **fields,  # type: ignore[arg-type]
    )


def drawn(actors: list[Actor], layer: int = 4) -> list[int]:
    """The instances of one layer, in the order they would be pasted."""
    found = Map(
        id=3,
        name="GrasslandaTown",
        width=960,
        height=544,
        tile_width=32,
        tile_height=32,
        extended_x=0,
        extended_y=0,
        extended_width=0,
        extended_height=0,
        gravity_x=0.0,
        gravity_y=0.0,
        type="standard",
        format="4.0.1",
        backdrop=None,
        platform=None,
        layers=(),
        actors=tuple(actors),
        regions=(),
        behaviours=(),
        unmodelled=(),
    )
    return [one.instance_id for one in _on_layer(found, layer)]


class TestADepthMeasuredFromAnotherActor:
    def test_an_actor_is_drawn_immediately_in_front_of_the_one_it_names(self) -> None:
        actors = [
            actor(1, 0),
            actor(5, 1),
            actor(6, 2),
            actor(7, 3, arrangement=Arrangement(beside=(1, 1))),
        ]
        assert drawn(actors) == [1, 7, 5, 6]

    def test_a_step_behind_puts_it_the_other_side(self) -> None:
        actors = [
            actor(1, 0),
            actor(5, 1),
            actor(7, 2, arrangement=Arrangement(beside=(5, -1))),
        ]
        assert drawn(actors) == [1, 7, 5]

    def test_an_actor_whose_neighbour_is_on_another_layer_does_not_move(self) -> None:
        # A layer is drawn whole, so moving one actor between two would put it
        # in front of or behind everything on both -- which is a bigger claim
        # than the call makes.
        actors = [
            actor(1, 0, layer=5),
            actor(5, 0),
            actor(7, 1, arrangement=Arrangement(beside=(1, 1))),
        ]
        assert drawn(actors) == [5, 7]

    def test_an_actor_that_names_itself_is_left_where_it_is(self) -> None:
        actors = [actor(5, 0), actor(7, 1, arrangement=Arrangement(beside=(7, 1)))]
        assert drawn(actors) == [5, 7]

    def test_the_file_s_own_order_stands_where_nothing_says_otherwise(self) -> None:
        assert drawn([actor(9, 2), actor(4, 0), actor(6, 1)]) == [4, 6, 9]


class TestATintIsDrawn:
    def test_the_colours_turn_and_the_transparency_does_not(self) -> None:
        # A hue rotation leaves what is transparent transparent. Taking the
        # alpha through `HSV` and back would flatten every soft edge the sprite
        # has into a hard one.
        frame = Image.new("RGBA", (2, 2), (255, 0, 0, 90))
        turned = _turned(frame, 120)
        assert turned.getchannel("A").getpixel((0, 0)) == 90
        pixel = turned.getpixel((0, 0))
        assert isinstance(pixel, tuple)
        red, green, blue = pixel[0], pixel[1], pixel[2]
        assert red < green and blue < green

    def test_turning_a_full_circle_comes_back_to_within_a_few_levels(self) -> None:
        # Not exactly: the hue circle is 256 steps of eight-bit colour, so the
        # round trip through it loses a level or two. Pinned as a bound rather
        # than as equality, because a rotation that came back somewhere else
        # entirely is the failure worth catching and this one is arithmetic.
        frame = Image.new("RGBA", (2, 2), (200, 40, 90, 255))
        came_back = _turned(frame, 360).getpixel((0, 0))
        assert isinstance(came_back, tuple)
        assert all(
            abs(one - two) <= 4
            for one, two in zip(came_back, (200, 40, 90, 255), strict=True)
        )

    def test_a_grey_pixel_has_no_hue_to_turn(self) -> None:
        frame = Image.new("RGBA", (2, 2), (128, 128, 128, 255))
        assert _turned(frame, 200).getpixel((0, 0)) == (128, 128, 128, 255)


class TestTheParallaxSky:
    """Where the picture `StaticBG` hangs goes on a still of a whole map.

    The behaviour's own arithmetic::

        970 < sceneWidth  && setX(round(screenX - screenX/(sceneWidth-960)*240))
        550 < sceneHeight && setY(round(screenY + _YinitialBG
                                        - screenY/(sceneHeight-540)*135))
    """

    def test_a_map_no_wider_than_the_threshold_leaves_the_sky_where_it_is(self) -> None:
        # 970 is the behaviour's own number and the map is 960: it never
        # scrolls, so the sky stays at the position the map put it.
        one = actor(1, 0, arrangement=Arrangement(x=12.0, y=-150.0))
        assert _slid(_middle_camera(960, 544), 960, 544, one) == (12, -150)

    def test_a_wide_map_slides_the_sky_by_its_own_share_of_240(self) -> None:
        # 1600 wide: the camera runs 0 to 640 and the sky travels 240 across
        # that, so at the middle camera of 320 it has moved 120 and sits at
        # 320 - 120.
        one = actor(1, 0, arrangement=Arrangement(x=0.0, y=-240.0))
        assert _slid((320, 0), 1600, 544, one)[0] == 200

    def test_a_tall_map_slides_it_down_by_its_own_share_of_135(self) -> None:
        # 1024 tall: the camera runs 0 to 484 and the sky travels 135, so at
        # the middle camera of 242 it has moved 242 * 135 / 484 = 67.5 and
        # sits that far below where the map put it.
        one = actor(1, 0, arrangement=Arrangement(x=0.0, y=-15.0))
        assert _slid((0, 242), 2912, 1024, one)[1] == 242 - 15 - 68

    def test_a_half_pixel_rounds_the_way_the_game_rounds_it(self) -> None:
        # `Math.round` takes a half upwards and Python takes it to the nearest
        # even, so 66.5 is 67 to the game and 66 to `round`. Half a pixel on a
        # background, and free to get right.
        assert js_round(66.5) == 67
        assert js_round(67.5) == 68
        assert js_round(-66.5) == -66

    def test_the_camera_a_still_picture_chooses_is_the_middle_one(self) -> None:
        # A parallax layer has no place on a picture of a whole map: a spot is
        # in view from any camera in a 960-wide range and the sky moves across
        # that range, so the picture has to pick one camera. The page says
        # which, and this is what it says.
        assert _middle_camera(2912, 1024) == (976, 242)

    def test_a_map_smaller_than_the_view_has_the_camera_at_the_origin(self) -> None:
        assert _middle_camera(960, 544) == (0, 2)
        assert _middle_camera(600, 400) == (0, 0)
