"""The Alchemy pages' tables onto Module:Alchemy (table_swap.py does the work).

- The four cauldron pages: each holds its cauldron's {{Bubble}} cards in a run;
  the call replaces the run. A card's notes are the editors'. The Quick Look,
  which BubbleQuickLook read from those cards, is drawn by the module too.
- Alchemy: the Liquid Shops and the Sigils are compared row by row; the charge
  requirements, the purchase costs and chances and the Level Up Gift are figures
  the module computes from the game, replaced whole. The gift's notes that the
  drawn conditions do not already say are carried by name below.
- Alchemy/Vials: the vials and the vial levels, replaced whole; the editors' two
  vial notes and the level colours' names are carried by name below. The old
  rows' {{Usedin/datarow}} stores go with them: an item's use in a vial is on
  the item's page, from the bot's item data.

    python .claude/scratch/swap_alchemy.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
CAULDRONS = ("Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "Kazam Cauldron")
PARAMS = ["number", "name", "bonus", "material1", "icon1", "spice1", "material2", "matType", "baseCost",
          "x1", "x2", "func", "notes"]
GAME = ["number", "name", "bonus", "material1", "icon1", "spice1", "material2", "matType", "baseCost", "x1", "x2", "func"]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))

#: The gift's notes that say more than the drawn conditions, by the band's first item.
GIFT_NOTES = {
    "StampA23": "Only source for this stamp",
    "StampC9": "Only source for this stamp",
    "Quest25": "Give some coins (random) or a very rare hat recipe",
}
#: The editors' notes on vials, beyond the game's text.
VIAL_NOTES = {
    "Skinny 0 Cal": "(Note: Applies to whole stack at time (a stack of 6 will count for 12 or 6, no in-between), "
                    "so deposit individually if you wish to reduce variance.)",
    "Poison Tincture": "[It will always give less then if you manually collected the traps though.]",
}
#: The wiki's names for the vial levels' colours.
COLOURS = ["Red", "Orange", "Yellow", "Green", "Cyan", "Blue", "Purple", "Silver", "Gold", "Aquamarine",
           "Rose Quartz", "Emerald", "Royal Rhodonite"]


def whole(page: str, marker: str, call: str, name: str, opener: str | None = None,
          carried: tuple[str, ...] = ()) -> Table:
    return Table(page, marker, "{{#invoke:Alchemy|" + call + "}}", name, "", [], [], call, opener=opener,
                 whole=True, carried=carried)


tables = []
for cauldron in CAULDRONS:
    # The cards sit in the div that gives the cauldron its colour; it stays.
    tables.append(Table(f"Alchemy/{cauldron}", '<div class="BubbleFlex', f"{{{{#invoke:Alchemy|bubbles|cauldron={cauldron}}}}}",
                        cauldron, "name", PARAMS, GAME, f"bubbles|cauldron={cauldron}|raw=1", template="Bubble",
                        region=True, strict=("icon1", "spice1"),
                        sandbox_context=('<div class="cauldDiv">', "</div></div>")))
    # BubbleQuickLook reads the page's own {{Bubble}} cards, which the call replaces.
    tables.append(Table(f"Alchemy/{cauldron}", "{{#invoke:BubbleQuickLook|generateQuickLook}}",
                        f"{{{{#invoke:Alchemy|quickLook|cauldron={cauldron}}}}}", f"{cauldron} quick look", "", [], [],
                        f"quickLook|cauldron={cauldron}", literal=True))
SHOP = ["image", "name", "text", "cost", "note"]
for shop in (1, 2):
    tables.append(Table("Alchemy", f"Liquidshophead|Liquid Shop {shop}}}}}",
                        f"{{{{#invoke:Alchemy|shop|shop={shop}|caption=Liquid Shop {shop}}}}}", f"shop{shop}", "name", SHOP,
                        ["image", "name", "text", "cost"], f"shop|shop={shop}|caption=Liquid Shop {shop}",
                        opener="Alchemy/Liquidshophead", by_order=True, strict=("image", "name", "text", "cost")))
tables.append(Table("Alchemy", "!Sigil Name", "{{#invoke:Alchemy|sigils}}", "sigils", "name",
                    ["name", "costs", "effect"], ["name", "costs", "effect"], "sigils", strict=("name",)))
tables += [
    whole("Alchemy", "Charge Requirement for each bubble", "charge|caption=Charge Requirement for each bubble",
          "charge"),
    whole("Alchemy", "|+Water Costs", "shopCosts|item=Distilled Water|count=16|caption=Water Costs", "costs"),
    whole("Alchemy", "|+Bargain Tag Costs", "shopCosts|item=Bargain Tag|count=19|group=1|caption=Bargain Tag Costs",
          "costs"),
]
for kind in ("Mediocre", "Decent", "Grand"):
    tables.append(whole("Alchemy", f"|+{kind} Obol Costs", f"shopCosts|item={kind} Obols|caption={kind} Obol Costs",
                        "costs"))
    tables.append(whole("Alchemy", f"obolhead|{kind} Obols}}}}", f"shopOdds|item={kind} Obols|caption={kind} Obols",
                        "odds", opener="Alchemy/obolhead"))
tables += [
    whole("Alchemy", "obolhead|Weak UPG Stones}}", "shopOdds|item=Weak UPG Stone|caption=Weak UPG Stones", "odds",
          opener="Alchemy/obolhead"),
    whole("Alchemy", "levelupgifthead|", "gift|caption=Level up Gift drops", "gift", opener="Alchemy/levelupgifthead",
          carried=tuple(f"{{{{TableNote|gift|{key}|note={text}}}}}" for key, text in GIFT_NOTES.items())),
    whole("Alchemy/Vials", "vialshead|Vials}}", "vials|caption=Vials", "vials", opener="Alchemy/vialshead",
          carried=tuple(f"{{{{TableNote|vials|{key}|note={text}}}}}" for key, text in VIAL_NOTES.items())),
    whole("Alchemy/Vials", "|+Vials by Level", "vialLevels|caption=Vials by Level", "vialLevels",
          carried=tuple(f"{{{{TableNote|vialLevels|{at}|colorName={name}}}}}" for at, name in enumerate(COLOURS, 1))),
]


def named(text: str) -> str:
    """A name as the module's T.name writes one the game spells in capitals."""
    return " ".join(word[:1].upper() + word[1:] for word in text.lower().split(" "))


