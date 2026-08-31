"""Giving the NPCs their art: which sprite, which file, and what to call it."""

from __future__ import annotations

import json

import pytest

from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.mbs_resources import Animation, Sprite
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.store import npcs
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.paths import SECTIONS_ROOT

#: Where ``NpcRepo`` gets its rows. Named here because this is the one test that
#: joins the pictures to them.
DIALOGUE = ("scripts.DialogueDefinitions", "scripts.DialogueDefinitions2")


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


def test_the_npc_pictures_are_named_after_rows_the_game_has(
    newest_capture_label: str,
) -> None:
    # The claim this whole export rests on. The resource table calls the actor
    # type `NPCs` and names each animation after the NPC it draws; here those
    # names are checked against the dialogue tables, which know nothing about
    # pictures. A count matching would prove nothing -- decision 24 -- so this
    # matches on the names.
    rows: set[str] = set()
    for section in DIALOGUE:
        path = SECTIONS_ROOT / newest_capture_label / f"{section}.json"
        if path.is_file():
            rows |= set(json.loads(path.read_text(encoding="utf-8")))
    if not rows:
        pytest.skip(f"{newest_capture_label} has no dialogue sections extracted")
    names = [one.name for one in _npc_sprite().animations]
    unmatched = [one for one in names if one not in rows]
    # `questDisp` is the one animation on the sheet that is not an NPC.
    assert len(unmatched) <= 1, unmatched
    assert len(names) - len(unmatched) > 100


def _npc_sprite() -> Sprite:
    """The NPC sprite of the newest capture that still has its pak."""
    archive = Archive()
    for entry in reversed(archive.entries()):
        path = archive.pak_path(entry.sha256)
        if not path.is_file():
            continue
        source = archive.read_bundle(entry.sha256)
        pak = Pak(data=path.read_bytes(), origin=entry.label)
        if pak.matches(read_manifest(source)):
            return npcs.npc_sprite(source, pak)
    pytest.skip("no archived capture has a pak to read the resource table out of")
