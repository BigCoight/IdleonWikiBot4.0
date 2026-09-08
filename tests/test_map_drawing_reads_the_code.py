"""What the renderer does with the three calls it newly reads.

The reading is pinned in ``test_scene_arrangement_reads_more``; this is what a
picture makes of it -- the order actors are drawn in, and the colours they are
drawn in.
"""

from __future__ import annotations

from PIL import Image

from idleonwikibot.core.extract.maps import Actor, Map
from idleonwikibot.core.extract.scene_code import Arrangement
from idleonwikibot.core.tools.scenes.map_picture import _on_layer, _turned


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
