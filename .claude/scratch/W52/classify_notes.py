"""Read-only: each TableNote value matched to what it does on the page, from ``render_unique.json``.

    python .claude/scratch/W52/classify_notes.py [--out classes.json]

Classes:

- **repeats**: it replaces a game cell with nearly the same words (ratio >= 0.6).
- **names**: it replaces a game placeholder (``Rank 7``, ``Totem 1``, ``Spice 3``, an id).
- **replaces**: it replaces a game cell with other words: read by hand.
- **adds**: it shows where the game draws nothing.
- **unseen**: no rendered cell holds it (a hide, a link, a picture, or a row no article draws).
"""

from __future__ import annotations

import argparse
import collections
import difflib
import json
import pathlib
import re
import sys
from typing import Any

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / ".claude" / "scratch"))
sys.path.insert(0, str(HERE))

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.notes import OWN_FIELDS, note_calls  # noqa: E402
from notes_audit import PRESENTATION, notes_pages, read_all  # noqa: E402
from survey import plain  # noqa: E402

#: A game cell that is a placeholder rather than a name.
PLACEHOLDER = re.compile(r"^(?:[A-Za-z]+ ?\d+|[A-Z]{2,}\d*|[a-z]+[A-Z]\w*|[A-Z][a-z]+\d+[A-Za-z]*|"
                         r"(?:Rank|Totem|Attack|Coral|Spice|Basic|Bug|Tier) \d+)$")


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9%.]+", " ", text.lower()).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=pathlib.Path, default=HERE / "classes.json")
    args = parser.parse_args()
    chunks = json.loads((HERE / "render_unique.json").read_text(encoding="utf-8"))
    by_page: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    for one in chunks:
        one["with_n"] = norm(" ".join(one["with"]))
        by_page[one["notes"]].append(one)

    wiki = Wiki(DEFAULT_API)
    pages = [one for one in notes_pages(wiki) if one.startswith("Data:")]
    texts = read_all(wiki, pages)
    out: list[dict[str, Any]] = []
    for page, text in texts.items():
        for call in note_calls(text)[0]:
            if len(call.args) < 2:
                continue
            for field, value in call.named.items():
                if not value or field in OWN_FIELDS - {"note"} or field in PRESENTATION:
                    continue
                said = norm(plain(value))
                row = {"page": page, "table": call.args[0], "row": call.args[1], "field": field,
                       "value": value, "line": call.line}
                if not said:
                    out.append(row | {"class": "unseen"})
                    continue
                found = [one for one in by_page.get(page, []) if said in one["with_n"]]
                replacing = [one for one in found if one["kind"].startswith("replaces")]
                if replacing:
                    best = max(replacing, key=lambda one: max(
                        (difflib.SequenceMatcher(None, said, norm(line)).ratio() for line in one["without"]),
                        default=0))
                    game = max(best["without"], key=lambda line: difflib.SequenceMatcher(
                        None, said, norm(line)).ratio(), default="")
                    ratio = difflib.SequenceMatcher(None, said, norm(game)).ratio()
                    kind = ("repeats" if ratio >= 0.6 else "names" if PLACEHOLDER.match(game.strip())
                            else "replaces")
                    out.append(row | {"class": kind, "game": game, "ratio": round(ratio, 2),
                                      "articles": best["articles"][:3]})
                elif found:
                    out.append(row | {"class": "adds", "articles": found[0]["articles"][:3]})
                else:
                    out.append(row | {"class": "unseen"})
    args.out.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    counts = collections.Counter(one["class"] for one in out)
    print(f"{len(out)} note values: {dict(counts)}")
    table = collections.defaultdict(collections.Counter)
    for one in out:
        table[one["page"]][one["class"]] += 1
    for page, got in sorted(table.items(), key=lambda kv: -sum(kv[1].values())):
        print(f"  {page[5:]:32} " + ", ".join(f"{k} {v}" for k, v in got.most_common()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
