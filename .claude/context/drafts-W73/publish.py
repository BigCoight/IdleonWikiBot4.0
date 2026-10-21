"""Publish the new game sections, stage by stage, with the maintainer's go.

Each page is rebuilt on its live text (build_drafts.CHANGES, every replacement exactly once),
its revision re-read and refused if it moved, saved, read back, its render scanned, and a
handed-over page's saved text kept in wiki/. Data pages go through wiki-update --only, which
renders their readers first. The run stops at the first failure.

    python publish.py 1 2 3 4     the stages to run, in order
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_drafts import CHANGES, GAMETABLE_FORMULA  # noqa: E402,F401  (CHANGES reads it)

from idleonwikibot.core.wiki import handover, upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).parents[3]
PY = sys.executable
GADGET = ROOT / ".claude/context/state/mediawiki/Gadget-GameCalculator.js"
WORLDS = ("Blunder Hills", "Yum-Yum Desert", "Frostbite Tundra", "Hyperion Nebula", "Smolderin' Plateau",
          "Spirited Valley", "Shimmerfin Deep")
STAGES = {
    "1": ["Module:GameTable", "Module:GameTable/doc", "Module:Max Level", "MediaWiki:Gadget-GameCalculator.js"],
    "2": ["Farming", "Summoning", "Caverns", "CoralReef", "PortalRequirements", "Bonuses"],
    "3": ["Module:Caverns", "Module:CoralReef", "Module:PortalRequirements",
          "Template:PortalRequirementsTable/head", "Template:PortalRequirementsTable/row"],
    "4": ["Farming", "Summoning", "Coral Kid", "The Beanstalk", *WORLDS],
}
SUMMARIES = {
    "Module:GameTable": "Calculator fields worked out from the page's inputs (formulaField, calculator)",
    "Module:GameTable/doc": "Document formulaField and calculator",
    "Module:Max Level": "A source that grows with something other than its level; a total row's name",
    "MediaWiki:Gadget-GameCalculator.js": "A field that is no number shows its nan-text",
    "Module:Caverns": "Gambit bonuses at the Total Gambit Points typed above the table",
    "Module:CoralReef": "Singularity Mode upgrades table and the Transmute calculator",
    "Module:PortalRequirements": "Portal tables name the characters a lock needs",
    "Template:PortalRequirementsTable/head": "Characters column",
    "Template:PortalRequirementsTable/row": "Characters column: how many characters must clear the area first",
    "Farming": "Exotic Market weekly purchases and every source raising them, from the game",
    "Summoning": "Summoning Doublers: every source, from the game",
    "Coral Kid": "Singularity Mode upgrades and the Transmute calculator, from the game",
    "The Beanstalk": "Golden Food Bonus: every source, from the game",
}
for world in WORLDS:
    SUMMARIES[world] = "Portal requirements of every map, from the game"


def revision(w: Wiki, title: str) -> dict:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def built(title: str, live: str) -> str:
    if title == "MediaWiki:Gadget-GameCalculator.js":
        return GADGET.read_text(encoding="utf-8")
    new = live
    for old, replacement in CHANGES[title]:
        if new.count(old) != 1:
            raise SystemExit(f"STOP {title}: {new.count(old)} matches for {old[:60]!r}")
        new = new.replace(old, replacement, 1)
    return new


MARKS = ('class="error"', "scribunto-error", "BAD NUMBER", "1 in INF", "<pre", "{{", "}}")


def marks(w: Wiki, title: str) -> dict[str, int] | None:
    """How often each sign of a broken render shows on the page; None for a module or script."""
    if title.startswith(("Module:", "MediaWiki:", "Template:")):
        return None
    html = w._call({"action": "parse", "format": "json", "page": title, "prop": "text"})["parse"]["text"]["*"]
    return {mark: html.count(mark) for mark in MARKS}


def scanned(before: dict[str, int] | None, after: dict[str, int] | None, title: str) -> None:
    if before is None or after is None:
        return
    worse = {mark: (before[mark], after[mark]) for mark in MARKS if after[mark] > before[mark]}
    if worse:
        raise SystemExit(f"STOP {title}: render shows more {worse}")
    print(f"    render: no new error marks {after}")


def page(w: Wiki, title: str) -> None:
    base = revision(w, title)
    live = w.read(title)
    before = marks(w, title)
    new = built(title, live)
    if new == live:
        print(f"  {title}: already as drafted"); return
    if revision(w, title)["revid"] != base["revid"]:
        raise SystemExit(f"STOP {title} moved")
    w.edit(title, new, SUMMARIES[title])
    saved = w.read(title)
    if saved.rstrip() != new.rstrip():
        raise SystemExit(f"STOP {title}: the saved text is not the draft")
    print(f"  {title}: saved over {base['revid']} (last by {base['user']})")
    try:
        handover.save_local(title, saved)
    except handover.NotHandedOver:
        pass
    scanned(before, marks(w, title), title)


def data(subject: str) -> None:
    title = f"Module:{subject}/data.json"
    argv = [PY, "-m", "idleonwikibot", "wiki-update", "--version", "1.23", "--only", f"Module:{subject}/",
            "--include", title, "--upload"]
    done = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True)
    print(done.stdout[-1500:])
    if done.returncode != 0:
        raise SystemExit(f"STOP {title}: wiki-update exit {done.returncode}\n{done.stderr[-1500:]}")


if __name__ == "__main__":
    w = Wiki(DEFAULT_API)
    w.log_in(*upload.credentials(None, None))
    for stage in sys.argv[1:]:
        print(f"== stage {stage}")
        for one in STAGES[stage]:
            data(one) if stage == "2" else page(w, one)
