"""Which files to upload, where each comes from, and which are held back.

The plan behind ``wiki-files``. A file reaches the plan three ways: named with
its asset, named alone and matched to an asset by its name, or found as a red
file link on pages the run names. Each is then judged against the live wiki and
the embargoes, and nothing here sends anything. :meth:`Wiki.upload` refuses a
duplicate or an unasked overwrite again, at the moment it uploads.

**An asset is found through the images export**, ``exported/<v>/images/``,
whose ``_index.json`` maps each internal asset path to the file written for it.
The ``images`` command writes it; a run without it has nothing to read.

**A name matches an asset only when exactly one asset carries it**, as its
exported file name (``Caviar.png``) or its internal one (``SailProg3.png``).
Two assets under one name, or none, is reported and never guessed at.
"""

from __future__ import annotations

import fnmatch
import hashlib
import io
import json
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any, Protocol

from PIL import Image

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.files_client import bare_file
from idleonwikibot.repos._core.overrides import load

#: The namespace embargo pages live in (the project namespace, `IdleOn:`).
PROJECT_NAMESPACE = 4

#: The page every embargo is a subpage of.
EMBARGOES = "IdleOn:Embargoes"

#: Where the images export writes each scenery animation (``<folder>/<animation>.gif``), and the
#: asset path a rule names one by: ``scenery/<animation>`` (an animation's name is unique), or
#: ``scenery/<folder>/<animation>`` for an actor type whose animations have plain names (``Portal/green``).
SCENERY_EXPORT = "Scenery/Sprites"
SCENERY = "scenery/"


def scenery_animations(images: Path) -> dict[str, str]:
    """Each scenery animation the images export wrote, as ``scenery/<name>`` and ``scenery/<folder>/<name>``,
    to its path under ``images``.

    The export names a file by the animation with its underscores opened out (``Research_Desk`` is
    ``Research Desk.gif``), so each file answers to the animation's own name as well as its file's.
    """
    out: dict[str, str] = {}
    for animation in sorted((images / SCENERY_EXPORT).rglob("*.gif")):
        written = animation.relative_to(images).as_posix()
        out.setdefault(f"{SCENERY}{animation.stem}", written)
        out.setdefault(f"{SCENERY}{animation.stem.replace(' ', '_')}", written)
        out.setdefault(f"{SCENERY}{animation.parent.name}/{animation.stem}", written)
    return out


class Action(StrEnum):
    """What the plan does with one file."""

    NEW = "upload"
    NEW_VERSION = "upload as a new version"
    EXISTS = "skip: exists"
    DUPLICATE = "skip: the wiki holds these bytes"
    EMBARGOED = "skip: embargoed"
    UNMATCHED = "skip: no single asset"
    NOT_SENT = "skip: not sent"
    TWICE = "skip: another asset takes the name"
    WRONG_FORMAT = "skip: the file is not what its name says"


class EmbargoUnaccounted(Exception):
    """An embargo page on the wiki has no entry in ``embargoes.toml``."""


@dataclass(frozen=True)
class Candidate:
    """One file the run would put on the wiki."""

    #: The wiki's name for it, without ``File:``.
    name: str
    #: The file on disk; None where no asset matched.
    path: Path | None
    #: Where it comes from: an internal asset path, or what generated it.
    source: str
    #: Internal and exported file names, matched against the embargoes.
    names: tuple[str, ...] = ()
    #: Why no asset matched, where none did.
    problem: str = ""
    #: Why a rule keeps the file off the wiki, where one does.
    held: str = ""

    @property
    def data(self) -> bytes:
        if self.path is None:
            raise ValueError(f"{self.name} has no file")
        return self.path.read_bytes()


@dataclass(frozen=True)
class FilePlan:
    """One candidate, judged."""

    candidate: Candidate
    action: Action
    #: What the action rests on: the embargo, the file already there, the names
    #: holding the same bytes.
    detail: str = ""


@dataclass(frozen=True)
class Embargo:
    """One embargo entry from ``overrides/wiki/embargoes.toml``."""

    title: str
    lifted: bool
    patterns: tuple[str, ...]

    def covers(self, names: tuple[str, ...]) -> bool:
        return not self.lifted and any(
            fnmatch.fnmatch(name.lower(), pattern.lower())
            for name in names
            for pattern in self.patterns
        )