keys = {cauldron: [one["name"].replace("]", "²") for one in data["cauldrons"][cauldron]] for cauldron in CAULDRONS}
for shop in (1, 2):
    keys[f"shop|shop={shop}|caption=Liquid Shop {shop}"] = [
        str(one["index"] + 1) for one in data["shop"] if one["index"] // 9 + 1 == shop]
keys["sigils"] = [named(one["name"]) for one in data["sigils"]]
doc = "\n".join(
    [f"* <code>{cauldron}</code>: row = the bubble's name as the game writes it (ROID RAGIN); arguments are the "
     "card's own: <code>name</code>, <code>bonus</code>, <code>material1</code>, <code>icon1</code>, "
     "<code>spice1</code>, <code>material2</code>, <code>matType</code>, <code>baseCost</code>, <code>x1</code>, "
     "<code>x2</code>, <code>func</code>, <code>notes</code>" for cauldron in CAULDRONS]
    + ["* <code>shop1</code>, <code>shop2</code>: Liquid Shop 1 and 2; row = the purchase's number, 1 to 18 in the "
       "game's order (Liquid Shop 2 starts at 10); columns <code>image</code>, <code>name</code>, <code>text</code>, "
       "<code>cost</code>, <code>note</code>",
       "* <code>sigils</code>: row = the sigil's name (Big Muscle); columns <code>name</code>, <code>costs</code>, "
       "<code>effect</code>",
       "* <code>gift</code>: row = the item id of the band's first item (StampA23); columns <code>type</code>, "
       "<code>name</code>, <code>chance</code>, <code>condition</code>, <code>note</code>",
       "* <code>vials</code>: row = the vial's name (Skinny 0 Cal); <code>note</code> follows the game's text",
       "* <code>vialLevels</code>: row = the level, 1 to 13; <code>colorName</code> follows the level's picture"])
run("Alchemy", "Data:Alchemy Notes", tables, sys.argv[2], keys, notes_head("Alchemy", doc),
    str(ROOT / "wiki" / "Data_Alchemy_Notes.wiki"), "--go" in sys.argv)
