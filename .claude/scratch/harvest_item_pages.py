"""Every item page's wikitext, saved before anything rewrites one.

**This is not regenerable.** A note an editor wrote is gone the moment the page
is overwritten, so the snapshot is taken first and committed -- the extracted
notes beside it are a convenience, and the full text is the insurance.

Read-only against the wiki.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "../IdleonWikiBot4.0")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
OUT = pathlib.Path(__file__).parent.parent / "item-pages"
BATCH = 50

#: the three infobox families that between them cover every item page
FAMILIES = ("Template:InfoItem", "Template:InfoStamp", "Template:InfoCard")


def transcluded_on(title: str) -> list[str]:
    found, cont = [], None
    while True:
        params = {"action": "query", "format": "json", "titles": title,
                  "prop": "transcludedin", "tilimit": "500", "tinamespace": "0"}
        if cont:
            params["ticontinue"] = cont
        answer = WIKI._call(params)
        for page in answer["query"]["pages"].values():
            found += [one["title"] for one in page.get("transcludedin", [])]
        cont = answer.get("continue", {}).get("ticontinue")
        if not cont:
            return found


titles = sorted({one for family in FAMILIES for one in transcluded_on(family)})
print(f"{len(titles):,} item pages to snapshot")

pages: dict[str, str] = {}
for at in range(0, len(titles), BATCH):
    answer = WIKI._call({
        "action": "query", "format": "json", "prop": "revisions",
        "rvprop": "content", "rvslots": "main",
        "titles": "|".join(titles[at : at + BATCH]),
    })
    for page in answer["query"]["pages"].values():
        revs = page.get("revisions")
        if revs:
            pages[page["title"]] = revs[0]["slots"]["main"]["*"]

OUT.mkdir(exist_ok=True)
(OUT / "pages.json").write_text(
    json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(pages):,} pages, "
      f"{(OUT / 'pages.json').stat().st_size / 1e6:.1f} MB")

#: A template call cannot be read with a regex: its parameters contain `|` and
#: `}}` inside nested calls, and a lookahead for the next `|` walks straight
#: through them. So the braces are counted.
def call_of(text: str, name: str) -> str | None:
    """The body of the first `{{name ...}}` in text, braces balanced."""
    start = text.find("{{" + name)
    if start < 0:
        return None
    depth, at = 0, start
    while at < len(text):
        if text.startswith("{{", at):
            depth, at = depth + 1, at + 2
        elif text.startswith("}}", at):
            depth, at = depth - 1, at + 2
            if depth == 0:
                return text[start + 2 : at - 2]
        else:
            at += 1
    return None


def parameters(body: str) -> dict[str, str]:
    """A call's named parameters, split only at the top level."""
    found, depth, current = {}, 0, []
    for piece in body.split("|"):
        current.append(piece)
        depth += piece.count("{{") + piece.count("[[")
        depth -= piece.count("}}") + piece.count("]]")
        if depth <= 0:
            whole = "|".join(current)
            current, depth = [], 0
            if "=" in whole:
                key, _, value = whole.partition("=")
                found[key.strip().casefold()] = value.strip()
    return found


notes: dict[str, str] = {}
for title, text in pages.items():
    for family in ("InfoItem", "InfoStamp", "InfoCard"):
        body = call_of(text, family)
        if body is None:
            continue
        said = parameters(body).get("notes", "")
        if said:
            notes[title] = said
        break

(OUT / "notes.json").write_text(
    json.dumps(notes, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(notes):,} pages carry a non-empty note")