def embargoes() -> list[Embargo]:
    """The hand-kept entries.

    Raises:
        ValueError: If an entry has no evidence, or names neither a page nor a
            name.
    """
    found = []
    for entry in load("embargoes").get("embargo", []):
        title = str(entry.get("page") or entry.get("name") or "")
        if not title or not str(entry.get("why", "")).strip():
            raise ValueError(f"embargoes.toml: an entry needs a page or name, and why: {entry}")
        found.append(
            Embargo(title, bool(entry.get("lifted", False)), tuple(entry.get("assets", [])))
        )
    return found


def check_embargo_pages(wiki: Wiki, known: list[Embargo]) -> list[str]:
    """The live embargo pages, refused if any has no entry.

    Raises:
        EmbargoUnaccounted: Naming every live subpage of ``IdleOn:Embargoes``
            that ``embargoes.toml`` does not answer.
    """
    body = wiki._call(
        {
            "action": "query",
            "list": "allpages",
            "apnamespace": str(PROJECT_NAMESPACE),
            "apprefix": EMBARGOES.split(":", 1)[1] + "/",
            "aplimit": "500",
        }
    )
    live = [str(one["title"]) for one in body["query"]["allpages"]]
    missing = sorted(set(live) - {one.title for one in known})
    if missing:
        raise EmbargoUnaccounted(
            "no entry in overrides/wiki/embargoes.toml for " + ", ".join(missing)
        )
    return live


class ImageIndex:
    """The images export of one build, looked up by file name.

    Args:
        root: ``exported/<v>/images``, as the ``images`` command wrote it.

    Raises:
        FileNotFoundError: If the export has no ``_index.json``.
    """

    def __init__(self, root: Path) -> None:
        self.root = root
        index: dict[str, Any] = json.loads((root / "_index.json").read_text(encoding="utf-8"))
        self.version = str(index.get("version", ""))
        self.written: dict[str, str] = {**scenery_animations(root), **index["written"]}
        self._by_name: dict[str, list[str]] = {}
        for key, written in self.written.items():
            for name in {_file_name(key), _file_name(written)}:
                self._by_name.setdefault(name, []).append(key)

    def asset(self, key: str, name: str = "") -> Candidate:
        """The file written for one internal asset path, under a wiki name."""
        if key not in self.written:
            return Candidate(name or _file_name(key), None, key, problem=f"{key} is not in the export")
        written = self.written[key]
        return Candidate(
            name or _file_name(written),
            self.root / written,
            key,
            names=(key.rsplit("/", 1)[-1], written.rsplit("/", 1)[-1]),
        )

    def named(self, name: str) -> Candidate:
        """The one asset carrying this file name, or a candidate saying why not."""
        bare = _file_name(bare_file(name))
        keys = sorted(set(self._by_name.get(bare, [])))
        if len(keys) == 1:
            return self.asset(keys[0], bare)
        problem = f"{len(keys)} assets are named {bare}" + (f": {', '.join(keys)}" if keys else "")
        return Candidate(bare, None, "", problem=problem)


def red_file_links(wiki: Wiki, pages: list[str]) -> list[str]:
    """The files these pages link to that the wiki does not have, by name."""
    linked: list[str] = []
    for start in range(0, len(pages), 50):
        cont: dict[str, str] = {}
        while True:
            body = wiki._call(
                {
                    "action": "query",
                    "titles": "|".join(pages[start : start + 50]),
                    "prop": "images",
                    "imlimit": "max",
                    **cont,
                }
            )
            for page in body["query"]["pages"].values():
                linked += [str(one["title"]) for one in page.get("images", [])]
            if "continue" not in body:
                break
            cont = body["continue"]
    wanted = list(dict.fromkeys(linked))
    missing: list[str] = []
    for start in range(0, len(wanted), 50):
        body = wiki._call(
            {"action": "query", "titles": "|".join(wanted[start : start + 50]), "prop": "imageinfo"}
        )
        missing += [
            bare_file(str(page["title"]))
            for page in body["query"]["pages"].values()
            if not page.get("imageinfo")
        ]
    return sorted(missing)


