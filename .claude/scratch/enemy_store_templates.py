"""Write the EnemyData and EnemyDrops store templates from one list of columns each.

    python .claude/scratch/enemy_store_templates.py

The columns are the ones `Module:Enemy`'s `enemyArgs` and `dropArgs` pass; the
declare and the store are written from the same list so they cannot differ.
"""

from __future__ import annotations

import pathlib

WIKI = pathlib.Path("wiki")

ENEMY = ["Id", "Page", "PageKey", "Name", "TitledBy", "Skill", "Link", "Label", "Category", "World", "Area", "AreaKey", "AlsoAreas",
         "AlsoFound", "PlacedBy", "Speed", "Respawn", "Attack", "Health", "Defence", "Exp", "Accuracy5",
         "Accuracy100", "Defence0", "Scaled", "Coins", "Weakness", "CardItem", "CardName", "CardEffect",
         "CardChance", "Prev", "Next", "CrystalId", "CrystalPage", "CrystalAttack", "CrystalHealth",
         "CrystalDefence", "CrystalExp", "CrystalAccuracy5", "CrystalAccuracy100", "CrystalDefence0"]
ENEMY_TYPES = {"AlsoAreas": "List (;) of String", "AlsoFound": "Wikitext"}
DROPS = ["Source", "SourceKind", "Ordering", "Kind", "Class", "Item", "Name", "Tab", "Quantity", "Most", "Chance",
         "SubTable", "Rolls", "GateNpc", "GateQuest", "GateCondition", "GateText"]
DROP_TYPES = {"Ordering": "Integer", "GateText": "Wikitext"}

BOX = """{{MessageBox
| label = BOT
| class = warn
| title = This template stores bot-written data.
| content = %s
}}"""

ENEMY_DOC = """One row of the '''EnemyData''' Cargo table: one fighting monster.

Every value is the game's, from [[Module:Enemy/data.json]], except where
<code>PlacedBy</code> is <code>wiki</code>: the area, world and <code>AlsoFound</code>
of a monster the game places on no map are the wiki's answer.
[[Template:EnemyNote]] on the monster's article overrides those three.

Numbers are stored as the text the bot writes, not as Cargo numbers, so a
value such as 1e+19 reaches [[Template:Numdisplay]] in a form it takes.
<code>PageKey</code> and <code>AreaKey</code> are the page and area without
apostrophes, for matching."""

DROP_DOC = """One row of the '''EnemyDrops''' Cargo table: one drop, in the game's order.

* <code>SourceKind</code> <code>Enemy</code>: a monster's own drop; <code>Source</code> is the monster's id (<code>frogG</code>). <code>Kind</code> <code>Class</code> is a Master Class drop, the class in <code>Class</code>.
* <code>SourceKind</code> <code>Table</code>: a row of a shared table; <code>Source</code> is the table (<code>DropTable1</code>).
* <code>Kind</code> <code>SubTable</code>: the monster or table rolls the shared table <code>SubTable</code>, <code>Rolls</code> times.
* <code>Chance</code> is the row's own chance; a page multiplies a shared table's rows by the chance of reaching it.
* A quest gate is <code>GateNpc</code> and <code>GateQuest</code>; a condition the game's code sets is <code>GateCondition</code> or <code>GateText</code>."""


def template(table: str, columns: list[str], types: dict[str, str], caller: str, doc: str) -> str:
    declare = "{{#cargo_declare:_table=" + table + "\n" + "".join(
        f" |{column}={types.get(column, 'String')}\n" for column in columns) + "}}"
    stored = "{{#cargo_store:_table=" + table + "\n" + "".join(
        f" |{column}={{{{{{{column}|}}}}}}\n" for column in columns) + "}}"
    box = BOX % (f"Called by [[Module:Enemy]] from [[{caller}]], which reads [[Module:Enemy/data.json]]. "
                 f"The parameters are the '''{table}''' columns; renaming one means renaming it in the module too.")
    return f"<noinclude>\n{box}\n\n{doc}\n\n### Cargo Declare ###\n{declare}</noinclude>" \
           f"<includeonly>{stored}</includeonly>\n"


(WIKI / "Template_EnemyStore.wiki").write_text(
    template("EnemyData", ENEMY, ENEMY_TYPES, "Data:Enemies", ENEMY_DOC), encoding="utf-8")
(WIKI / "Template_EnemyDropStore.wiki").write_text(
    template("EnemyDrops", DROPS, DROP_TYPES, "Data:Enemy Drops", DROP_DOC), encoding="utf-8")
for name, table, call in (("Data_Enemies.wiki", "EnemyData", "{{#invoke:Enemy|store}}"),
                          ("Data_Enemy_Drops.wiki", "EnemyDrops", "{{#invoke:Enemy|storeDrops}}")):
    (WIKI / name).write_text(
        "{{MessageBox\n| label = BOT\n| class = warn\n| title = This page is generated and should not be edited.\n"
        f"| content = The call below stores the '''{table}''' Cargo table from the data [[Module:Enemy/data.json]] "
        "holds. IdleonWikiBot writes that data from the game's own files.<br/>To change what a row '''says''', "
        "change the bot. To change how a row '''looks''', edit [[Module:Enemy]].<br/>Blanking this page empties "
        f"the {table} table, and every enemy page goes blank with it.\n}}}}\n\n{call}\n", encoding="utf-8")
print("written")
