"""Draws the generated text-against-effect note under Sailing's artifact bonus and Divinity's blessing.

Dry run by default: prints each module's diff against the live page. ``--upload``
saves, revision-guarded, renders the article's call on the saved module (restoring
the live text if it errors or lacks the note), and writes the saved text back to
the local copy. Send after the data pages: the note reads their new field.
"""

from __future__ import annotations

import difflib
import re
import sys

from idleonwikibot.core.wiki import handover, upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

SAILING_OLD = """                        page = 'Data:Sailing Notes',
                        template = 'TableNote',
                    },
                },
            },
        },
        {
            kind = 'spread',
            id = 'form',"""
SAILING_NEW = """                        page = 'Data:Sailing Notes',
                        template = 'TableNote',
                    },
                },
            },
            under = { { kind = 'plain', field = 'effectNote', small = true, italic = true } },
        },
        {
            kind = 'spread',
            id = 'form',"""
DIVINITY_OLD = "            fill = { ['{'] = { kind = 'perLevel', field = 'blessing_curve' } },\n"
DIVINITY_NEW = DIVINITY_OLD + "            under = { { kind = 'plain', field = 'blessing_note', small = true, italic = true } },\n"

EDITS = {
    "Module:SailingShips": ([(SAILING_OLD, SAILING_NEW, 1)], "Sailing", "{{#invoke:SailingShips|artifacts}}",
                            "at most 4 from this artifact",
                            "Artifacts: the game's own limit on an artifact's bonus shown under it"),
    "Module:Divinity": ([(DIVINITY_OLD, DIVINITY_NEW, 2)], "Divinity", "{{#invoke:Divinity|divines}}",
                        "scales it by 0.1 to 1.8",
                        "Blessings: the game's scaling of a blessing shown under it"),
}


def revid(w: Wiki, title: str) -> dict:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def main(send: bool) -> None:
    w = Wiki(DEFAULT_API)
    if send:
        w.log_in(*upload.credentials(None, None))
    for title, (swaps, page, call, expect, summary) in EDITS.items():
        base = revid(w, title)
        live = w.read(title)
        new = live
        for old, replacement, count in swaps:
            assert new.count(old) == count, (title, old[:60], new.count(old))
            new = new.replace(old, replacement)
        print(f"#### {title} (rev {base['revid']}, last {base['user']})")
        print("".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), "live", "new", n=1)))
        if not send:
            continue
        if revid(w, title)["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved")
        w.edit(title, new, summary)
        # TemplateSandbox answers 520 for a module title, so the render is checked on the saved module.
        rendered = w._call({"action": "parse", "format": "json", "title": page, "text": call, "prop": "text",
                            "disablelimitreport": "1"})["parse"]["text"]["*"]
        errors = len(re.findall(r'class="(?:error|scribunto-error)', rendered))
        print(f"render on {page}: errors {errors}, note shown {expect in rendered}, <pre {rendered.count('<pre')}")
        if errors or expect not in rendered:
            w.edit(title, live, "Undo the note line: its render failed")
            raise SystemExit(f"{title}: render check failed, live text restored")
        handover.save_local(title, w.read(title))
        print(f"saved {title}")


if __name__ == "__main__":
    main("--upload" in sys.argv)
