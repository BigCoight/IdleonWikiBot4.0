"""What changed on a map between two builds, said twice: in words and in a picture.

`MapLayoutRepo` already puts a map's own layout through the ordinary changelog,
so a patch that moves an actor reads as ``Actors -> NPCs 18 -> X: 273 -> 254``.
That is exact and it is hard to picture. **A map is a place, and the question a
reader has is what it looks like now** -- which a coordinate cannot answer and a
picture can.

So this draws each changed map twice, once out of each capture, and puts the two
beside a third pane marking every pixel that moved. The three answer different
questions and none of them replaces the others:

* **before and after** say what the place looks like, and a person reading them
  finds a shop that moved without being told where to look;
* **the difference** says exactly which pixels moved, including the ones nobody
  would find -- an actor sent one step back in the draw order changes a few
  hundred pixels along one edge and nothing else.

**Only maps whose row actually changed are drawn.** Rendering 161 pairs to show
that 158 of them are identical costs minutes and buries the three that are not.
The rows come from the same section the repository is built from, so a map is
drawn here exactly when the changelog has something to say about it.

**Both sides are drawn from their own capture.** The resource table, the bundle
and the packed art all come from the build being drawn, so nothing of the new
build leaks into the picture of the old one -- which is the failure that would
make every difference look smaller than it is.

The third pane is :mod:`diff.pictures`, unchanged: it plates both sides before
comparing, so a PNG encoder's choice of colour under a transparent pixel is not
reported as a change, and it refuses a pair whose sizes differ rather than
stretching one to fit. **A map that changed size is refused and said so**, which
is right -- every actor on it would land a pixel off and the whole picture would
light up.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.diff import pictures
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.tools.scenes.map_picture.loading import draw_maps

#: Where the page and its pictures go.
REPORT = paths.REPORTS_ROOT / "maps-changed.md"
PICTURES = paths.REPORTS_ROOT / "maps" / "changed"

#: The section both sides are read from, which is what `MapLayoutRepo` builds
#: on -- so a map is pictured here exactly when the changelog mentions it.
SECTION = "_maps.json"

#: How many changed actors a map lists before it stops naming them. A map
#: where a designer nudged forty things should say forty and show the first
#: few; the changelog beside this has every one of them.
SHOWN = 8

#: What each field is called in a sentence. A reader should not have to know
#: that `movedToFromCode` is where the map's own code puts the actor.
PLAINLY = {
    "x": "x",
    "y": "y",
    "layerId": "layer",
    "orderInLayer": "order in layer",
    "angle": "angle",
    "scaleX": "scale x",
    "scaleY": "scale y",
    "movedToFromCode": "the code moves it to",
    "grownFromCode": "the code sizes it",
    "frameFromCode": "the code stops it on frame",
    "orderFromCode": "the code puts it",
    "removedFromCode": "the code removes it with",
    "tintedFromCode": "the code turns its colours by, in degrees",
    "besideFromCode": "the code draws it beside actor",
    "maybeRemovedFromCode": "the code may remove it with",
    "spriteName": "sprite",
    "typeName": "type",
}


@dataclass
class Change:
    """One map that differs between two builds, and what was drawn for it."""

    name: str
    #: What differs, as a short line each: ``4 actors moved``.
    summary: list[str] = field(default_factory=list)
    before: Path | None = None
    after: Path | None = None
    difference: Path | None = None
    #: How many pixels moved, where the two could be compared.
    moved: int | None = None
    #: Why there is no third pane, where there is not.
    refused: str = ""


def maps_of(version: str) -> dict[str, dict[str, Any]]:
    """Every map of one build, by name, out of its extracted section.

    Raises:
        FileNotFoundError: If that build has no map section, naming it rather
            than coming back empty -- an absent build and a build with no maps
            are different answers and only one of them is interesting.
    """
    path = paths.SECTIONS_ROOT / version / SECTION
    if not generated_files.exists(path):
        raise FileNotFoundError(f"{version} has no {SECTION}; extract it first.")
    payload = json.loads(generated_files.read_bytes(path))
    return {str(one["name"]): one for one in payload.get("maps") or []}


def differences(old: dict[str, Any], new: dict[str, Any]) -> list[str]:
    """What changed between one map's two rows, in a line each.

    Counts rather than a list of every field: a map where a designer nudged
    eleven things should say eleven, and the changelog beside this says which.
    """
    said: list[str] = []
    for what in ("width", "height"):
        if old.get(what) != new.get(what):
            said.append(f"{what} {old.get(what)} -> {new.get(what)}")
    for what, label in (
        ("platformFromCode", "ground"),
        ("backgroundFromCode", "backdrop"),
    ):
        if old.get(what) != new.get(what):
            said.append(f"{label} {old.get(what)} -> {new.get(what)}")
    was = {one["name"]: one for one in old.get("actors") or []}
    now = {one["name"]: one for one in new.get("actors") or []}
    added, gone = sorted(set(now) - set(was)), sorted(set(was) - set(now))
    if added:
        said.append(f"{len(added)} actor(s) added: {', '.join(added[:4])}")
    if gone:
        said.append(f"{len(gone)} actor(s) gone: {', '.join(gone[:4])}")
    moved = sorted(one for one in set(was) & set(now) if was[one] != now[one])
    if moved:
        said.append(f"{len(moved)} actor(s) changed:")
        said += [f"  {_actor_line(one, was[one], now[one])}" for one in moved[:SHOWN]]
        if len(moved) > SHOWN:
            said.append(f"  and {len(moved) - SHOWN} more")
    made_was = len(old.get("createdFromCode") or [])
    made_now = len(new.get("createdFromCode") or [])
    if made_was != made_now:
        said.append(f"actors the code makes {made_was} -> {made_now}")
    for what in ("regions", "layers", "behaviours"):
        if len(old.get(what) or []) != len(new.get(what) or []):
            said.append(f"{what} {len(old.get(what) or [])} -> {len(new.get(what) or [])}")
    # Whatever is left, named rather than left as "something changed". A map
    # that differs only in its behaviour settings draws exactly the same
    # picture, and a reader looking at two identical pictures needs to be told
    # that is the answer rather than left to wonder what they are missing.
    if not said:
        rest = sorted(
            one
            for one in set(old) | set(new)
            if old.get(one) != new.get(one)
        )
        if rest:
            said.append(f"nothing that is drawn: {', '.join(rest)} differ")
    return said


def _picture(one: dict[str, Any]) -> str:
    """What an actor is drawn as -- the thing a reader recognises it by.

    ``NPCs 18`` says which instance and nothing about what it is. The map's own
    code names the picture, and between two builds that name is often what
    changed: on `GrasslandaTown` between 1.20a and 1.20d the chest became an
    event card and one NPC became another. A line that says only "NPCs 18
    changed" hides the most interesting thing about it.
    """
    named = one.get("animationFromCode") or []
    return str(named[0]) if named else ""


def _value(what: str, one: Any) -> str:
    """One field's value, short enough to sit in a line."""
    if isinstance(one, list):
        return ", ".join(f"{x:g}" if isinstance(x, float) else str(x) for x in one) or "-"
    if isinstance(one, float):
        return f"{one:g}"
    return "-" if one in (None, "") else str(one)


