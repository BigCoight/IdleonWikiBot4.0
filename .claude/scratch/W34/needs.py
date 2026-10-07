"""Read-only: each T.draw call's needs beyond the agreed column kinds.

The automatic labels (classify.py) are mapped to needs; OVERRIDE holds the
calls read by hand. Writes needs.json and prints one line per call."""
from __future__ import annotations

import collections
import json
from pathlib import Path

HERE = Path(__file__).parent

NEEDS = {
    "P": "a value worked out in Python (a prefix or suffix, fixed decimals, a range, a duration, a word)",
    "C1": "a quantity with its item or unit picture in one cell (1.25 Kx Platinum Bar)",
    "C2": "a text with its cost lines in the same cell",
    "C3": "a text whose marks are filled from other fields, or with a further line under it",
    "C4": "a picture with its name or a link in one cell",
    "L": "a list of values in one cell",
    "T": "another wiki template or parser function in a cell (ClassIcon, TalentIcon, Enemy, Autolink, "
         "Icons, Spice, Tooltip, SecondsToTime, Lab Rotation, simple-tooltip)",
    "G": "group heading rows",
    "R": "entries side by side (perRow)",
    "N": "a note field used as data (a picture name, a mark, a colour) or a cell filled from notes",
    "S": "rows or columns worked out from the article's arguments",
    "X": "stays Lua: Cargo, an editors' row template, or a page's machinery",
}

COVERED = {"amount", "field", "exact", "picture", "text", "item", "text+perLevel", "chance", "link", "costs",
           "name", "area", "notes", "perLevel", "amount+exact", "exact+picture", "perLevel+exact"}

