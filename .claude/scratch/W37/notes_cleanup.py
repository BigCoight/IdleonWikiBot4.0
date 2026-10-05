"""Remove from Data:Talent notes the Max and Source values the game now supplies.

A talent card shows the highest level a talent book gives and the game's own
sources; a note keeps only what the game does not hold. Each targeted field is
removed from its `TalentNote` call, and a call left with no field is removed
whole. Built on the live page, every target asserted to occur exactly once,
saved on the revision read just before; the saved text is written back to the
local copy. Without --write it prints the diff and writes nothing.

    python .claude/scratch/W37/notes_cleanup.py [--write]
"""

from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TITLE = "Data:Talent notes"
LOCAL = ROOT / "wiki" / "Data_Talent_notes.wiki"
SUMMARY = "Max levels and sources the talent cards now take from the game removed; notes keep what the game does not say"
#: Talents whose Max is the highest level the game's books give (28 of the 29
#: with a book; Toilet Paper Postage's cap is raised by a bubble, so its note stays).
MAX = [
    "Action Frenzy", "Attacks On Simmer", "Beginner Best Class", "Bored To Death", "Boss Battle Spillover",
    "Cardiovascular!", "Cash Money", "Crystals 4 Dayys", "Dummy Thicc Stats", "Dungeonic Damage",
    "Exp Converter", "Filthy Damage", "Frothy Malk", "Just Exp", "Mega Crit", "Milkyway Candies",
    "Monolithialism", "Printer Sampling", "Pulsation", "Quest Chungus", "Rando Event Looty", "Roll Da Dice",
    "Shrine Architect", "Stonks!", "Studious Quester", "Supersource", "Tick Tock", "Will Of The Eldest",
]
#: Talents whose Source only restates the game's: the Flurbo Shop's books, the
#: quests that give one, the monsters that drop one, the weekly boss's shop.
SOURCE = [
    "Action Frenzy", "Dungeonic Damage", "Mega Crit", "Milkyway Candies", "Supersource",
    "Crystals 4 Dayys", "Monolithialism", "Printer Sampling", "Shrine Architect", "Stonks!",
    "Studious Quester", "Will Of The Eldest",
    "Cash Money", "Quest Chungus",
    "Bored To Death", "Boss Battle Spillover",
]


def cleaned(text: str) -> str:
    for name in sorted(set(MAX) | set(SOURCE)):
        start = text.find("{{TalentNote|" + name + "\n")
        assert start >= 0 and text.count("{{TalentNote|" + name + "\n") == 1, name
        end = text.index("\n}}", start) + 3
        lines = text[start:end].split("\n")
        drop = {"|max=" if name in MAX else None, "|source=" if name in SOURCE else None} - {None}
        for field in drop:
            found = [line for line in lines if line.startswith(field)]
            assert len(found) == 1, (name, field)
        kept = [line for line in lines if not any(line.startswith(field) for field in drop)]
        block = "\n".join(kept)
        if len(kept) == 2:  # the name and the closing braces: nothing left to say
            tail = end + 1 if text[end:end + 1] == "\n" else end
            text = text[:start] + text[tail:]
        else:
            text = text[:start] + block + text[end:]
    return text


def main() -> int:
    w = Wiki(DEFAULT_API)
    base = w.revisions([TITLE])[TITLE]
    assert base is not None
    live = (w.read(TITLE) or "").replace("\r\n", "\n")
    new = cleaned(live)
    for line in difflib.unified_diff(live.split("\n"), new.split("\n"), "live", "cleaned", lineterm="", n=0):
        print(line)
    print(f"revid {base.revid} by {base.user}; TalentNote calls {live.count('{{TalentNote|')} -> {new.count('{{TalentNote|')}; "
          f"max= {live.count(chr(10) + '|max=')} -> {new.count(chr(10) + '|max=')}; "
          f"source= {live.count(chr(10) + '|source=')} -> {new.count(chr(10) + '|source=')}")
    if "--write" not in sys.argv:
        return 0
    w.log_in(*upload.credentials(None, None))
    if w.revisions([TITLE])[TITLE].revid != base.revid:
        raise SystemExit(f"{TITLE} moved since it was read")
    w.edit(TITLE, new, SUMMARY)
    saved = (w.read(TITLE) or "").replace("\r\n", "\n")
    assert saved.rstrip("\n") == new.rstrip("\n"), "saved text differs"
    LOCAL.write_text(saved, encoding="utf-8")
    print(f"wrote {TITLE}: revid {w.revisions([TITLE])[TITLE].revid}; local copy synced")
    return 0


if __name__ == "__main__":
    sys.exit(main())