def _actor_line(name: str, was: dict[str, Any], now: dict[str, Any]) -> str:
    """One changed actor: what it is, and what moved about it."""
    before, after = _picture(was), _picture(now)
    if before and after and before != after:
        what = f"{name} ({before} -> {after})"
    elif after:
        what = f"{name} ({after})"
    else:
        what = name
    parts = []
    for key in sorted(set(was) | set(now)):
        if key in ("name", "animationFromCode") or was.get(key) == now.get(key):
            continue
        parts.append(
            f"{PLAINLY.get(key, key)} "
            f"{_value(key, was.get(key))} -> {_value(key, now.get(key))}"
        )
    return f"{what}: {'; '.join(parts)}" if parts else what


def changed(old: str, new: str) -> dict[str, list[str]]:
    """Every map whose row differs between two extracted builds."""
    return changed_rows(maps_of(old), maps_of(new))


def changed_rows(
    was: dict[str, dict[str, Any]], now: dict[str, dict[str, Any]]
) -> dict[str, list[str]]:
    """Every map whose row differs, and what differs about it.

    A map only one build has is left out on purpose: there is nothing to hold
    beside it, and the changelog already reports an added or removed map as
    exactly that.
    """
    found: dict[str, list[str]] = {}
    for name in sorted(set(was) & set(now)):
        if was[name] == now[name]:
            continue
        found[name] = differences(was[name], now[name]) or ["something changed"]
    return found


