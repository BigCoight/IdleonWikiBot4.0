"""Add the Cove's two upgrade tables to its tab on The Caverns/Sentinel Passages.

The tab had the Cove's introduction and no table. The two calls go directly
after the introduction's last line, which must occur once; nothing else on the
page changes, and the revision is guarded.

    python scratch/cove_tables.py                  dry run: diff and render
    python scratch/cove_tables.py --draft          the same, on the local module and data
    python scratch/cove_tables.py --sandbox --go   write the draft under the sandbox
    python scratch/cove_tables.py --go             write the page
"""

from __future__ import annotations

import difflib
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.caverns.page import caverns_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402
from scratch.draft_module import Draft  # noqa: E402

TITLE = "The Caverns/Sentinel Passages"
SANDBOX = "User:BigCoight/sandbox/" + TITLE
#: The introduction's last line, after which the tables go.
AFTER = ("<br>The Cove operates on its own unique Drop Rate, Multikill, and AFK Gains. "
         "These will start low, but you can get them high through Crystal/Jeweled Upgrades.")
CALLS = (
    "{{#invoke:Caverns|cove|page=0|caption=Crystal Upgrades}}",
    "{{#invoke:Caverns|cove|page=1|caption=Jeweled Upgrades}}",
)
SUMMARY = "The Cove's Crystal and Jeweled upgrades, drawn from the game's own data by Module:Caverns"

w = Wiki(DEFAULT_API)


def revision() -> dict[str, object]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def main() -> None:
    base = revision()
    live = w.read(TITLE) or ""
    if live.count(AFTER) != 1:
        raise SystemExit("the Cove's introduction is not there exactly once")
    if CALLS[0] in live:
        raise SystemExit("the Cove's tables are already on the page")
    new = live.replace(AFTER, AFTER + "\n" + "\n".join(CALLS), 1)
    print(f"{TITLE}: rev {base['revid']} by {base['user']}")
    for line in list(difflib.unified_diff(live.split("\n"), new.split("\n"), lineterm="", n=1))[2:]:
        print("   ", line[:150])
    shown = new
    if "--draft" in sys.argv:
        w.log_in(*upload.credentials(None, None))
        source = Source.for_version(Version("1.22", pathlib.Path("../IdleonWikiBot4.0/generated/sections")))
        draft = Draft(w, "Module:Caverns", pathlib.Path("wiki/Module_Caverns.lua").read_text("utf-8"),
                      caverns_data(source, "draft").text)
        for call in CALLS:
            shown = shown.replace(call, draft.expand(call), 1)
    got = w._call({"action": "parse", "format": "json", "title": TITLE, "text": shown,
                   "contentmodel": "wikitext", "prop": "text"}, post=True)
    body = got["parse"]["text"]["*"]
    print(f"  render: errors {body.count('class=\"error') + body.count('scribunto-error')}, "
          f"bad numbers {body.count('BAD NUMBER') + body.count('1 in INF')}, rows {body.count('<tr')}")
    if "--go" not in sys.argv or "--draft" in sys.argv:
        print("nothing written.")
        return
    w.log_in(*upload.credentials(None, None))
    if "--sandbox" in sys.argv:
        w.edit(SANDBOX, new, "Draft: the Cove's upgrade tables")
        print(f"  wrote {SANDBOX}")
        return
    if revision()["revid"] != base["revid"]:
        raise SystemExit(f"{TITLE} moved")
    w.edit(TITLE, new, SUMMARY)
    assert (w.read(TITLE) or "") == new
    print(f"  wrote {TITLE}")


if __name__ == "__main__":
    main()
