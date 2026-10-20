"""Send the exported animations whose wiki file differs: plan, and with ``--upload`` send.

    python -m idleonwikibot wiki-animations [--version 1.23] [--upload] [--unmapped] [--only NAME ...]

Each wiki file named in ``overrides/wiki/animation_files.toml`` (each shop's in
``shop_cuts.toml``, and each doubled picture's in ``doubled_pictures.toml``) is compared with the exported file it comes from, by
SHA-1. Equal is left alone; different is a new version of the wiki's file;
absent from the wiki is a new file. Nothing is sent without ``--upload``, and
the run's printed plan is what a go is given on.

``--unmapped`` lists the NPC animations the export wrote that no wiki file
names and the manifest's ``[left]`` does not set aside, for an NPC the game
has added.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from idleonwikibot.core.export.images import IMAGES_DIR
from idleonwikibot.core.store import doubled
from idleonwikibot.core.tools.scenes.animated_crop import FOLDER as CUT_FOLDER
from idleonwikibot.core.tools.scenes.animated_crop import cuts
from idleonwikibot.core.wiki import files, upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Refused, Wiki, WikiError
from idleonwikibot.paths import GENERATED_ROOT
from idleonwikibot.repos.overrides import load

NAME = "animation_files"


@dataclass(frozen=True, slots=True)
class Planned:
    """One wiki file and what a run does to it."""

    wiki: str
    local: Path
    #: ``same``, ``new version``, ``new file`` or ``not exported``.
    action: str


def manifest(version: str, root: Path = GENERATED_ROOT / "exported") -> dict[str, Path]:
    """Each wiki file, to the exported file it is uploaded from."""
    images = root / version / IMAGES_DIR
    named = {wiki: images / path for wiki, path in load(NAME).get("files", {}).items()}
    for one in cuts():
        if one.file:
            named[one.file] = root / version / CUT_FOLDER / one.name
    if (images / "_index.json").is_file():
        for member in doubled.members(images, version):
            named[member.file] = images / member.path
    return named


def wiki_file_of(path: str) -> str | None:
    """The wiki file the manifest uploads the exported picture ``path`` as (a path under
    ``exported/<build>/images/``), or None where no line names it."""
    for wiki, exported in load(NAME).get("files", {}).items():
        if exported == path:
            return str(wiki)
    return None


def plan(wiki: Wiki, named: dict[str, Path]) -> list[Planned]:
    """What a run does to each wiki file, by comparing SHA-1s.

    A still picture whose bytes differ and whose pixels do not, its clear border
    aside, is the same: an encoder writes one picture in more than one way, and
    re-sending it changes nothing.
    """
    held: dict[str, str] = {}
    urls: dict[str, str] = {}
    names = sorted(named)
    for at in range(0, len(names), 50):
        batch = names[at : at + 50]
        answer = wiki._call({"action": "query", "titles": "|".join(f"File:{one}" for one in batch),
                             "prop": "imageinfo", "iiprop": "sha1|url"}, post=True)
        query = answer.get("query", {})
        renamed = {one["to"]: one["from"] for one in query.get("normalized", [])}
        for page in query.get("pages", {}).values():
            title = renamed.get(page["title"], page["title"]).removeprefix("File:")
            info = page.get("imageinfo")
            if info:
                held[title] = info[0]["sha1"]
                urls[title] = info[0].get("url", "")
    planned = []
    for one in names:
        local = named[one]
        if not local.is_file():
            planned.append(Planned(one, local, "not exported"))
            continue
        sha = hashlib.sha1(local.read_bytes()).hexdigest()
        action = "new file" if one not in held else "same" if held[one] == sha else "new version"
        if action == "new version" and local.suffix.lower() == ".png" and _same_pixels(local, urls.get(one, "")):
            action = "same"
        planned.append(Planned(one, local, action))
    return planned


def _same_pixels(local: Path, url: str) -> bool:
    """Whether the wiki's copy at ``url`` draws exactly the local picture."""
    if not url:
        return False
    request = urllib.request.Request(url, headers={"User-Agent": "IdleonWikiBot"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        theirs = Image.open(io.BytesIO(answer.read())).convert("RGBA")
    ours = Image.open(local).convert("RGBA")
    if ours.size == theirs.size and ours.tobytes() == theirs.tobytes():
        return True
    # The same drawing with its clear border trimmed off.
    ours, theirs = _trimmed(ours), _trimmed(theirs)
    return ours.size == theirs.size and ours.tobytes() == theirs.tobytes()


def _trimmed(picture: Image.Image) -> Image.Image:
    box = picture.getchannel("A").getbbox()
    return picture.crop(box) if box else picture


def send(wiki: Wiki, planned: list[Planned], version: str) -> dict[str, str]:
    """Upload every new version and new file; the outcome of each, by wiki name."""
    username, password = upload.credentials(None, None)
    if not username or not password:
        raise WikiError("the credentials name no wiki account or password")
    wiki.log_in(username, password)
    outcome = {}
    for one in planned:
        if one.action not in ("new version", "new file"):
            continue
        source = f"{one.local.parent.name}/{one.local.name}"
        comment = f"IdleonWikiBot, {version}: the game's frames, {source}"
        data = one.local.read_bytes()
        try:
            if one.action == "new version":
                wiki.upload(one.wiki, data, comment, new_version=True)
            else:
                _new_file(wiki, one.wiki, data, comment, files.description(version, source))
            outcome[one.wiki] = "sent"
        except (Refused, WikiError) as error:
            outcome[one.wiki] = f"refused: {error}"
    return outcome


def _new_file(wiki: Wiki, name: str, data: bytes, comment: str, text: str) -> None:
    """A new file. The one warning let through is a file of the same name in
    another format (``Musselini.png`` beside ``Musselini.gif``), a different file."""
    if wiki.files_with_sha1(hashlib.sha1(data).hexdigest()):
        raise Refused(f"{name}: the wiki already holds these bytes")
    if wiki._token is None:
        raise WikiError("not logged in")
    payload = {"action": "upload", "filename": name, "comment": comment, "text": text, "token": wiki._token}
    answer = wiki._call(payload, upload=(name, data)).get("upload", {})
    if answer.get("result") == "Warning" and set(answer.get("warnings", {})) == {"exists-normalized"}:
        answer = wiki._call({**payload, "ignorewarnings": "1"}, upload=(name, data)).get("upload", {})
    if answer.get("result") != "Success":
        raise WikiError(f"upload refused for {name}: {answer}")


def unmapped(version: str, named: dict[str, Path], root: Path = GENERATED_ROOT / "exported") -> list[str]:
    """The NPC animations exported that no wiki file names."""
    folder = root / version / IMAGES_DIR / "Npc" / "Sprites"
    used = {path.resolve() for path in named.values()}
    left = set(load(NAME).get("left", {}))
    return sorted(one.name for one in folder.glob("*.gif") if one.resolve() not in used and one.name not in left)


def run(version: str, upload_now: bool = False, list_unmapped: bool = False, only: list[str] | None = None) -> int:
    """Print the plan for one build and, with ``upload_now``, send it."""
    named = manifest(version)
    if only:
        wanted = {one.removeprefix("File:").replace("_", " ") for one in only}
        unknown = sorted(wanted - set(named))
        if unknown:
            print(f"not in the manifest: {', '.join(unknown)}")
            return 1
        named = {wiki: path for wiki, path in named.items() if wiki in wanted}
    wiki = Wiki(DEFAULT_API)
    planned = plan(wiki, named)
    for one in planned:
        if one.action != "same":
            print(f"  {one.action}: File:{one.wiki} <- {one.local.parent.name}/{one.local.name}")
    counts = {action: sum(1 for one in planned if one.action == action)
              for action in ("same", "new version", "new file", "not exported")}
    print(", ".join(f"{count} {action}" for action, count in counts.items()))
    if list_unmapped:
        for sheet in unmapped(version, named):
            print(f"  no wiki file: Npc/Sprites/{sheet}")
    if not upload_now:
        print("nothing was sent. Pass --upload to send the new versions and new files.")
        return 0
    for name, result in send(wiki, planned, version).items():
        print(f"  {result}: File:{name}")
    return 0


def add_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--version", default="1.23", help="Which build's export, e.g. 1.23.")
    parser.add_argument("--upload", action="store_true", help="Send the new versions and new files.")
    parser.add_argument("--unmapped", action="store_true", help="List the NPC animations no wiki file names.")
    parser.add_argument("--only", nargs="+", default=[], help="The wiki files this run looks at, by name; all by default.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="animation_files", description=__doc__.splitlines()[0])
    add_arguments(parser)
    args = parser.parse_args(argv)
    return run(args.version, args.upload, args.unmapped, args.only)


if __name__ == "__main__":
    raise SystemExit(main())
