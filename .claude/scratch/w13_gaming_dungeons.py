"""Gaming's Superbits and Palette, and the Dungeons page's rank icons, drawn from game data.

    python .claude/scratch/w13_gaming_dungeons.py SECTIONS [--sandbox] [--go]

Dry by default. Builds Module:Gaming/data.json and Module:Dungeons/data.json
on 1.22 from SECTIONS. Both modules and both data pages are new: the script
refuses if any of them exists. Builds on the live articles:

- Gaming: each of the Superbits tabber's three tables becomes
  `{{#invoke:Gaming|superbits|page=N}}` (its intro lines kept), and the
  Palette board table `{{#invoke:Gaming|palette}}` (the instructions table kept).
- Dungeons: the Icons table becomes `{{#invoke:Dungeons|ranks}}`.

Renders every draft and lists missing files. `--modules` saves the data and module pages first (nothing calls the new
functions yet), so the sandbox draws live calls. `--sandbox` saves the live tables
beside the drafts on User:<account>/sandbox/Gaming and .../Dungeon Ranks.
`--go` creates the four pages, edits both articles, revision-guarded, and
purges them. The rank icons 62 to 90 are uploaded separately, by wiki-files.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import ROOT, publish, render, revision  # noqa: E402, I001
from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.dungeons import dungeons_data  # noqa: E402
from idleonwikibot.core.wiki.subjects.gaming import gaming_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

SUMMARY = "Gaming's Superbits and Palette and the Dungeon ranks drawn from game data"
SUPERBIT_TABLE = "{|class=\"wikitable\" style='text-align:center'\n|+\n!Name & Bonus!!Cost"
PALETTE_TABLE = '{| class="wikitable mw-collapsible" style="text-align:center; width:100%; table-layout:fixed;'
RANKS_TABLE = "{| class='wikitable'\n! + !! 0 !! 1 !! 2"


def tables(text: str, start: str) -> list[tuple[int, int]]:
    """Every table opening with ``start``, to its own ``|}`` (no table nests in these)."""
    spans = []
    for found in re.finditer(re.escape(start), text):
        end = text.find("\n|}", found.start()) + 3
        assert text[found.start():end].count("{|") == 1, "a table inside the table"
        spans.append((found.start(), end))
    return spans


def replace_spans(text: str, spans: list[tuple[int, int]], calls: list[str]) -> str:
    for (start, end), call in sorted(zip(spans, calls, strict=True), key=lambda pair: -pair[0][0]):
        text = text[:start] + call + text[end:]
    return text


def missing_files(w: Wiki, wikitext: str) -> list[str]:
    names = sorted(set(re.findall(r"\[\[File:([^|\]]+)", wikitext)))
    gone = []
    for at in range(0, len(names), 50):
        query = w._call({"action": "query", "format": "json",
                         "titles": "|".join("File:" + one for one in names[at:at + 50])})
        gone += [page["title"] for page in query["query"]["pages"].values() if "missing" in page]
    return gone


def main() -> None:
    sections = Path(sys.argv[1])
    source = Source.for_version(Version("1.22", sections))
    w = Wiki(DEFAULT_API)
    data = {"Gaming": gaming_data(source, "1.22"), "Dungeons": dungeons_data(source, "1.22")}
    modules = {name: (ROOT / "wiki" / f"Module_{name}.lua").read_text(encoding="utf-8") for name in data}
    titles = [f"Module:{name}" for name in data] + [page.title for page in data.values()] + ["Gaming", "Dungeons"]
    bases = {title: revision(w, title) for title in titles}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user'] or '(new)'}")
    gaming, dungeons = w.read("Gaming") or "", w.read("Dungeons") or ""
    superbit_spans = tables(gaming, SUPERBIT_TABLE)
    palette_spans = tables(gaming, PALETTE_TABLE)
    rank_spans = tables(dungeons, RANKS_TABLE)
    assert (len(superbit_spans), len(palette_spans), len(rank_spans)) == (3, 1, 1), "the tables"
    calls = [f"{{{{#invoke:Gaming|superbits|page={page}}}}}" for page in range(3)]
    new_gaming = replace_spans(gaming, superbit_spans + palette_spans, calls + ["{{#invoke:Gaming|palette}}"])
    new_dungeons = replace_spans(dungeons, rank_spans, ["{{#invoke:Dungeons|ranks}}"])
    print(f"Gaming: four tables become calls ({len(gaming) - len(new_gaming):,} bytes fewer); "
          f"Dungeons: one ({len(dungeons) - len(new_dungeons):,} bytes fewer)")
    w.log_in(*upload.credentials(None, None))
    account = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
    for title, base in bases.items():
        if title.startswith("Module:") and base["revid"]:
            # Only a page this account created (a --modules run) is written again.
            assert base["user"] == account, f"{title} exists and another account last edited it"
    drawn: dict[str, str] = {}
    for call in calls + ["{{#invoke:Gaming|palette}}"]:
        drawn[call] = Draft(w, "Module:Gaming", modules["Gaming"], data["Gaming"].text).expand(call)
    drawn["{{#invoke:Dungeons|ranks}}"] = Draft(w, "Module:Dungeons", modules["Dungeons"],
                                               data["Dungeons"].text).expand("{{#invoke:Dungeons|ranks}}")
    for call, text in drawn.items():
        name = re.sub(r"\W+", "_", call).strip("_")
        (HERE / "w13" / f"{name}.wiki").write_text(text, encoding="utf-8")
        print(call, render(w, text, "Gaming" if "Gaming" in call else "Dungeons"),
              "missing files", missing_files(w, text))
    if "--modules" in sys.argv:
        # Four new pages, which nothing calls yet.
        created = {one.title: one.text for one in data.values()}
        created.update({f"Module:{name}": text for name, text in modules.items()})
        publish(w, created, bases, SUMMARY + " (module and data only; the article is unchanged)")
        drawn = {call: call for call in drawn}
    if "--sandbox" in sys.argv:
        user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
        page = "Each live table (first) and its draft (second).\n"
        for (start, end), call in zip(superbit_spans + palette_spans, calls + ["{{#invoke:Gaming|palette}}"],
                                      strict=True):
            page += f"\n== Live ==\n{gaming[start:end]}\n\n== Draft: <nowiki>{call}</nowiki> ==\n{drawn[call]}\n"
        w.edit(f"User:{user}/sandbox/Gaming", page, "W13 sandbox: Gaming's Superbits and Palette beside drafts")
        start, end = rank_spans[0]
        w.edit(f"User:{user}/sandbox/Dungeon Ranks", "== Live ==\n" + dungeons[start:end] + "\n\n== Draft ==\n"
               + drawn["{{#invoke:Dungeons|ranks}}"], "W13 sandbox: the Dungeon ranks beside their draft")
        print("sandbox saved")
    if "--go" not in sys.argv:
        print("nothing published")
        return
    pages = {page.title: page.text for page in data.values()}
    pages.update({f"Module:{name}": text for name, text in modules.items()})
    pages.update({"Gaming": new_gaming, "Dungeons": new_dungeons})
    publish(w, pages, bases, SUMMARY)
    w._call({"action": "purge", "format": "json", "titles": "Gaming|Dungeons"}, post=True)
    print("purged Gaming, Dungeons")


if __name__ == "__main__":
    main()