#: How the merged export names the repository the maps come out of. Matched by
#: its last segment, because the leading folders are where *this* project files
#: the model rather than anything the game says, and a repository that moves
#: folder between two builds has not changed a map.
MAPS_REPO = "MapLayoutRepo"


def maps_repo(data: dict[str, Any]) -> Any:
    """The map rows in a capture's merged export, whatever folder they are in."""
    for key, rows in data.items():
        if key.rpartition("/")[2] == MAPS_REPO:
            return rows
    return None


def from_export(rows: Any) -> dict[str, dict[str, Any]]:
    """`MapLayoutRepo` out of a capture's own export, by map name.

    The changelog reads a capture rather than an extracted build, and a capture
    keeps the merged export and not the sections. The two hold the same facts
    under the model's own field names, so they are put into one shape here and
    the comparison is written once.

    Returns:
        Empty where the capture holds no such repository, which is said by the
        caller rather than reported as a build with no maps.
    """
    listed = rows.values() if isinstance(rows, dict) else rows
    if not isinstance(listed, (list, type({}.values()))):
        return {}
    return {
        str(one["name"]): as_row(one)
        for one in listed
        if isinstance(one, dict) and one.get("name")
    }


def as_row(one: dict[str, Any]) -> dict[str, Any]:
    """One exported map in the shape the extracted section writes.

    Names only. The export's ``groundFromCode`` is the section's
    ``platformFromCode`` turned into a filename and its ``actors`` are keyed by
    name rather than listed, and neither difference is about the map -- so
    comparing an export against an export through this reads exactly as
    comparing two sections does.
    """
    return {
        "width": one.get("width"),
        "height": one.get("height"),
        "platformFromCode": one.get("groundFromCode"),
        "backgroundFromCode": one.get("backdropFromCode"),
        "actors": [_as_actor(two) for two in _listed(one.get("actors"))],
        "createdFromCode": _listed(one.get("createdFromCode")),
        "regions": _listed(one.get("regions")),
        "layers": _listed(one.get("layers")),
    }


def _listed(one: Any) -> list[Any]:
    """A field the export keys by name and the section lists, as a list."""
    if isinstance(one, dict):
        return list(one.values())
    return list(one) if isinstance(one, list) else []


def _as_actor(one: dict[str, Any]) -> dict[str, Any]:
    """One exported actor under the section's names for the same fields."""
    renamed = {"animations": "animationFromCode", "layer": "layerId"}
    return {renamed.get(key, key): value for key, value in one.items()}


def draw(
    archive: Archive,
    entry: VersionEntry,
    names: list[str],
    destination: Path,
    suffix: str,
) -> dict[str, Path]:
    """Draw each named map out of one capture, and say where each landed."""
    written: dict[str, Path] = {}
    for found, drawn in draw_maps(archive, entry, names):
        path = destination / f"{found.name}.{suffix}.png"
        drawn.picture.save(path)
        written[found.name] = path
    return written


def compare(before: Path, after: Path, into: Path) -> tuple[Path | None, int | None, str]:
    """The third pane, or the reason there is not one."""
    old, new = before.read_bytes(), after.read_bytes()
    try:
        counted = pictures.compare(old, new)
        drawn = pictures.render(old, new)
    except pictures.Unalignable as error:
        return None, None, str(error)
    except OSError as error:
        return None, None, f"one side could not be read: {error}"
    into.write_bytes(drawn)
    return into, counted.changed, ""


def draw_changed(
    archive: Archive,
    old_entry: VersionEntry,
    new_entry: VersionEntry,
    moved: dict[str, list[str]],
    names: list[str],
    pictures: Path,
) -> list[Change]:
    """Draw each named map out of both captures and compare the two.

    Each side is drawn from its own capture -- its own bundle, resource table
    and packed art -- so nothing of the new build reaches the picture of the old
    one, which is the failure that would make every difference look smaller than
    it is.
    """
    pictures.mkdir(parents=True, exist_ok=True)
    before = draw(archive, old_entry, names, pictures, "before")
    after = draw(archive, new_entry, names, pictures, "after")
    changes = []
    for name in names:
        one = Change(name=name, summary=moved.get(name, []))
        one.before, one.after = before.get(name), after.get(name)
        if one.before is not None and one.after is not None:
            into = pictures / f"{name}.moved.png"
            one.difference, one.moved, one.refused = compare(one.before, one.after, into)
        changes.append(one)
    return changes


