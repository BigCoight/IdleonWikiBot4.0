"""Read-only: the three modules whose declared tables leave functions in Lua, cut to
those functions from their live text, written to kept_<Name>.lua beside this file.

    python .claude/scratch/W34/kept_modules.py

Each keeps its header's data and notes lines, says which tables are declared,
and says why each kept function is not; publish_batch.py finish saves these in
place of a pointer.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
w = Wiki(DEFAULT_API)


def cut(text: str, start: str, end: str) -> str:
    """The text without the run from the line starting `start` to the line before the one starting `end`."""
    at = text.index(start)
    stop = text.index(end, at)
    return text[:at] + text[stop:]


def header(text: str, new: str) -> str:
    """The module with its opening comment block replaced."""
    body = text[text.index("\nlocal data"):]
    return new.rstrip("\n") + "\n" + body


weekly = w.read("Module:WeeklyBattles") or ""
weekly = cut(weekly, "function p.tasks(frame)", "-- {{WeeklyBoss/Req}}'s keys")
weekly = cut(weekly, "--- The Trophies each difficulty pays", "--- Every boss as its {{WeeklyBoss}} box")
weekly = cut(weekly, "--- Which item a week's pick can be", "return p")
weekly = header(weekly, """-- Draws Weekly Battles' boss boxes and UI skins from the data IdleonWikiBot publishes.
--
-- The data lives at Module:WeeklyBattles/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Weekly Battles Notes (see Template:TableNote).
--
-- The tasks, actions, Trophies and items are declared on the data page and
-- drawn by Module:GameTable (#invoke:GameTable|table|WeeklyBattles|<table>).
-- These two stay here, being no table rows:
-- p.bosses  every boss as its {{WeeklyBoss}} box, one tab each (a tabber)
-- p.ui      the shop's UI skins, {{UI/row}} each, under {{UI/header}}
""")
# What the kept functions no longer use.
weekly = re.sub(r"\n-- An action's amount: .*?\nend\n", "\n", weekly, flags=re.S)
(HERE / "kept_WeeklyBattles.lua").write_text(weekly, encoding="utf-8")

guilds = w.read("Module:Guilds") or ""
guilds = cut(guilds, "--- caption=: every guild bonus in the game's order.", "return p")
guilds = header(guilds, """-- Draws the guild bonuses' calculator boxes from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Guilds/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Guilds Notes (see Template:TableNote).
--
-- The bonuses' summary, the tasks and the Giftbox are declared on the data page
-- and drawn by Module:GameTable (#invoke:GameTable|table|Guilds|<table>). This
-- stays here, being no table rows:
-- p.bonuses   every guild bonus as a {{guildbonus}} box (its calculator);
--             raw=1 returns the calls unexpanded. The box's form is the name of
--             a calculator function in MediaWiki:Common.js; the game's own
--             function is drawn, and a bonus the game computes another way
--             (Bonus GP for small guilds, form=special1) keeps the wiki's.
""")
guilds = guilds.replace("local PerLevel = require('Module:PerLevel')\n", "")
(HERE / "kept_Guilds.lua").write_text(guilds, encoding="utf-8")

coral = w.read("Module:CoralReef") or ""
coral = cut(coral, "-- Fish i is drawn by the game", "-- A coral's levels and what each unlocks")
coral = header(coral, """-- Draws the Coral Reef's corals from the data IdleonWikiBot publishes.
--
-- The data lives at Module:CoralReef/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation. The wiki's own facts
-- (the corals' names: the game draws corals only as pictures) live on
-- Data:Coral Reef Notes (see Template:TableNote).
--
-- The fish, Coral Kid and Dancing Coral tables are declared on the data page
-- and drawn by Module:GameTable (#invoke:GameTable|table|CoralReef|<table>).
-- This stays here, a table being drawn inside each of its cells:
-- p.corals  the reef's corals: coral, bonus (Pillar's and Anemone's level lists
--           folded inside it), most levels, first cost, cost growth, the next
--           level's cost at the coral's level box
""")
# The corals' picture names, kept from the fish's lines.
coral = coral.replace("-- A coral's levels and what each unlocks", "-- Coral i is drawn as the reef's picture of it: "
                      "the wiki's file of it, by i.\nlocal CORAL_FILES = { [0] = 'Brain Coral.png', [2] = 'Anemone "
                      "Coral.png', [3] = 'Pillar Coral.png',\n    [4] = 'Paragorgia Coral.png' }\n\n"
                      "-- A coral's levels and what each unlocks", 1)
(HERE / "kept_CoralReef.lua").write_text(coral, encoding="utf-8")
for name in ("WeeklyBattles", "Guilds", "CoralReef"):
    # The revision each was cut from: the finish refuses a page that has moved since.
    revid = w.revisions([f"Module:{name}"])[f"Module:{name}"].revid
    (HERE / f"kept_{name}.rev").write_text(str(revid), encoding="utf-8")
    print(name, len((HERE / f"kept_{name}.lua").read_text(encoding="utf-8")), "bytes, cut from rev", revid)
