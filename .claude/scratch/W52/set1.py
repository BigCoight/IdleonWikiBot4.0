"""Page set 1: notes that repeat or contradict the game, deleted. Dry by default; --go saves.

    python .claude/scratch/W52/set1.py [--go]

Each change is built on the live text: a whole call or one argument removed, asserted to occur once.
The dry run renders every article reading the page with the draft (TemplateSandbox) and reports the
cells that differ from the live render, and any error.
"""

from __future__ import annotations

import argparse
import difflib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from render_diff import lines  # noqa: E402

#: (page, the text removed, or (call, argument) for one argument of a call).
CHANGES: dict[str, list[str | tuple[str, str]]] = {
    "Data:Weekly Battles Notes": [
        "{{TableNote|tasks|18|description=Requires {{Numdisplay|100000}} [[Crabcake|Crabcakes]] Kills}}",
        "{{TableNote|tasks|20|description=Requires {{Numdisplay|100000}} [[Green Mushroom|Green Mushrooms]] Kills}}",
        "{{TableNote|tasks|21|description=Requires {{Numdisplay|100000}} [[Dedotated Ram|Rams]] Kills}}",
        "{{TableNote|tasks|22|description=Requires {{Numdisplay|100000}} [[Stiltmole|Stiltmoles]] Kills}}",
        "{{TableNote|tasks|24|description=Requires {{Numdisplay|100000}} [[Choccie|Choccies]] Kills}}",
    ],
    "Data:Equinox Notes": [
        "{{TableNote|dreams|16|dream=Fill half of your cog board, at least 48 slots, with "
        "{{Icons|Double Ultimate|text=Double Ultimate Cogs}}.}}",
        "{{TableNote|dreams|21|dream=Reach round 115 in the [[Breeding#Pet_Arena|Pet Arena]], but only using a "
        "team of 4 Pets or less}}",
        "{{TableNote|dreams|25|dream=Get 2000 kills in a single [[Killroy's Slaughterhouse]] run. Seems like a lot, "
        "but compared to your deathnote, it really isn't huh...}}",
        "{{TableNote|dreams|36|dream=Get at least 100 [[Killroy%27s_Slaughterhouse|Killroy]] kills on half of all "
        "monsters in World 1, 2, 3, 4, 5, and 6, as shown in Killroy Prime in Rift}}",
        ("{{TableNote|dreams|17|", "reward"),
    ],
    "Data:Killroy Notes": [
        "{{TableNote|Shop|tier 1|header=Unlocked at the beginning}}",
        "{{TableNote|Shop|tier 2|header=After unlocking Killroy Prime from [[The Rift]] you will have access to "
        "these 5 additional upgrades}}",
    ],
    "Data:Button Notes": [
        "{{TableNote|bonuses|3|name=Artifact Odds}}",
        "{{TableNote|bonuses|8|name=Class EXP}}",
    ],
    "Data:Cooking Notes": [
        "{{TableNote|meals|Turkey of Thank|name={{Icons|Turkey a la Thank|text=Turkey a la Thank}}}}",
        "{{TableNote|meals|Garlicles Bread|name={{Icons|Garlicless Bread|text=Garlicless Bread}}}}",
        "{{TableNote|meals|Potato P Pastry|name={{Icons|Potato Pea Pastry|text=Potato Pea Pastry}}}}",
        "{{TableNote|meals|Chocala Truffle|name={{Icons|Chocolate Truffle|text=Chocolate Truffle}}}}",
        "{{TableNote|meals|Chef Geustloaf|name={{Icons|Head Chef Bread|text=Head Chef Bread}}}}",
        "{{TableNote|meals|MrLoin Steak|name={{Icons|Misterloin Steak|text=Misterloin Steak}}}}",
        "{{TableNote|meals|Bill Jack Pep|name={{Icons|Bill Jack Pepper|text=Bill Jack Pepper}}}}",
        "{{TableNote|meals|Burned Mello|name={{Icons|Burned Marshmallow|text=Burned Marshmallow}}}}",
    ],
    "Data:Area Notes": [
        ("{{TableNote|areas|KattleKruk's Volcano|", "name"),
    ],
}
SUMMARY = "Notes that repeat or contradict the game's own text removed; the tables draw the game's"