def summary(
    moved: dict[str, list[str]], changes: list[Change], folder: str, total: int
) -> str:
    """What changed on every map, for a report that holds other comparisons too.

    Kept apart from :func:`page`, which is the whole document this command
    writes. Here the pictures are linked at ``folder`` rather than beside the
    file, and every map that changed is named even where only some were drawn --
    a report that quietly stops at a limit says less than one that says it
    stopped.
    """
    if not moved:
        return "No map changed between these two builds."
    drawn = {one.name: one for one in changes}
    lines = [f"{len(moved)} of {total} maps changed.", ""]
    for name in sorted(moved):
        lines += [f"### {name}", ""]
        lines += [
            f"  - {said.strip()}" if said.startswith("  ") else f"- {said}"
            for said in moved[name]
        ]
        lines.append("")
        one = drawn.get(name)
        if one is None:
            continue
        if one.moved is not None:
            lines += [f"{one.moved:,} pixels differ.", ""]
        if one.refused:
            lines += [f"**No difference pane**: {one.refused}", ""]
        for label, path in (
            ("before", one.before),
            ("after", one.after),
            ("what moved", one.difference),
        ):
            if path is not None:
                lines += [f"![{name} {label}]({folder}/{path.name})", ""]
    return "\n".join(lines)


def page(old: str, new: str, changes: list[Change]) -> str:
    """The whole page: what moved on every map that moved."""
    lines = [
        f"# Maps, {old} against {new}",
        "",
        "Written by `core.tools.scenes.map_diff`; do not hand-edit. Each map "
        "below is drawn twice, once out of each build's own capture, and the "
        "third picture marks every pixel that differs.",
        "",
        "A map is here when its row in the section `MapLayoutRepo` is built "
        "from changed, so this and the changelog always agree about which maps "
        "moved.",
        "",
        f"**{len(changes)} map(s) changed.**",
        "",
    ]
    if not changes:
        return "\n".join([*lines[:-2], "**No map changed between these two builds.**", ""])
    for one in changes:
        lines += [f"## {one.name}", ""]
        # A line the summary indented is a detail of the line above it, so
        # it stays indented here rather than flattening into the list.
        lines += [
            f"  - {said.strip()}" if said.startswith("  ") else f"- {said}"
            for said in one.summary
        ]
        lines.append("")
        if one.moved is not None:
            lines.append(f"{one.moved:,} pixels differ.")
            lines.append("")
        if one.refused:
            lines += [
                f"**No difference pane**: {one.refused}",
                "",
                "A pair that is not the same size is refused rather than "
                "stretched -- every actor would land a pixel off and the whole "
                "picture would read as changed.",
                "",
            ]
        for label, path in (
            (f"before ({old})", one.before),
            (f"after ({new})", one.after),
            ("what moved", one.difference),
        ):
            if path is not None:
                lines.append(f"**{label}**")
                lines.append("")
                lines.append(f"![{one.name} {label}]({path.parent.name}/{path.name})")
                lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("--out", type=Path, default=REPORT)
    parser.add_argument("--pictures", type=Path, default=PICTURES)
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Draw at most this many maps. 0 draws every one that changed.",
    )
    arguments = parser.parse_args(argv)

    moved = changed(arguments.old, arguments.new)
    if not moved:
        print(f"No map changed between {arguments.old} and {arguments.new}.")
        arguments.out.parent.mkdir(parents=True, exist_ok=True)
        arguments.out.write_text(page(arguments.old, arguments.new, []), encoding="utf-8")
        return 0
    names = sorted(moved)
    if arguments.limit:
        names = names[: arguments.limit]
    print(f"{len(moved)} map(s) changed; drawing {len(names)}")

    archive = Archive()
    entries = {one.label: one for one in archive.entries()}
    for label in (arguments.old, arguments.new):
        if label not in entries:
            raise SystemExit(f"No archived capture called {label!r}.")
    changes = draw_changed(
        archive,
        entries[arguments.old],
        entries[arguments.new],
        moved,
        names,
        arguments.pictures,
    )
    for one in changes:
        pixels = f" -- {one.moved:,} pixels" if one.moved is not None else ""
        print(f"  {one.name}:{pixels}")
        for said in one.summary:
            print(f"    {said.strip()}")
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(
        page(arguments.old, arguments.new, changes), encoding="utf-8"
    )
    print(f"-> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
