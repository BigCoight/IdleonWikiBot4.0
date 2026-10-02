"""Research's Grid drawn from game data by one call.

    python .claude/scratch/w13_research.py SECTIONS [--sandbox] [--go]

Dry by default. Builds Module:Research/data.json on 1.22 from SECTIONS and
guards it against the live page (only `grid` is new). Builds on the live pages:

- Module:Research: `p.grid` added.
- Research: the Grid's typed table and the notes under it (the Fever squares'
  talents, the Arctis link) become `{{#invoke:Research|grid}}`; both notes are
  now drawn from the game's code. Refuses if the span is not the table and
  those notes.

Renders the draft, prints the diffs and counts. `--modules` saves the data and module pages first (nothing calls the new
functions yet), so the sandbox draws live calls. `--sandbox` saves the live
table beside the draft on User:<account>/sandbox/Research Grid. `--go`
publishes, revision-guarded, and purges Research.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import diff, publish, render, replace_once, revision  # noqa: E402, I001
from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.research import research_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

MODULE, DATA, ARTICLE = "Module:Research", "Module:Research/data.json", "Research"
BLOCK = HERE / "w13" / "research_grid.lua"
SUMMARY = "Research: the Grid drawn from game data in one call"
START = "{|class=\"wikitable\" style='text-align:center'\n!#s!!"
#: The last of the notes the table carried, now drawn from the code.
LAST_NOTE = "you instead get a 1.05x to all Research Grid bonuses."


def main() -> None:
    sections = Path(sys.argv[1])
    w = Wiki(DEFAULT_API)
    page = research_data(Source.for_version(Version("1.22", sections)), "1.22")
    live_data, new_data = json.loads(w.read(DATA) or "{}"), json.loads(page.text)
    assert set(new_data) - set(live_data) <= {"grid"} and set(live_data) <= set(new_data),         set(new_data) ^ set(live_data)
    for key in set(live_data) - {"_generated", "grid"}:
        assert live_data[key] == new_data[key], f"{key} differs"
    print(f"{DATA}: grid of {len(new_data['grid']['squares'])} squares; nothing else moves")
    bases = {title: revision(w, title) for title in (DATA, MODULE, ARTICLE)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user']}")
    live = {title: w.read(title) or "" for title in (MODULE, ARTICLE)}
    start = live[ARTICLE].find(START)
    end = live[ARTICLE].find(LAST_NOTE, start)
    assert start >= 0 and live[ARTICLE].find(START, start + 1) < 0 and end > start, "the grid table"
    end += len(LAST_NOTE)
    span = live[ARTICLE][start:end]
    assert span.count("{|") == 1 and span.count("|}") == 1, "more than one table in the span"
    notes = span[span.index("|}") + 2:]
    print(f"{ARTICLE}: the table and its notes, {len(span):,} bytes; the notes:\n{notes.strip()}")
    head = replace_once(live[MODULE], "-- p.shapes        every shape: picture, name, effect",
                        "-- p.shapes        every shape: picture, name, effect\n"
                        "-- p.grid          the Research Grid, square by square as the game lays it out")
    at = head.rfind("return p")
    new = {
        MODULE: head[:at] + BLOCK.read_text(encoding="utf-8"),
        ARTICLE: live[ARTICLE][:start] + "{{#invoke:Research|grid}}" + live[ARTICLE][end:],
    }
    # Once the module holds its new functions (a --modules run), it is kept as it is.
    if "function p.grid(" in live[MODULE]:
        new[MODULE] = live[MODULE]
    for title, text in new.items():
        diff(title, live[title], text)
    w.log_in(*upload.credentials(None, None))
    drawn = Draft(w, MODULE, new[MODULE], page.text).expand("{{#invoke:Research|grid}}")
    (HERE / "w13" / "research_grid.wiki").write_text(drawn, encoding="utf-8")
    print("{{#invoke:Research|grid}}", render(w, drawn, ARTICLE), "squares",
          drawn.count("Max LV"), "rows", drawn.count("\n|-"))
    if "--modules" in sys.argv:
        # The module gains p.grid, which nothing calls yet: the article is unchanged.
        publish(w, {DATA: page.text, MODULE: new[MODULE]}, bases, SUMMARY + " (module and data only; the article is unchanged)")
        drawn = "{{#invoke:Research|grid}}"
    if "--sandbox" in sys.argv:
        user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
        title = f"User:{user}/sandbox/Research Grid"
        w.edit(title, "The live Grid (first) and the draft (second).\n\n== Live ==\n" + span
               + "\n\n== Draft ==\n" + drawn, "W13 sandbox: the Research Grid beside its draft")
        print("sandbox saved:", title)
    if "--go" not in sys.argv:
        print("nothing published")
        return
    publish(w, {DATA: page.text, MODULE: new[MODULE], ARTICLE: new[ARTICLE]}, bases, SUMMARY)
    w._call({"action": "purge", "format": "json", "titles": ARTICLE}, post=True)
    print("purged", ARTICLE)


if __name__ == "__main__":
    main()
