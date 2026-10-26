"""The page beside the pictures: what each map's drawing took from the file, from the code, and what it left out."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.maps import Map
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.tools.scenes.map_picture.common import Drawn
from idleonwikibot.core.tools.scenes.map_picture.loading import _entry, draw_maps

#: Where the picture and the note beside it go.
REPORT = paths.REPORTS_ROOT / "maps.md"


PICTURES = paths.REPORTS_ROOT / "maps"


#: The maps drawn by default: one town per world. A town has more kinds of
#: thing on it than a corridor does, and being recognisable is the point --
#: these are what a person compares against the game to see whether the reading
#: is right.
DEFAULT_MAPS = (
    "GrasslandaTown",
    "zDesertaTown",
    "ySnowaTown",
    "xSpaceaaTown",
    "wLavaaTown",
    "vSpiritaTown",
    "uAquaaTown",
)


def page(drawings: list[tuple[Map, Drawn, Path]], version: str) -> str:
    """The whole page: what every drawing shares, then one section each."""
    lines = [
        "# Maps, drawn from their own files",
        "",
        f"**{version}**, written by `core.tools.scenes.map_picture`; do not "
        "hand-edit. Each picture is built from the map file, except for two "
        "things it does not state: the ground, and which animation each thing "
        "is drawn as. Both come from the map's own compiled behaviour, and "
        "every section says how far that reached.",
        "",
        "| Map | Ground | Actors | Named by its code | On a default | Regions |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for found, drawn, _picture in drawings:
        lines.append(
            f"| `{found.name}` | `{drawn.terrain or '--'}` | {len(found.actors)} | "
            f"{drawn.settled} | {drawn.from_default} | {drawn.regions} |"
        )
    lines.append("")
    for found, drawn, picture in drawings:
        lines += note(found, drawn, picture)
    return "\n".join(lines)


def note(found: Map, drawn: Drawn, picture: Path) -> list[str]:
    """One map's section: the picture, then what is in it and what is not."""
    return [
        "---",
        "",
        f"## {found.name}",
        "",
        f"`scene-{found.id}.mbs`, {found.width} by {found.height}.",
        "",
        f"![{found.name}]({picture.parent.name}/{picture.name})",
        "",
        *_placed(found, drawn),
        *_backdrop(drawn),
        *_arranged(drawn),
        *_asked_about(drawn),
        *_removed(drawn),
        *_pictures(drawn),
        *_left_out(drawn),
    ]


def _placed(found: Map, drawn: Drawn) -> list[str]:
    """What the file itself places: actors, layers, regions and the backdrop colour."""
    return [
        "### Placed from the file",
        "",
        f"- **{drawn.actors} of {len(found.actors)} actors**, each at the `x` and "
        "`y` its record states, at its own scale and angle.",
        f"- **{len(found.layers)} layers**, drawn back to front by the `order` "
        f"each one states; {drawn.backgrounds} of them draw a background picture.",
        f"- **{drawn.regions} of {len(found.regions)} regions**, outlined where "
        "their points put them.",
        "- the colour behind everything, from the map's own backdrop.",
        "",
    ]


def _backdrop(drawn: Drawn) -> list[str]:
    """The ground and the sky the map's code names, and the camera the sky is drawn for."""
    return [
        "### From the game's code: the ground",
        "",
        (
            f"`{drawn.terrain}`, which is what the map's own behaviour names it. "
            "The map file says nothing about the ground at all."
            if drawn.terrain
            else "**Nothing.** This map's code names no terrain picture, so it "
            "is drawn without one rather than with a guessed one."
        ),
        "",
        "### From the game's code: the sky, and which camera it is",
        "",
        (
            f"`{drawn.sky}`, hung on this map's `StaticBG`. It is a **parallax "
            f"layer**: it slides as the player walks, and its slide is exactly "
            f"its slack over the 960 by 540 view, so the game covers every "
            f"camera position with it and never shows two copies. A picture of "
            f"a whole map has to pick one camera -- what is behind a given spot "
            f"depends on where the player stands -- and this is drawn for the "
            f"camera at **({drawn.camera[0]}, {drawn.camera[1]})**, a player in "
            f"the middle of the map. The rest of the width is the map's own "
            f"backdrop colour rather than a repeat of the picture."
            if drawn.sky and drawn.camera is not None
            else "**Nothing.** This map's code hangs no parallax picture, so "
            "what the file's own layers draw is all there is."
        ),
        "",
    ]


def _arranged(drawn: Drawn) -> list[str]:
    """What the map's `init` does to the actors its file placed."""
    lines = [
        "### Not from the file: how the map arranges itself",
        "",
        "`setAnimation` is one of twelve calls a map's `init` makes on an actor "
        "its file placed. The others move it, resize it, stop it on a frame, "
        "turn its colours, take it out of the picture, or change where it sits "
        "in the draw order -- and a picture built from the file alone gets every "
        "one of them wrong. Only `init` is followed: the same calls elsewhere "
        "run while the game is played and are animation rather than layout.",
        "",
        "| | |",
        "| --- | ---: |",
        f"| actors the map's `init` rearranges | {len(drawn.arranged)} |",
        f"| actors it takes out of the picture | {len(drawn.removed)} |",
        f"| actors it stops on a chosen frame | {len(drawn.on_frame)} |",
        "",
    ]
    if drawn.arranged:
        lines += [
            "| Actor | What its `init` does |",
            "| --- | --- |",
            *[f"| `{name}` | {what} |" for name, what in sorted(drawn.arranged.items())],
            "",
        ]
    return lines


