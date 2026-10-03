"""Builds Module:GameTable/titles.json: the default title for each bot table
drawn without a caption, keyed "<module>|<table name>" (a board's id).

Each title is the article's own heading over the table (title_rows.json,
from probe_names.py and the articles), reworded where that heading names
something else or one page's range (REWORD), named from the game's screen
where the article has no heading (NAMED), and one wildcard key for tables
named per tab, per period or per colour (PATTERNS).
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
SKIP = {"Caverns|drawn", "Events|nil", "Alchemy|nil", "Construction|nil", "Obols|nil",  # titled in their modules
        "CoralReef|levels"}  # a table inside a card
REWORD = {
    "Research|lenses": "Lenses", "Dungeons|ranks": "Dungeon Ranks", "SailingShips|islands": "Islands",
    "Skilling|fish": "Fish", "PostOffice|streaks": "Order Streaks", "JellyOperator|tiers": "Upgrade Tiers",
    "Gaming|mutations": "Mutations", "Button|presses": "Button Presses", "Breeding|upgrades": "Upgrades",
    "Farming|marketCalc": "Day Market Calculator", "Breeding|hearts": "Breedability",
}
NAMED = {
    "AtomCollider|atoms": "Atoms", "CoralReef|kid": "Coral Kid Upgrades", "EventShop|shop": "Event Shop",
    "LegendTalents|talents": "Legend Talents", "SaltLick|upgrades": "Salt Lick Upgrades",
    "ZenithMarket|purchases": "Zenith Market", "Bosses|spawns": "Spawn Schedule", "SetTable|set": "Set Pieces",
    "UpgradeVault|glimbo": "Glimbo's Swap Meet", "Dungeons|talents": "Talent Books", "Dungeons|gear": "Equipment",
    "Forging|cardChances": "Card Chances", "Forging|cardMultipliers": "Card Multipliers", "Forging|cardTabs": "Card Tabs",
}
PATTERNS = {
    "LimitedSpecials|period *": "Limited Specials", "Arcade|bucket*": "Bucket Rewards",
    "Killroy|skull-shop-*": "Skull Shop", "Gaming|superbits-*": "Superbits", "Summoning|*Battles": "Battles",
}
COVERED = ("LimitedSpecials|period ", "Arcade|bucket", "Killroy|skull-shop-", "Gaming|superbits-", "Forging|card")

titles = {}
for _title, keys, heading, _page in json.load(open(HERE / "title_rows.json", encoding="utf-8")):
    for key in keys:
        if key in SKIP or key.startswith(COVERED) or key.endswith("Battles"):
            continue
        titles[key] = REWORD.get(key) or NAMED.get(key) or heading
titles.update(NAMED)
titles.update(PATTERNS)
missing = [k for k, v in titles.items() if not v]
if missing:
    raise SystemExit(f"no title for {missing}")
(HERE / "titles.json").write_text(json.dumps(dict(sorted(titles.items())), indent="\t", ensure_ascii=False) + "\n",
                                  encoding="utf-8", newline="\n")
print(len(titles), "titles")
