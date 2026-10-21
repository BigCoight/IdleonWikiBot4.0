"""The sandbox pass for the new game sections, through core.app.publish.

Without a flag: builds every draft (the page drafts in new/, the gadget, the data pages
built from 1.23) against the live text and writes the Changes page's text to
changes.wiki; sends nothing. With --sandbox (after the maintainer's go): logs in and writes
the sandbox copies and the Changes page under User:<account>/sandbox/Game Sections/.
"""
import json
import sys
from pathlib import Path

from idleonwikibot.core.app import publish
from idleonwikibot.core.wiki import data_pages, upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version

HERE = Path(__file__).parent
LABEL, BATCH = "Game Sections", "pages"
ROOT = HERE.parents[2]
SUBJECTS = ("Farming", "Summoning", "Caverns", "CoralReef", "PortalRequirements", "Bonuses")
GADGET = ("MediaWiki:Gadget-GameCalculator.js", ROOT / ".claude/context/state/mediawiki/Gadget-GameCalculator.js")


def file_of(title: str) -> str:
    return title.replace(":", "_").replace("/", "_").replace(" ", "_") + ".txt"


def plan(wiki: Wiki) -> publish.Plan:
    found = publish.Plan(batch=BATCH, label=LABEL)
    titles = json.loads((HERE / "titles.json").read_text(encoding="utf-8"))
    for title in titles:
        found.drafts.append(publish.Draft(title=title, new=(HERE / "new" / file_of(title)).read_text(encoding="utf-8"),
                                          old=wiki.read(title)))
    found.drafts.append(publish.Draft(title=GADGET[0], new=GADGET[1].read_text(encoding="utf-8"), old=wiki.read(GADGET[0])))
    source = Source.for_version(Version("1.23"))
    for cls in data_pages.declared():
        if cls.__name__ in SUBJECTS:
            page = cls(source, "1.23").page()
            found.drafts.append(publish.Draft(title=page.title, new=page.text, old=wiki.read(page.title), json=True))
    return found


if __name__ == "__main__":
    wiki = Wiki(DEFAULT_API)
    if "--sandbox" in sys.argv:
        wiki.log_in(*upload.credentials(None, None))
    built = plan(wiki)
    text = publish.change_list_text(built, wiki.account or "BigCoight")
    (HERE / "changes.wiki").write_text(text, encoding="utf-8")
    for draft in built.drafts:
        lines = publish.changed_lines(draft)
        print(f"{draft.title}: -{sum(1 for k, _ in lines if k == '-')} +{sum(1 for k, _ in lines if k == '+')}")
    if "--sandbox" in sys.argv:
        publish.write_sandbox(wiki, built, HERE / "record")
