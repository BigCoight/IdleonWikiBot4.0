"""Giving the NPCs their art: which sprite, which file, and what to call it."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest
from conftest import NOT_EXTRACTED
from PIL import Image

from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.mbs_resources import Animation, Sprite
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.sprites.animate import SCALE, framed
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.store import npcs
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.paths import SECTIONS_ROOT

#: Where ``NpcRepo`` gets its rows. Named here because this is the one test that
#: joins the pictures to them.
DIALOGUE = ("scripts.DialogueDefinitions", "scripts.DialogueDefinitions2")

#: The build the picture-against-rows check reads, **on both of its sides**.
#:
#: One name in one place, because the two sides have to be the same build and
#: nothing else here can enforce it. The sheet used to come from whichever
#: capture was newest while the rows were pinned, so every NPC added since that
#: pin looked like a picture naming a row the game has not got -- which is the
#: defect this test exists to catch, arriving from inside it. It passed only
#: while the pinned build happened to be the newest one.
#:
#: Moving it forward is a deliberate edit of this line with the assertion
#: re-checked against the build it now names, and a checkout that has not
#: extracted that build skips rather than fails.
BUILD = "1.21"


def animation(identifier: int, name: str, frames: int = 4) -> Animation:
    return Animation(
        id=identifier,
        name=name,
        frames=frames,
        across=2,
        down=2,
        width=10,
        height=10,
        durations=tuple([100] * frames),
        loop=True,
        origin_x=0,
        origin_y=0,
    )


def test_an_id_the_sprite_has_not_got_is_reported_rather_than_closed_over() -> None:
    # The gaps are the evidence that a filename carries an animation's id and
    # not its place in the list. Silently renumbering them is what would put
    # every NPC after the first gap on the picture of the one before it.
    sprite = Sprite(
        id=84,
        name="NPCs",
        default_animation=0,
        animations=(animation(0, "TP_Pete"), animation(2, "Dazey"), animation(5, "Bort")),
    )
    assert npcs._absent(sprite) == (1, 3, 4)


def test_a_sprite_with_no_animations_has_no_gaps() -> None:
    assert npcs._absent(Sprite(id=1, name="x", default_animation=0, animations=())) == ()


def test_an_npc_is_filed_under_the_name_its_repository_keys_rows_by() -> None:
    # The animation is called `TP_Pete` and the row is called `TP Pete`. Writing
    # the underscored form would leave the picture and the row joinable only by
    # code that knows to substitute, which is a join nobody reading the export
    # can make.
    assert npcs._name(animation(0, "TP_Pete")) == "TP Pete"


def test_a_short_duration_list_is_filled_rather_than_leaving_frames_untimed() -> None:
    one = Animation(
        id=0,
        name="x",
        frames=3,
        across=3,
        down=1,
        width=1,
        height=1,
        durations=(50,),
        loop=True,
        origin_x=0,
        origin_y=0,
    )
    assert npcs._durations(one) == [50, npcs.DEFAULT_DURATION, npcs.DEFAULT_DURATION]


def test_an_npcs_animation_is_written_at_the_scale_the_monsters_are(
    tmp_path: Path,
) -> None:
    # The NPCs are cut by their own code and never reach `animate.write`, so a
    # scale applied only there would leave one command writing two sizes into
    # one `images/` tree, with nothing saying which folder was the exception.
    drawn = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
    for x in range(2, 8):
        for y in range(2, 8):
            drawn.putpixel((x, y), (10, 200, 10, 255))
    buffer = io.BytesIO()
    drawn.save(buffer, format="PNG")

    sprite = Sprite(id=84, name="NPCs", default_animation=0, animations=())
    one = animation(0, "TP_Pete")
    result = npcs.NpcExport(root=tmp_path, sprite="NPCs", absent=())
    npcs._write_one(sprite, one, lambda _: buffer.getvalue(), result)

    cut = framed([drawn.crop(box) for box in Grid(2, 2).boxes(drawn.size, one.frames)])
    with Image.open(tmp_path / "TP Pete.gif") as written:
        assert written.size == (cut[0].width * SCALE, cut[0].height * SCALE)


def test_an_animation_of_several_clips_is_divided_at_its_long_holds() -> None:
    # Nine frames standing and thirteen walking, twice over, each part closed by a hold.
    unit = [*[100] * 8, 10000, *[100] * 12, 10000]
    assert npcs.clips_of(unit * 2) == [range(0, 9), range(9, 22), range(22, 31), range(31, 44)]


@pytest.mark.parametrize("durations", [
    [100] * 9,
    [*[100] * 6, 10000, *[100] * 19],  # one pause in the middle of one animation
    [10000] * 12,  # a sheet of stills
])
def test_an_animation_that_is_one_clip_is_not_divided(durations: list[int]) -> None:
    assert npcs.clips_of(durations) == []


def test_a_clip_loops_without_its_closing_hold() -> None:
    assert npcs.clip_timing([100, 100, 100, 10000, 50, 50, 50, 10000], range(4, 8)) == [50, 50, 50, 50]


def test_each_clip_is_written_under_its_number(tmp_path: Path) -> None:
    cut = [Image.new("RGBA", (6, 4), (10, 20 * at, 10, 255)) for at in range(12)]
    one = Animation(id=0, name="Unit", frames=12, across=12, down=1, width=72, height=4,
                    durations=(100, 100, 100, 10000) * 3, loop=True, origin_x=0, origin_y=0)
    result = npcs.NpcExport(root=tmp_path)
    npcs.write_clips(one, cut, result)
    assert result.clips == ["Unit 0.gif", "Unit 1.gif", "Unit 2.gif"]
    assert sorted(written.name for written in tmp_path.iterdir()) == result.clips


def _units(clips: int) -> Sprite:
    """A sprite of one animation, ``KngUnit``, holding ``clips`` clips of four frames."""
    frames = clips * 4
    unit = Animation(id=0, name="KngUnit", frames=frames, across=frames, down=1, width=frames * 6, height=4,
                     durations=(100, 100, 100, 10000) * clips, loop=True, origin_x=0, origin_y=0)
    return Sprite(id=0, name="Scenery3", default_animation=0, animations=(unit,))


UNIT_TEXT = b"Worker Militia Trader Guard Surveyor Commander Knight Priest"


def test_the_royal_guardian_units_are_written_under_their_names(tmp_path: Path) -> None:
    sprite, result = _units(16), npcs.NpcExport(root=tmp_path)
    npcs.name_clips(sprite, "Scenery3", UNIT_TEXT, result)
    npcs.write_clips(sprite.animations[0], [Image.new("RGBA", (6, 4), (10, at, 10, 255)) for at in range(64)], result)
    assert result.clips[:2] == ["Worker Standing.gif", "Worker Walking.gif"]
    assert result.clips[5] == "Trader Walking.gif"
    assert len(result.clips) == 16 and not result.clips_refused


@pytest.mark.parametrize(("clips", "text"), [(18, UNIT_TEXT), (16, UNIT_TEXT.replace(b"Trader", b""))])
def test_clips_the_build_contradicts_keep_their_numbers(tmp_path: Path, clips: int, text: bytes) -> None:
    result = npcs.NpcExport(root=tmp_path)
    npcs.name_clips(_units(clips), "Scenery3", text, result)
    assert not result.clip_names
    assert "Clips left numbered: KngUnit" in result.render()


def test_the_npc_pictures_are_named_after_rows_the_game_has() -> None:
    # The claim this whole export rests on. The resource table calls the actor
    # type `NPCs` and names each animation after the NPC it draws; here those
    # names are checked against the dialogue tables, which know nothing about
    # pictures. A count matching would prove nothing -- decision 24 -- so this
    # matches on the names.
    rows: set[str] = set()
    for section in DIALOGUE:
        path = SECTIONS_ROOT / BUILD / f"{section}.json"
        if path.is_file():
            rows |= set(json.loads(path.read_text(encoding="utf-8")))
    if not rows:
        pytest.skip(NOT_EXTRACTED.format(label=BUILD))
    names = [one.name for one in _npc_sprite(BUILD).animations]
    unmatched = [one for one in names if one not in rows]
    # `questDisp` is the one animation on the sheet that is not an NPC.
    assert len(unmatched) <= 1, unmatched
    assert len(names) - len(unmatched) > 100


def _npc_sprite(label: str) -> Sprite:
    """One **named** build's NPC sheet, read out of its own archived pak.

    Named rather than "whichever capture is newest and still has a pak": a sheet
    from one build against another build's dialogue reports every NPC added
    between them as unmatched.

    The archive is committed, bundle and pak both, so a named build is here in
    any checkout including a fresh worktree -- which is why this half does not
    need the generated tree the other half does.

    Raises:
        Skipped: If the archive has no such capture, no pak for it, or a pak
            that does not match its bundle. Each is a checkout that cannot
            answer, not a claim that the export is wrong.
    """
    archive = Archive()
    entry = next((one for one in archive.entries() if one.label == label), None)
    if entry is None:
        pytest.skip(f"{label} is not in the archive")
    path = archive.pak_path(entry.sha256)
    if not path.is_file():
        pytest.skip(f"{label} has no archived pak to read the resource table out of")
    source = archive.read_bundle(entry.sha256)
    pak = Pak(data=path.read_bytes(), origin=entry.label)
    if not pak.matches(read_manifest(source)):
        pytest.skip(f"{label}'s archived pak does not match its bundle")
    return npcs.npc_sprite(source, pak)
