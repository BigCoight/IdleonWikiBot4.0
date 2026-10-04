"""Publish W25's calculator templates and the cauldron articles (the maintainer's go, 2026-10-04).

Each page is written only if its live revision is the one its draft was built
on; the step-2 drafts also carry the live text they were built from, which must
still match. Order: step 1, the editors' templates, the cauldron articles (their
cauldDiv gone, so Common.js cannot reach the new bubbles), then Template:Bubble.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
WIKI = HERE.parents[2] / "wiki"
D = HERE / "drafts"
SUMMARY = "W25: the calculator on the GameCalculator gadget (one edit; parameters unchanged)"
PLAN = [
    ("Template:ItemStampBonus", 95081, WIKI / "Template_ItemStampBonus.wiki", None),
    ("Template:ItemStatueBonus", 95082, WIKI / "Template_ItemStatueBonus.wiki", None),
    ("Template:ItemGoldenFoodBonus", 95083, WIKI / "Template_ItemGoldenFoodBonus.wiki", None),
    ("Template:Boxdata", 60609, HERE / "Template_Boxdata.draft.wiki", HERE / "Template_Boxdata.live-60609.wiki"),
    *[(f"Template:{n}", rev, D / f"Template_{n}.wiki", D / f"Template_{n}.live-{rev}.wiki")
      for n, rev in (("Talent", 82569), ("FamilyBonus", 78381), ("Guildbonus", 68388), ("Prayer", 72481),
                     ("Stampdata", 91244), ("FarmUpg", 83817))],
    *[(f"Alchemy/{c}", rev, D / f"Alchemy_{c.replace(' ', '_')}.wiki", D / f"Alchemy_{c.replace(' ', '_')}.live-{rev}.wiki")
      for c, rev in (("Power Cauldron", 98516), ("Quicc Cauldron", 98517), ("High-IQ Cauldron", 98518), ("Kazam Cauldron", 98519))],
    ("Template:Bubble", 91713, D / "Template_Bubble.wiki", D / "Template_Bubble.live-91713.wiki"),
]
LOCAL = {"Template:ItemStampBonus": WIKI / "Template_ItemStampBonus.wiki",
         "Template:ItemStatueBonus": WIKI / "Template_ItemStatueBonus.wiki",
         "Template:ItemGoldenFoodBonus": WIKI / "Template_ItemGoldenFoodBonus.wiki"}


def norm(text: str) -> str:
    return text.replace("\r\n", "\n").rstrip("\n")


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    revisions = wiki.revisions([title for title, *_ in PLAN])
    for title, base, _draft, built_on in PLAN:
        if revisions[title].revid != base:
            raise SystemExit(f"{title} moved from {base} to {revisions[title].revid}; nothing written")
        if built_on is not None and norm(wiki.read(title) or "") != norm(built_on.read_text(encoding="utf-8")):
            raise SystemExit(f"{title}: live text differs from the text its draft was built on; nothing written")
    wiki.log_in(*upload.credentials(None, None))
    for title, base, draft, _ in PLAN:
        if wiki.revisions([title])[title].revid != base:
            raise SystemExit(f"{title} moved while publishing; stopped before it")
        summary = SUMMARY if title.startswith("Template:") else \
            "W25: the settings box as GameCalculator page fields (the cauldron's bubbles read them); one edit"
        wiki.edit(title, draft.read_text(encoding="utf-8"), summary)
        saved = wiki.read(title) or ""
        if norm(saved) != norm(draft.read_text(encoding="utf-8")):
            raise SystemExit(f"{title}: saved text differs from the draft")
        if title in LOCAL:
            LOCAL[title].write_text(norm(saved) + "\n", encoding="utf-8", newline="\n")
        print("saved", title, wiki.revisions([title])[title].revid)


if __name__ == "__main__":
    main()