def _asked_about(drawn: Drawn) -> list[str]:
    """The actors the map hides for some players, and how the save answered."""
    lines = [
        "### What this map asks about the player",
        "",
        (
            "Every actor below is one the map takes out for some players and "
            "not others. **51 of the 54 actors a map hides, it hides "
            "conditionally**, so a picture drawn without answering these shows "
            "what a map holds rather than what anybody sees."
        ),
        "",
    ]
    if not drawn.gated:
        return [*lines, "Nothing on this map depends on the player.", ""]
    return [
        *lines,
        (
            f"Answered from `{drawn.player}`."
            if drawn.player
            else "**No save was read**, so every one of these is drawn."
        ),
        "",
        "| Actor | What is asked, and the answer |",
        "| --- | --- |",
        *[f"| `{name}` | {said} |" for name, said in sorted(drawn.gated.items())],
        "",
    ]


def _removed(drawn: Drawn) -> list[str]:
    """The actors the map's own code hides or recycles as it loads."""
    lines = ["### Taken out by the map's own code", ""]
    if not drawn.removed:
        return [*lines, "Nothing. Every actor the file lists survives its `init`."]
    return [
        *lines,
        "These are in the map file and a player never sees them: the map "
        "hides or recycles them as it loads. They are absent from the "
        "picture **on purpose**, which is a different thing from an actor "
        "this could not draw.",
        "",
        "| Actor | Which call |",
        "| --- | --- |",
        *[f"| `{name}` | `{why}` |" for name, why in sorted(drawn.removed.items())],
    ]


def _pictures(drawn: Drawn) -> list[str]:
    """Which picture each actor is drawn as, and where the map's code named none."""
    lines = [
        "",
        "### Not from the file: which picture each actor shows",
        "",
        "An actor instance names an actor type and nothing else. The picture "
        "comes from the map's own compiled behaviour -- "
        "`c.getActor(7).setAnimation(\"Furnace\")` -- which is a different "
        "source and is counted as one.",
        "",
        "| | |",
        "| --- | ---: |",
        f"| named outright by the map's code | {drawn.settled} |",
        f"| named twice, because the call is conditional | "
        f"{len(drawn.conditional)} |",
        f"| nothing names one, so the sprite's default is drawn | "
        f"{drawn.from_default - len(drawn.unmatched)} |",
        f"| named something this actor's sprite has not got | "
        f"{len(drawn.unmatched)} |",
        "",
    ]
    if drawn.unmatched:
        lines += [
            "A scene can call `getActor(n)` on an actor it makes while it runs "
            "rather than one the map file placed, so a name can arrive for "
            "something else. These are drawn as their default instead:",
            "",
            *[
                f"- `{name}` -- named {' or '.join(f'`{one}`' for one in names)}, "
                "which its sprite has not got"
                for name, names in sorted(drawn.unmatched.items())
            ],
            "",
        ]
    if drawn.conditional:
        lines += [
            "The conditional ones are drawn as the first candidate and the "
            "other is listed. Which it is depends on the state of the game:",
            "",
            *[
                f"- `{name}` -- {' or '.join(f'`{one}`' for one in names)}"
                for name, names in sorted(drawn.conditional.items())
            ],
            "",
        ]
    lines += ["| Actor | Drawn as |", "| --- | --- |"]
    lines += [f"| `{name}` | `{animation}` |" for name, animation in drawn.drawn_as.items()]
    return lines


def _left_out(drawn: Drawn) -> list[str]:
    """The actors the file lists that the picture could not draw, with why."""
    lines = ["", "### Left out", ""]
    if not drawn.missing:
        lines.append("Nothing. Every actor the file lists is in the picture.")
    else:
        lines += ["| Actor | Why |", "| --- | --- |"]
        lines += [f"| `{name}` | {why} |" for name, why in sorted(drawn.missing.items())]
    lines.append("")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=sys.modules[str(__package__)].__doc__)
    parser.add_argument("--version", default="")
    parser.add_argument(
        "--map",
        default=",".join(DEFAULT_MAPS),
        help="Comma-separated map names. Defaults to one town per world.",
    )
    parser.add_argument("--out", type=Path, default=REPORT)
    parser.add_argument("--pictures", type=Path, default=PICTURES)
    parser.add_argument(
        "--save",
        type=Path,
        default=None,
        help=(
            "A save to settle what this player sees. Without one every actor a map hides conditionally is drawn, and the page says so."
        ),
    )
    arguments = parser.parse_args(argv)

    archive = Archive()
    entry = _entry(archive, arguments.version)
    wanted = [one.strip() for one in arguments.map.split(",") if one.strip()]
    drawings = []
    arguments.pictures.mkdir(parents=True, exist_ok=True)
    for found, drawn in draw_maps(archive, entry, wanted, arguments.save):
        drawn.player = _whose(arguments.save)
        picture = arguments.pictures / f"{found.name}.png"
        drawn.picture.save(picture)
        drawings.append((found, drawn, picture))
        print(
            f"{found.name}: {drawn.actors} of {len(found.actors)} actors drawn, "
            f"{drawn.settled} named by the map's code, {drawn.from_default} on "
            f"their sprite's default -> {picture}"
        )
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(page(drawings, entry.label), encoding="utf-8")
    print(f"-> {arguments.out}")
    return 0


def _whose(save: Path | None) -> str:
    """What to call the account a picture was drawn for."""
    return save.name if save is not None else ""