def drop_argument(text: str, opening: str, argument: str) -> str:
    """The call starting ``opening`` with its ``|argument=...`` removed (to the next top-level pipe)."""
    assert text.count(opening) == 1, opening
    start = text.index(opening)
    depth, at = 0, start + 2
    while True:
        two = text[at:at + 2]
        if two in ("{{", "[["):
            depth, at = depth + 1, at + 2
        elif two in ("}}", "]]"):
            if depth == 0:
                end = at
                break
            depth, at = depth - 1, at + 2
        else:
            at += 1
    call = text[start:end]
    parts, piece, depth, i = [], "", 0, 0
    while i < len(call):
        two = call[i:i + 2]
        if two in ("{{", "[[") and i > 0:
            depth += 1
            piece += two
            i += 2
        elif two in ("}}", "]]"):
            depth -= 1
            piece += two
            i += 2
        elif call[i] == "|" and depth == 0:
            parts.append(piece)
            piece = ""
            i += 1
        else:
            piece += call[i]
            i += 1
    parts.append(piece)
    kept = [one for one in parts if not re.match(r"\s*" + re.escape(argument) + r"\s*=", one)]
    assert len(kept) == len(parts) - 1, (opening, argument)
    return text[:start] + "|".join(kept) + text[end:]


def apply(text: str, changes: list[str | tuple[str, str]]) -> str:
    for one in changes:
        if isinstance(one, tuple):
            text = drop_argument(text, *one)
        else:
            assert text.count(one) == 1, one
            text = re.sub(re.escape(one) + r"[ \t]*\n?", "", text, count=1)
    return text


def revid(wiki: Wiki, title: str) -> dict[str, object]:
    got = wiki._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                      "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def render(wiki: Wiki, article: str, page: str | None = None, text: str | None = None) -> str:
    extra = {} if page is None else {"templatesandboxtitle": page, "templatesandboxtext": text or "",
                                     "templatesandboxcontentmodel": "wikitext"}
    got = wiki._call({"action": "parse", "format": "json", "page": article, "prop": "text",
                      "disablelimitreport": "1", **extra}, post=bool(extra))
    return str(got["parse"]["text"]["*"])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    parser.add_argument("--only", nargs="*")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    plan = {}
    for page, changes in CHANGES.items():
        if args.only and page not in args.only:
            continue
        base = revid(wiki, page)
        live = wiki.read(page) or ""
        new = apply(live, changes)
        plan[page] = (base, live, new)
        removed = [line for line in difflib.ndiff(live.splitlines(), new.splitlines()) if line[:1] in "-+"]
        print(f"== {page} (rev {base['revid']}, last {base['user']}): {len(changes)} removals")
        for line in removed:
            print("   " + line[:200])
        if not args.go:
            for article in [one for one in wiki.embedded_in(page) if ":" not in one]:
                before, after = render(wiki, article), render(wiki, article, page, new)
                errors = len(re.findall(r'class="(?:error|scribunto-error)', after)) - len(
                    re.findall(r'class="(?:error|scribunto-error)', before))
                diff = [line for line in difflib.ndiff(lines(before), lines(after)) if line[:1] in "-+"]
                print(f"   {article}: {len(diff)} lines differ, new errors {errors}")
                for line in diff[:24]:
                    print("      " + line[:160])
    if not args.go:
        return 0
    wiki.log_in(*upload.credentials(None, None))
    pages = json.loads((ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8"))
    for page, (base, _live, new) in plan.items():
        if revid(wiki, page)["revid"] != base["revid"]:
            raise SystemExit(f"{page} moved")
        wiki.edit(page, new, SUMMARY)
        print(f"saved {page}")
        local = next((one.get("file") for one in pages if isinstance(one, dict) and one.get("title") == page), None)
        if local:
            (ROOT / "wiki" / local).write_text(wiki.read(page) or "", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