# Calls read by hand: "<Module>:<line>" -> needs (replacing the automatic ones).
OVERRIDE = {
    "Alchemy:127": ["L", "N"], "Alchemy:179": ["S", "L"], "Alchemy:186": ["S", "L"],
    "Alchemy:252": ["N"], "Alchemy:278": ["T", "L", "C3"], "Alchemy:342": ["L", "P", "N"],
    "Alchemy:465": ["L"], "Alchemy:532": ["C3"],
    "Anvil:233": ["L", "C1", "T"],
    "Arcade:153": ["P"], "Arcade:216": ["T", "P"], "Arcade:253": ["C1"], "Arcade:322": ["L", "P"],
    "AtomCollider:63": ["N", "C1", "G"],
    "Beanstalk:35": [],
    "Bestiary:305": ["X"],
    "BigFish:45": ["C3"],
    "BirthdayCard:24": ["C1"],
    "Bonuses:318": ["X", "G"], "Bonuses:327": ["X", "G"],
    "Bosses:293": [], "Bosses:337": [],
    "Breeding:65": ["L"], "Breeding:215": ["C1", "C2"], "Breeding:238": ["C4", "P"], "Breeding:252": ["P"],
    "Breeding:279": ["L", "G", "P"],
    "Bubba:65": ["C2", "C3"],
    "Button:55": ["C3", "P"],
    "CardPack:66": ["L", "N"], "CardPack:125": ["N", "P"],
    "CardTable:158": ["X"],
    "Caverns:87": ["R"], "Caverns:111": ["R"], "Caverns:139": ["S", "R"], "Caverns:434": ["S", "G"],
    "Caverns:625": ["C1", "P", "G", "N"], "Caverns:757": ["P", "G"], "Caverns:791": ["C4", "G"],
    "Caverns:942": ["N", "G"],
    "Clamworks:46": ["P"], "Clamworks:99": ["C2", "C3"],
    "Classes:58": ["T", "C3"], "Classes:93": ["P"], "Classes:107": ["C4"],
    "Colosseum:77": ["C1", "L"], "Colosseum:104": ["P", "N"],
    "Construction:44": ["G"], "Construction:61": ["G"], "Construction:81": ["P"], "Construction:145": ["P"],
    "Construction:170": ["C1"], "Construction:194": ["L"], "Construction:233": ["C1"],
    "Cooking:91": ["L", "G"], "Cooking:125": ["C4"], "Cooking:156": ["T", "N", "P"],
    "CoralReef:99": ["C3"], "CoralReef:121": ["L"], "CoralReef:169": [],
    "Divinity:77": ["C3"],
    "Dungeon:100": ["P"], "Dungeon:115": ["P"], "Dungeon:157": ["L"], "Dungeon:172": ["C1"],
    "Dungeons:66": ["P"], "Dungeons:84": ["L"], "Dungeons:122": ["T", "P"], "Dungeons:137": ["P"],
    "Enemy:501": ["X"], "Enemy:585": ["X", "G"], "Enemy:342": ["X", "G"],
    "Events:178": ["L", "C1"], "Events:230": ["T"], "Events:336": [], "Events:202": ["G"],
    "EventShop:81": ["T"],
    "Farming:44": ["C4"], "Farming:109": ["P"], "Farming:148": ["C4", "P"], "Farming:210": ["L", "R", "G"],
    "Farming:236": ["X", "R", "G"], "Farming:266": ["P"],
    "Forging:66": ["P", "G"], "Forging:105": ["G"], "Forging:75": ["G"],
    "Gallery:34": ["P"], "Gallery:45": ["P"],
    "Gaming:116": ["C4", "P"], "Gaming:183": ["C4", "R"], "Gaming:216": [], "Gaming:238": ["P"],
    "Gaming:247": ["P"],
    "Grimoire:37": ["P", "C1"],
    "Guilds:74": ["P"],
    "ItemTable:168": ["X"], "ItemUsedIn:321": ["X"],
    "JellyOperator:144": ["L", "C3"],
    "Killroy:243": ["C3", "P", "N"], "Killroy:283": ["T", "R", "G"],
    "Laboratory:38": ["P"], "Laboratory:103": ["P", "L", "C1", "T"], "Laboratory:118": ["P", "L", "C1", "T"],
    "LegendTalents:85": ["C3"],
    "LimitedSpecials:135": ["T", "P"],
    "Mechanics:56": ["T"], "Mechanics:73": ["P"],
    "Minehead:57": ["C2", "C3"], "Minehead:100": ["C3"],
    "Minigames:38": ["C2", "C3"],
    "Orion:41": ["C2", "C3"], "Orion:56": ["C3"],
    "Poppy:38": ["C2", "C3"], "Poppy:60": ["C3"], "Poppy:78": ["C2", "C3"],
    "PostOffice:94": ["C3"],
    "QuestItems:67": ["X"],
    "RandomEvents:32": ["L", "C1"],
    "RoyalArmory:105": [], "RoyalArmory:124": ["P"], "RoyalArmory:183": ["C3"],
    "RoyalGuardian:46": ["C1", "C3"],
    "SailingShips:154": ["L"], "SailingShips:242": ["P"], "SailingShips:254": ["P"], "SailingShips:266": [],
    "SaltLick:35": ["C3"],
    "SetBonuses:42": ["L"], "SetTable:82": ["X", "G"],
    "Skilling:61": ["L"], "Skilling:96": ["C1"], "Skilling:110": ["C1", "T"],
    "SkillMastery:177": ["P"], "SkillMastery:276": ["L", "R", "G"],
    "Sneaking:138": ["L", "G", "T"], "Sneaking:347": ["P"],
    "Spelunking:184": [], "Spelunking:351": ["X", "T", "G"], "Spelunking:447": ["G"], "Spelunking:466": [],
    "Spelunking:509": ["P"], "Spelunking:560": ["C1", "P"],
    "StarSigns:129": ["T", "G"],
    "Summoning:99": ["X"],
    "SushiStation:135": ["C3"], "SushiStation:175": ["C3"],
    "Tasks:158": ["C1"], "Tasks:179": ["C1"], "Tasks:227": ["C1"], "Tasks:257": ["C1"],
    "Tesseract:67": ["C1", "C3"],
    "TheRift:52": ["P"], "TheRift:75": ["P"],
    "Tome:123": ["C4", "G"],
    "UpgradeVault:96": ["C3"],
    "WeeklyBattles:33": ["C3"], "WeeklyBattles:159": ["C1", "T"],
    "WindWalker:127": ["C1"],
    "Worship:52": ["C4", "P"], "Worship:72": ["P"], "Worship:94": ["L"], "Worship:112": [],
    "Worship:122": ["N"],
    "Cooking:30": [], "Obols:69": [], "ItemTable:168 ": [],
}


def automatic(call: dict) -> list[str]:
    found: set[str] = set()
    for column in call["columns"]:
        base = column["label"].removeprefix("spread of ")
        if base in COVERED:
            continue
        found.add("?")
    if "raw" in call["rowkeys"]:
        found.add("G")
    if "perRow" in call["options"]:
        found.add("R")
    return sorted(found)


def main() -> None:
    calls = json.load(open(HERE / "classified.json", encoding="utf-8"))
    tally: collections.Counter = collections.Counter()
    out = []
    for call in calls:
        key = f"{call['module']}:{call['line']}"
        needs = OVERRIDE.get(key)
        if needs is None:
            needs = automatic(call)
            if "raw" in call["rowkeys"] and "G" not in needs:
                needs.append("G")
        call["needs"] = sorted(set(needs))
        tally.update(call["needs"])
        out.append(call)
        print(f"{key:22} {call['function'].removeprefix('p.'):16} {','.join(call['needs']) or '-':12} "
              f"{'; '.join(c['id'] + '=' + c['label'] for c in call['columns'])[:120]}")
    json.dump(out, open(HERE / "needs.json", "w", encoding="utf-8"), indent=1)
    print()
    print(sum(1 for c in out if not c["needs"]), "calls need only the agreed kinds")
    for need, n in sorted(tally.items(), key=lambda kv: -kv[1]):
        print(f"{n:4d} {need}: {NEEDS.get(need, '(unread)')}")


if __name__ == "__main__":
    main()