def plan(
    wiki: Wiki,
    candidates: list[Candidate],
    known: list[Embargo],
    new_versions: set[str],
) -> list[FilePlan]:
    """Judge each candidate against the embargoes and the live wiki.

    Args:
        new_versions: Names the maintainer gave a go to replace, one by one.
            Any other existing file is left alone.
    """
    judged: list[FilePlan] = []
    owners = _name_owners(candidates)
    for candidate in candidates:
        if candidate.held:
            judged.append(FilePlan(candidate, Action.NOT_SENT, candidate.held))
            continue
        if candidate.path is None:
            judged.append(FilePlan(candidate, Action.UNMATCHED, candidate.problem))
            continue
        owner = owners.get(candidate.name)
        if owner is not None and owner is not candidate:
            judged.append(FilePlan(candidate, Action.TWICE, f"File:{candidate.name} is sent from {owner.source}"))
            continue
        if (told := _format_mismatch(candidate)):
            judged.append(FilePlan(candidate, Action.WRONG_FORMAT, told))
            continue
        embargo = next((one for one in known if one.covers(candidate.names)), None)
        if embargo is not None:
            judged.append(FilePlan(candidate, Action.EMBARGOED, embargo.title))
            continue
        held = wiki.files_with_sha1(hashlib.sha1(candidate.data).hexdigest())
        if held:
            judged.append(FilePlan(candidate, Action.DUPLICATE, ", ".join(held)))
            continue
        current = wiki.file(candidate.name)
        if current is None:
            judged.append(FilePlan(candidate, Action.NEW))
            continue
        there = f"{current.get('user')} {current.get('timestamp')} sha1 {current.get('sha1')}"
        action = Action.NEW_VERSION if candidate.name in new_versions else Action.EXISTS
        judged.append(FilePlan(candidate, action, there))
    return judged


_SIGNATURES = {b"\x89PNG": "png", b"GIF8": "gif", b"\xff\xd8": "jpg"}


def _name_owners(candidates: list[Candidate]) -> dict[str, Candidate]:
    """The one candidate each wiki name goes to where several share it: the asset with the
    shortest path, the item's own picture before a variant (``...Replica...``) of it."""
    owners: dict[str, Candidate] = {}
    for one in candidates:
        if one.held or one.path is None:
            continue
        held = owners.get(one.name)
        if held is None or (len(one.source), one.source) < (len(held.source), held.source):
            owners[one.name] = one
    return owners


def _format_mismatch(candidate: Candidate) -> str:
    """Why a file's bytes are another picture format than its name's extension says, or ``""``."""
    extension = {"jpeg": "jpg"}.get(ext := candidate.name.rsplit(".", 1)[-1].lower(), ext)
    data = candidate.data
    real = next((kind for sign, kind in _SIGNATURES.items() if data.startswith(sign)), extension)
    return "" if real == extension else f"the name says .{extension}, the bytes are a {real.upper()}"


def render(judged: list[FilePlan]) -> str:
    """The plan, one line per file, the action first."""
    lines = []
    for one in judged:
        detail = f" -- {one.detail}" if one.detail else ""
        lines.append(
            f"{one.action.value:<27} File:{one.candidate.name}  <- {one.candidate.source}{detail}"
        )
    return "\n".join(lines)


def description(version: str, source: str) -> str:
    """The one source line a new file's description page carries."""
    return f"Extracted by IdleonWikiBot from Legends of Idleon {version}: <code>{source}</code>."


def _file_name(path: str) -> str:
    """A path's last part as the wiki names a file: spaces, first letter upper."""
    name = path.rsplit("/", 1)[-1].replace("_", " ")
    return name[:1].upper() + name[1:]


def open_picture(images: ImageIndex, key: str) -> Image.Image:
    """An exported picture by its asset path, as RGBA."""
    if key not in images.written:
        raise FileNotFoundError(f"{key} is not in the images export {images.root}")
    return Image.open(images.root / images.written[key]).convert("RGBA")


def picture_bytes(images: ImageIndex, key: str) -> bytes:
    """An exported picture's file, by its asset path, as it is on disk."""
    if key not in images.written:
        raise FileNotFoundError(f"{key} is not in the images export {images.root}")
    return (images.root / images.written[key]).read_bytes()


def png_bytes(picture: Image.Image, optimize: bool = False) -> bytes:
    """A picture as PNG bytes."""
    out = io.BytesIO()
    picture.save(out, format="PNG", optimize=optimize)
    return out.getvalue()


class Indexed(Protocol):
    """A row that holds its index."""

    @property
    def index(self) -> int: ...


def index_number(_subject: object, one: Indexed) -> int:
    """A row's number, as its picture is named: its index. A subject's ``number``."""
    return one.index
