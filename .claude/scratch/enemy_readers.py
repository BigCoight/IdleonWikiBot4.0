"""Point the old drop tables' readers at EnemyDrops. Dry by default.

    python .claude/scratch/enemy_readers.py         the patched texts and their diffs, under scratch/enemy_readers/
    python .claude/scratch/enemy_readers.py --go    write them

Two pages, each patched on its live text; every replaced span must occur
exactly once, and the page must not move between reading and saving:

- Template:DropTable/append expands a shared table from EnemyDrops
  (`Module:Enemy`'s appendRows) in place of its RareDropTables query. Its
  NormalDropTables row and its separator stay.
- Module:SourcesQuery reads a shared table's items and sources from EnemyDrops
  in place of RareDropTables: RareDropTableSources, EnemiesByRareTable and
  RareDropChance.
"""

from __future__ import annotations

import difflib
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
OUT = pathlib.Path(".claude/scratch/enemy_readers")
OUT.mkdir(exist_ok=True)
SUMMARY = "W15: shared drop tables read from EnemyDrops (Module:Enemy) in place of RareDropTables"

APPEND_OLD = """{{#cargo_query:tables=RareDropTables
|fields=TableType=tabletype, DropItem=item, DropQuantity=quantity, ItemType=itemtype, DropRate=subrate, RecipeTier=rectier, SpecialSource=special
|where=DropSourceEntity="{{{1|{{{appendsource|}}}}}}"
|format=template
|template=DropTable/append/function
|named args=yes
|default=
|order by=_ID
}}"""
APPEND_NEW = "{{#invoke:Enemy|appendRows|table={{{1|{{{appendsource|}}}}}}|rate={{{2|{{{chance|}}}}}}}}"

SOURCES_OLD_ENEMIES = SOURCES_OLD_RARE = SOURCES_OLD_CHANCE = ""


def between(text: str, start: str, end: str) -> str:
    """The span from `start` up to (not including) `end`, each occurring once."""
    assert text.count(start) == 1, f"{start!r} occurs {text.count(start)} times"
    at = text.index(start)
    stop = text.index(end, at)
    return text[at:stop]


ENEMIES_NEW = '''local function EnemiesByRareTable(rareTableName, rarityID)
	-- Every monster that rolls the shared table rareTableName (quoted), by the
	-- name a reader knows it by. A mega-rare table is rolled by rare tables, so
	-- its monsters are theirs. Read from EnemyDrops (Module:Enemy).
	local wanted = rareTableName:gsub('"', '')
	local names = {}
	local function rollers(tableName, depth)
		local rows = cargo.query('EnemyDrops,EnemyData',
			'EnemyDrops.Source=Source,EnemyDrops.SourceKind=SourceKind,EnemyData.Label=Label',
			{ join = 'EnemyDrops.Source=EnemyData.Id',
			  where = 'EnemyDrops.Kind="SubTable" AND EnemyDrops.SubTable="' .. tableName .. '"', limit = 500 })
		for _, row in ipairs(rows) do
			if row.SourceKind == 'Table' then
				if depth < 2 then rollers(row.Source, depth + 1) end
			elseif row.Label and row.Label ~= '' then
				names[#names + 1] = row.Label
			end
		end
	end
	for one in mw.text.gsplit(wanted, ',%s*') do
		if one ~= '' then rollers(one, 1) end
	end
	if rarityID ~= 'R' and rarityID ~= 'MR' then
		return "Enemy Lookup Error. Unknown Table Structure for table: " .. rareTableName
	end
	return table.concat(names, ", ")
end

'''

RARE_NEW = '''local function RareDropTableSources(item)
	local fullList = {}
	-- The shared tables that hold the item, read from EnemyDrops (Module:Enemy).
	local results = cargo.query('EnemyDrops', 'Source',
		{ where = 'EnemyDrops.SourceKind="Table" AND EnemyDrops.Name="' .. item .. '"',
		  groupBy = 'EnemyDrops.Source', orderBy = 'EnemyDrops.Source ASC' })
    if #results == 0 then return end -- if no results, return original string and continue.
    local source = ''
    local prettytext = ''
    local enemylist = ''
    local prefix = ''
    for r = 1, #results do
        source = results[r].Source
        prefix = source:sub(1, 1) == 'S' and 'MR' or 'R' -- If first letter is S then MR, else R for prefix.
        -- Get Substring of source that is a digit followed by any letters,
        prettytext = prefix .. '-' .. source:sub(source:find("(%d+)(%a*)"))
        enemylist = EnemiesByRareTable('"'..source..'"', prefix)
        fullList[r] = string.format('[[%s|%s]] (%s)', source, prettytext, string.format(Utility.tooltipstruct, enemylist, "Sources"))
    end

    return table.concat(fullList, ", ")
end

'''

CHANCE_NEW = '''local function RareDropChance(item)
	-- The item's chances within the shared tables, highest first, from EnemyDrops (Module:Enemy).
	local rows = cargo.query('EnemyDrops', 'Chance=DropRate',
		{ where = 'EnemyDrops.SourceKind="Table" AND EnemyDrops.Name="' .. item .. '"', limit = 500 })
	table.sort(rows, function(a, b) return (tonumber(a.DropRate) or 0) > (tonumber(b.DropRate) or 0) end)
    return rows
end

'''


def patched() -> list[tuple[str, str, str, int]]:
    out = []
    for title in ("Template:DropTable/append", "Module:SourcesQuery"):
        got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user|content",
                       "rvslots": "main"})
        rev = next(iter(got["query"]["pages"].values()))["revisions"][0]
        live = rev["slots"]["main"]["*"]
        if title == "Template:DropTable/append":
            assert live.count(APPEND_OLD) == 1, "the RareDropTables query is not in DropTable/append once"
            new = live.replace(APPEND_OLD, APPEND_NEW)
        else:
            new = live
            for start, end, replacement in (
                ("local function EnemiesByRareTable(", "local function RareDropTableSources(", ENEMIES_NEW),
                ("local function RareDropTableSources(", "local function QuestSources(", RARE_NEW),
                ("local function RareDropChance(", "function p.PullSourcesFromList(", CHANCE_NEW),
            ):
                new = new.replace(between(new, start, end), replacement)
            assert "RareDropTables" not in new, "a RareDropTables read is left"
        out.append((title, live, new, rev["revid"]))
        name = title.replace(":", "_").replace("/", "_")
        (OUT / f"{name}.new").write_text(new, encoding="utf-8")
        diff = "\n".join(difflib.unified_diff(live.splitlines(), new.splitlines(), "live", "new", lineterm="", n=1))
        (OUT / f"{name}.diff").write_text(diff, encoding="utf-8")
        print(f"  {title}: last {rev['user']}, {len(live)} -> {len(new)} bytes")
    return out


plan = patched()
if "--go" not in sys.argv:
    print("\nnothing was sent. Pass --go to write these.")
    raise SystemExit(0)
w.log_in(*upload.credentials(None, None))
for title, _live, new, revid in plan:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids"})
    if next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"] != revid:
        print(f"  REFUSE {title}: it moved")
        continue
    w.edit(title, new, SUMMARY)
    print(f"  wrote  {title}")
