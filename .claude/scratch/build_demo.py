"""Draft each demo item page exactly as stage 6 would write it.

The live page's own infobox call is kept where it is not `{{InfoItem}}` -- a
stamp, a card and a fishing accessory each use a different one, and this
migration does not touch them. Where it is `{{InfoItem}}`, it becomes
`{{ItemInfobox}}` and the hand-written `notes=` is carried across, because that
is the one parameter no table holds.

Writes files under scratch/demo/; uploading is a separate step.
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)
OUT = pathlib.Path(".claude/scratch/demo")
PICKS = json.loads(pathlib.Path(".claude/scratch/demo_picks.json").read_text(encoding="utf-8"))

#: Infoboxes this migration leaves alone. A stamp, a card and a fishing
#: accessory are drawn by their own template, not by `{{InfoItem}}`, and
#: `{{ItemInfobox}}` has nothing to say about them yet.
KEEP = {"infostamp", "infocard", "fishingaccessory"}


def first_call(text: str) -> tuple[str, str] | None:
    """The first `{{...}}` on the page, brace-matched, with its name."""
    at = text.find("{{")
    if at < 0:
        return None
    depth, i = 0, at
    while i < len(text) - 1:
        if text[i : i + 2] == "{{":
            depth += 1
            i += 2
            continue
        if text[i : i + 2] == "}}":
            depth -= 1
            i += 2
            if depth == 0:
                call = text[at:i]
                name = call[2:].split("|", 1)[0].split("}", 1)[0].strip()
                return name, call
            continue
        i += 1
    return None


def parameter(call: str, wanted: str) -> str:
    """One named argument of a template call, brace- and bracket-aware."""
    body = call[2:-2]
    # A `while`, stepping two over a brace pair. With a `for` the second
    # character of `}}}}` starts a fresh match, so four closing braces read as
    # three closes and the argument is truncated -- which is what happened to
    # the one card pack whose notes nest a template inside a template.
    depth, bracket, start, parts, i = 0, 0, 0, [], 0
    while i < len(body):
        pair = body[i : i + 2]
        if pair == "{{":
            depth += 1
            i += 2
            continue
        if pair == "}}":
            depth -= 1
            i += 2
            continue
        if pair == "[[":
            bracket += 1
            i += 2
            continue
        if pair == "]]":
            bracket -= 1
            i += 2
            continue
        if body[i] == "|" and depth == 0 and bracket == 0:
            parts.append(body[start:i])
            start = i + 1
        i += 1
    parts.append(body[start:])
    for part in parts[1:]:
        key, sep, value = part.partition("=")
        if sep and key.strip().lower() == wanted:
            return value.strip()
    return ""


OUT.mkdir(parents=True, exist_ok=True)
made: list[dict[str, str]] = []
for group, picks in PICKS.items():
    for pick in picks:
        name = pick["name"]
        try:
            live = WIKI.read(name)
        except WikiError:
            live = None
        found = first_call(live or "")
        if found is None:
            head, kept = "{{ItemInfobox}}", "no infobox on the live page"
        else:
            called, call = found
            if called.lower() in KEEP:
                head, kept = call, f"kept {{{{{called}}}}} verbatim"
            elif called.lower() == "infoitem":
                notes = parameter(call, "notes")
                head = ("{{ItemInfobox|notes=" + notes + "}}") if notes else "{{ItemInfobox}}"
                kept = "InfoItem -> ItemInfobox" + (", notes carried" if notes else "")
            else:
                head, kept = call, f"kept {{{{{called}}}}} verbatim"
        body = "\n".join([head, "{{ItemSources}}", "{{ItemRecipe}}",
                          "{{ItemSections}}", "{{ItemUsedIn}}"])
        path = OUT / (name.replace("/", "_") + ".wiki")
        path.write_text(body + "\n", encoding="utf-8")
        made.append({"group": group, "name": name, "internal": pick["internal"],
                     "file": str(path), "note": kept,
                     "live": "yes" if live else "no"})
        print(f"  {group:22} {name:32} {kept}")

pathlib.Path(".claude/scratch/demo_pages.json").write_text(
    json.dumps(made, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"\n{len(made)} pages drafted under {OUT}")
