"""Send the exported animations whose wiki file differs: plan, and with ``--upload`` send.

    python -m idleonwikibot wiki-animations [--version 1.23] [--upload] [--only NAME ...]

Every NPC sheet the export wrote goes to the wiki file of its NPC's name
(:func:`npc_file`), except the sheets ``animation_files.toml``'s ``[left]`` sets
aside. The scenery pictures the wiki names by its own words are that file's
``[files]``, each shop's is in ``shop_cuts.toml`` and each doubled picture's in
``doubled_pictures.toml``. Each is compared with the exported file it comes
from, by SHA-1. Equal is left alone; different is a new version of the wiki's
file; absent from the wiki is a new file, which is how an NPC the game has
added shows. Nothing is sent without ``--upload``, and the run's printed plan
is what a go is given on.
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
from idleonwikibot.core.store import doubled, generated_files
from idleonwikibot.core.tools.scenes.animated_crop import FOLDER as CUT_FOLDER
from idleonwikibot.core.wiki import files, upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Refused, Wiki, WikiError
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.overrides import load, wiki_names

NAME = "animation_files"

#: Where the export writes the NPC sheets, under a build's ``images/``.
NPC_SHEETS = Path("Npc") / "Sprites"


@dataclass(frozen=True, slots=True)
class Planned:
    """One wiki file and what a run does to it."""

    wiki: str
    local: Path
    #: ``same``, ``new version``, ``new file`` or ``not exported``.
    action: str


def npc_file(sheet: str) -> str:
    """The wiki file an NPC sheet (``Dog Bone.gif``) is uploaded as: the NPC's wiki
    name, which is the sheet's own unless the wiki spells it otherwise
    (``Dog Bone (NPC).gif``, where an item holds the game's name)."""
    stem = sheet.removesuffix(".gif")
    return f"{wiki_names().get('npc:' + stem.replace(' ', '_'), stem)}.gif"


def manifest(version: str, root: Path = EXPORTED_ROOT) -> dict[str, Path]:
    """Each wiki file, to the exported file it is uploaded from."""
    images = generated_files.place(root / version / IMAGES_DIR)
    left = set(load(NAME).get("left", {}))
    named = {npc_file(sheet.name): sheet for sheet in sorted((images / NPC_SHEETS).glob("*.gif"))
             if sheet.name not in left}
    named.update({wiki: images / path for wiki, path in load(NAME).get("files", {}).items()})
    # The shops and Killroy are written under the wiki file each is uploaded as.
    named.update({gif.name: gif for gif in sorted(generated_files.place(root / version / CUT_FOLDER).glob("*.gif"))})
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
    sheet = Path(path)
    if sheet.parent == NPC_SHEETS and sheet.name not in load(NAME).get("left", {}):
        return npc_file(sheet.name)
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


def run(version: str, upload_now: bool = False, only: list[str] | None = None) -> int:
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
    if not upload_now:
        print("nothing was sent. Pass --upload to send the new versions and new files.")
        return 0
    for name, result in send(wiki, planned, version).items():
        print(f"  {result}: File:{name}")
    return 0


def add_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--version", default="1.23", help="Which build's export, e.g. 1.23.")
    parser.add_argument("--upload", action="store_true", help="Send the new versions and new files.")
    parser.add_argument("--only", nargs="+", default=[], help="The wiki files this run looks at, by name; all by default.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="animation_files", description=__doc__.splitlines()[0])
    add_arguments(parser)
    args = parser.parse_args(argv)
    return run(args.version, args.upload, args.only)


if __name__ == "__main__":
    raise SystemExit(main())
