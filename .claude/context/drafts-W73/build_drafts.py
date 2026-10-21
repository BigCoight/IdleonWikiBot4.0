"""Read-only: each page's new text, built on its live text (live/) by replacements that
must each occur exactly once; written to new/ with a unified diff printed."""
import difflib
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
LIVE, NEW = HERE / "live", HERE / "new"
NEW.mkdir(exist_ok=True)


def file_of(title: str) -> str:
    return title.replace(":", "_").replace("/", "_").replace(" ", "_") + ".txt"


GAMETABLE_FORMULA = (HERE / "gametable_formula.lua").read_text(encoding="utf-8").rstrip()

CHANGES = {
    "Module:GameTable": [
        ("""    return table.concat(out) .. '>' .. shown .. '</span>'
end""", GAMETABLE_FORMULA),
    ],
    "Module:GameTable/doc": [
        ("""| <code>T.pageInput(spec)</code> || A number box the page's formulas read by name: <code>name</code>, <code>label</code>, <code>min</code>, <code>max</code>.
""", """| <code>T.pageInput(spec)</code> || A number box the page's formulas read by name: <code>name</code>, <code>label</code>, <code>min</code>, <code>max</code>.
|-
| <code>T.formulaField(spec)</code> || A value the calculator works out from a formula reading the page's inputs: <code>id</code>, <code>formula</code>, <code>format</code> (<code>game</code> by default), <code>nan</code> (shown where the formula is NaN), <code>shown</code>, <code>label</code>.
|-
| <code>T.calculator(spec)</code> || A box for each of the page's own inputs (<code>{ name, label, min, max }</code>) and each output worked out from them (<code>{ label, formula, format, after }</code>); <code>name</code> keeps its ids apart from another calculator's.
"""),
    ],
    "Module:Max Level": [
        ("""    elseif one.approaches then
        return "approaching +" .. number(one.approaches)
    end
    return ""
end""", """    elseif one.approaches then
        return "approaching +" .. number(one.approaches)
    elseif one.grows then
        return "grows with " .. one.grows
    end
    return ""
end"""),
        ("""--   {{#invoke:Max Level|table|...|applies=Coral Type}}   -> the table names what the cap reaches in a column of that head
""", """--   {{#invoke:Max Level|table|...|applies=Coral Type}}   -> the table names what the cap reaches in a column of that head
--   {{#invoke:Max Level|table|...|total=Total}}   -> the last row's name, for a sum that is no max level
"""),
        ("""        source = BOLD .. "Max level" .. BOLD, applies = applies, system = "", adds = base, most = BOLD .. most .. BOLD } }""",
         """        source = BOLD .. ((frame.args.total and frame.args.total ~= "") and frame.args.total or "Max level") .. BOLD,
        applies = applies, system = "", adds = base, most = BOLD .. most .. BOLD } }"""),
    ],
    "Module:Caverns": [
        ("""function p.gambitBonuses(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Caverns', 'gambit')) do
        local text = T.glyphs(one.grows and said(one.text, nil, true) or said(one.text, one.value),
            'Caverns Gambit')
        rows[#rows + 1] = { figure(one.points), text, said(one.note) }
    end
    return drawn(frame, classOf(frame), frame.args.caption, { 'Points', 'Bonus', 'Note' }, rows, 'gambitBonuses')
end""", """-- The Gambit's bonuses, each with what it gives at the Total Gambit Points typed above the
-- table (the data page's atPoints, the game's rule): "locked" below the points it needs.
function p.gambitBonuses(frame)
    local rows = {}
    for k, one in ipairs(T.rows('Caverns', 'gambit')) do
        local text = T.glyphs(one.grows and said(one.text, nil, true) or said(one.text, one.value),
            'Caverns Gambit')
        local at = one.atPoints and T.formulaField({ id = 'gambit' .. k, nan = 'locked', shown = 'locked',
            formula = 'ifless(gambitPoints, ' .. string.format('%.15g', one.points) .. ', NaN, ' .. one.atPoints .. ')' })
        rows[#rows + 1] = { figure(one.points), text, said(one.note), at or '' }
    end
    return T.pageInput({ name = 'gambitPoints', label = 'Total Gambit Points', min = 0 }) ..
        drawn(frame, classOf(frame), frame.args.caption, { 'Points', 'Bonus', 'Note', 'At your points' }, rows,
            'gambitBonuses')
end"""),
    ],
    "Module:CoralReef": [
        ("""-- An article draws a table with {{#invoke:CoralReef|<table>}}. The tables: fish, kid, dancing.""",
         """-- An article draws a table with {{#invoke:CoralReef|<table>}}. The tables: fish, kid, singularity, dancing.
-- {{#invoke:CoralReef|transmute}} draws the Transmute's calculator: Singularity Spirals from Divinity PTS,
-- active kills, Time Elapsed and the level of the upgrade raising its base."""),
        ("""layout.dancing = {""", """-- Singularity Mode's upgrades: the Divinity upgrades' columns, paid in Singularity Spirals.
layout.singularity = mw.clone(layout.kid)
layout.singularity.caption = 'Singularity Mode Upgrades'
table.insert(layout.singularity.columns[4].today['then'], 1, { kind = 'plain', field = 'cost_unit', before = ' ' })

layout.dancing = {"""),
        ("""return p""", """-- The Transmute: a box for each thing it reads, and the Singularity Spirals it gives.
function p.transmute(frame)
    local held = T.values('CoralReef', 'singularity').transmute
    if not held then return '' end
    return frame:preprocess(T.calculator({ name = 'transmute',
        inputs = { { name = 'divinityPts', label = 'Divinity Points' }, { name = 'activeKills', label = 'Active Kills' },
            { name = 'timeElapsed', label = 'Time Elapsed (hours)' },
            { name = 'transmuteLevel', label = 'Singularity upgrade ' .. held.raisedBy .. ' level' } },
        outputs = { { label = 'Singularity Spirals', formula = held.formula, format = 'full' } } }))
end

return p"""),
    ],
    "Module:PortalRequirements": [
        ("""        { kind = 'plain', id = 'mobAmount', field = 'mob_amount' },
""", """        { kind = 'plain', id = 'mobAmount', field = 'mob_amount' },
        { kind = 'plain', id = 'characters', field = 'characters' },
        { kind = 'plain', id = 'charactersTo', field = 'characters_to' },
"""),
    ],
    "Template:PortalRequirementsTable/head": [
        ("""!Amount
""", """!Amount
!Characters
"""),
    ],
    "Template:PortalRequirementsTable/row": [
        ("""<td rowspan='{{#var:rowspan}}'>{{#if:{{{skillname|}}}|—|{{{mobAmount|}}}}}</td>
""", """<td rowspan='{{#var:rowspan}}'>{{#if:{{{skillname|}}}|—|{{{mobAmount|}}}}}</td>
<td rowspan='{{#var:rowspan}}'>{{#if:{{{characters|}}}|{{Numdisplay|{{{characters}}}}}{{#if:{{{charactersTo|}}}|&#32;(to [[Worlds#{{{charactersTo}}}|{{{charactersTo}}}]])}}|—}}</td>
"""),
        ("""|portalareas=example,list
}}""", """|portalareas=example,list
|characters=example (Optional: how many characters must each clear the area before its first portal opens)
|charactersTo=example (Optional: where that portal leads, where the area has more than one)
}}"""),
    ],
    "Farming": [
        ("""{{#invoke:Farming|exotic}}
""", """{{#invoke:Farming|exotic}}

The Exotic Market allows {{#invoke:Max Level|base|subject=Farming|name=exoticPurchases}} purchases a week, raised by:
{{#invoke:Max Level|sources|subject=Farming|name=exoticPurchases}}
"""),
    ],
    "Summoning": [
        ("""==Summoning Bonuses==""", """==Summoning Doublers==
{{#invoke:Max Level|table|subject=Summoning|name=doublers|caption=Summoning Doublers|total=Total}}

==Summoning Bonuses=="""),
    ],
    "Coral Kid": [
        ("""{{#invoke:CoralReef|kid}}""", """{{#invoke:CoralReef|kid}}

==Singularity Mode==
{{#invoke:CoralReef|singularity}}

===Transmute===
{{#invoke:CoralReef|transmute}}"""),
    ],
    "The Beanstalk": [
        ("""==Bonus by Stack==""", """==Golden Food Bonus==
{{BonusModifiers|stat=Golden Food Bonus}}

==Bonus by Stack=="""),
    ],
}

WORLDS = ("Blunder Hills", "Yum-Yum Desert", "Frostbite Tundra", "Hyperion Nebula", "Smolderin' Plateau",
          "Spirited Valley", "Shimmerfin Deep")
for world in WORLDS:
    CHANGES[world] = [("== Characters ==", f"""== Portal Requirements ==
{{{{#invoke:PortalRequirements|world|world={world}}}}}

== Characters ==""")]


def build(titles: list[str]) -> None:
    for title in titles:
        text = (LIVE / file_of(title)).read_text(encoding="utf-8")
        new = text
        for old, replacement in CHANGES[title]:
            if new.count(old) != 1:
                raise SystemExit(f"{title}: {new.count(old)} matches for {old[:60]!r}")
            new = new.replace(old, replacement, 1)
        (NEW / file_of(title)).write_text(new, encoding="utf-8")
        print("".join(difflib.unified_diff(text.splitlines(True), new.splitlines(True), title, title + " (new)", n=1)))


if __name__ == "__main__":
    build(sys.argv[1:] or list(CHANGES))
    print(json.dumps(sorted(CHANGES)))
