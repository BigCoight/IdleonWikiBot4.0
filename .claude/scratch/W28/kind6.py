"""W28's sixth kind: the Minigames bonus tables drawn from data (GitHub issue #3).

`render_drafts.py --kind 6` and `publish_kind.py 6 ...` read this. Nothing here
is sent to the wiki. Module:Minigames and Data:Minigames Notes are new pages:
their drafts are the local copies under wiki/.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.wiki.subjects import minigames

WIKI = Path(__file__).resolve().parents[3] / "wiki"

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {}

#: New pages: title -> the local draft.
NEW_PAGES = {
    "Module:Minigames": WIKI / "Module_Minigames.lua",
    "Data:Minigames Notes": WIKI / "Data_Minigames_Notes.wiki",
}

HOOPS_OLD = """{| class="wikitable"
|+
!Bonus
!Per Level
!
|-
|DMG
| +1%
| +{1 per level}% Damage to Monsters
|-
|COIN
| +1%
| +{1 per level}% Coins dropped by monsters
|-
|EXP
| +1%
| +{1 per level}% Class EXP when killing monsters
|-
|SKILL
| +1%
| +{1 per level}% Efficiency for all Skills, like Mining and Choppin!
|}"""
DARTS_OLD = """{| class="wikitable"
|+
!Bonus
!Per Level
!
|-
|DMG
| +1%
| +{1 per level}% Extra Damage Against Monsters!
|-
|TALENT
| +1
| +{1 per level} Talent PTS for the first page!
|-
|VAULT
| +.01
|All Vault upgrades are {1 + 0.01 per level}x Cheaper!
|-
|SPEED
| +1%
| +{1 per level}% Movement Speed, so you can run faster!
|}"""

#: Article -> its replacements (the Darts gameplay tables stay: W30's).
ARTICLES = {
    "Minigames": [(HOOPS_OLD, "{{#invoke:Minigames|hoops}}"), (DARTS_OLD, "{{#invoke:Minigames|darts}}")],
}

PAGES = {
    "Minigames": ("Module:Minigames", minigames.minigames_data),
}

MODULES = [
    ("Module:Minigames", "New: the Hoops and Darts bonus tables, each row with a level box, its bonus and its costs."),
]
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {}
