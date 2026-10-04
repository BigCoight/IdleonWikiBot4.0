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

#: Module:Minigames is new: its draft is under NEW_PAGES, and its data is built whole.
MODULES: list[tuple[str, str]] = []
NEW_DATA = {"Module:Minigames/data.json": ("minigames", "minigames_data")}
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {}

# --- Gaming's Palette: a level box on each colour (GitHub issue #3) -------------

from idleonwikibot.core.wiki.subjects import gaming  # noqa: E402

GT_COSTS_DOC_OLD = """---   from     the least level, had without buying it: spent counts from it
function p.costs(spec)"""
GT_COSTS_DOC_NEW = """---   from     the least level, had without buying it: spent counts from it
---   lines    in place of the three: a list of { label, what }, what one of
---            'next', 'spent' and 'tomax' ({ { 'Lvl Up Chance', 'next' } })
---   prefix   before each figure: '1 in ' for a chance written as tries
function p.costs(spec)"""
GT_COSTS_OLD = """            ' data-cost-format="' .. (spec.format or 'game') .. '"></span>' .. (spec.unit or '') .. '</span>'
    end
    local lines = { line('Next Level', 'next'), line('Spent', 'spent') }
    if spec.max then lines[#lines + 1] = line('To Max', 'tomax') end
"""
GT_COSTS_NEW = """            ' data-cost-format="' .. (spec.format or 'game') .. '"></span>' .. (spec.unit or '') .. '</span>'
    end
    local lines = {}
    if spec.lines then
        for _, one in ipairs(spec.lines) do lines[#lines + 1] = line(one[1], one[2]) end
    else
        lines = { line('Next Level', 'next'), line('Spent', 'spent') }
        if spec.max then lines[#lines + 1] = line('To Max', 'tomax') end
    end
"""
GT_PREFIX_OLD = """        return "<span class=\\"gt-calc-line\\" style=\\"display:block\\">'''" .. label .. ":''' " ..
            '<span class="gt-calc-cost" style="display:inline" data-cost-what="' .."""
GT_PREFIX_NEW = """        return "<span class=\\"gt-calc-line\\" style=\\"display:block\\">'''" .. label .. ":''' " .. (spec.prefix or '') ..
            '<span class="gt-calc-cost" style="display:inline" data-cost-what="' .."""

GA_REQUIRE_OLD = """local T = require('Module:GameTable')
"""
GA_REQUIRE_NEW = """local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')
"""
GA_PALETTE_OLD = """function p.palette(frame)
    local cards, columns = {}, 0
    for _, one in ipairs(data.palette) do
        columns = math.max(columns, one.column + 1)
        cards[#cards + 1] = { row = one.row, column = one.column, half = not one.shifted,
            style = ' background-color: rgba(' .. table.concat({ one.rgb[1], one.rgb[2], one.rgb[3] }, ', ') ..
                ', 0.5);',
            body = "'''" .. one.name .. "'''<br>''" .. said(one.text) .. "''<br><small>" ..
                "'''Unlock Chance:''' " .. T.chance(one.unlock) ..
                "<br>'''Lvl Up Chance:''' " .. T.chance(one.levelUp) ..
                "<br>'''Lvl Up Chance Scale:''' " .. T.amount(one.levelUpScale) .. 'x per level</small>' }
    end"""
GA_PALETTE_NEW = """-- A colour's text with each mark filled from its curve, in bold: { and # the
-- bonus, } one plus it in hundredths. Module:PerLevel's spans, so a level box
-- around them computes them.
local function filled(one)
    local fills = { ['{'] = PerLevel.text(one.curve), ['#'] = PerLevel.text(one.curve),
        ['}'] = PerLevel.text(one.curve, 'multi') }
    local out = one.effect:gsub('[{}#]', function(mark) return "'''" .. fills[mark] .. "'''" end)
    out = out:gsub('₣', ' Bits'):gsub('%s*@%s*', '<br>'):gsub('%s+', ' ')
    return mw.text.trim(out)
end

function p.palette(frame)
    local cards, columns = {}, 0
    for _, one in ipairs(data.palette) do
        columns = math.max(columns, one.column + 1)
        local chances = "'''Lvl Up Chance:''' " .. T.chance(one.levelUp) ..
            "<br>'''Lvl Up Chance Scale:''' " .. T.amount(one.levelUpScale) .. 'x per level'
        local body = "'''" .. one.name .. "'''<br>''" .. said(one.text) .. "''<br><small>" ..
            "'''Unlock Chance:''' " .. T.chance(one.unlock) .. '<br>' .. chances .. '</small>'
        -- Typed a level, the colour's bonus and its chance to level up there:
        -- the bot's curve and formula, before Palette Luck.
        if one.curve and one.levelUpFormula then
            body = T.levelGroup({ name = 'palette' .. one.index, minLevel = 0,
                body = "<br>'''" .. one.name .. "'''<br>''" .. filled(one) .. "''<br><small>" ..
                    "'''Unlock Chance:''' " .. T.chance(one.unlock) .. '<br>' ..
                    T.costs({ formula = one.levelUpFormula, prefix = '1 in ', today = chances,
                        lines = { { 'Lvl Up Chance', 'next' } }, note = 'Before Palette Luck.' }) .. '</small>' })
        end
        cards[#cards + 1] = { row = one.row, column = one.column, half = not one.shifted,
            style = ' background-color: rgba(' .. table.concat({ one.rgb[1], one.rgb[2], one.rgb[3] }, ', ') ..
                ', 0.5);',
            body = body }
    end"""

DRAFTS_BY_TITLE["Module:GameTable"] = [(GT_COSTS_DOC_OLD, GT_COSTS_DOC_NEW), (GT_PREFIX_OLD, GT_PREFIX_NEW),
                                       (GT_COSTS_OLD, GT_COSTS_NEW)]
DRAFTS_BY_TITLE["Module:Gaming"] = [(GA_REQUIRE_OLD, GA_REQUIRE_NEW), (GA_PALETTE_OLD, GA_PALETTE_NEW)]
PAGES["Gaming"] = ("Module:Gaming", gaming.gaming_data)
MODULES += [
    ("Module:GameTable", "costs: `lines` (which lines, by label) and `prefix` (before each figure)."),
    ("Module:Gaming", "A level box on each Palette colour: its bonus and its chance to level up at that level."),
]
DATA["Module:Gaming/data.json"] = ("gaming", "gaming_data", "palette", {"effect", "curve", "levelUpFormula"}, set())

# A card's body is drawn twice, on the board and in the phone key: the key's
# copy of a level group gets its own box name, so the two ids never clash.
GT_CARDS_OLD = """        key[#key + 1] = '<div class="gt-cards-line" id="' .. anchor .. '" style="' .. style .. '">' ..
            '<div class="gt-cards-line-number">[[#' .. spec.id .. '|' .. (card.label or tostring(number)) .. ']]</div>' ..
            '<div>\\n' .. card.body .. '\\n</div></div>'"""
GT_CARDS_NEW = """        -- The key's copy of a level group (p.levelGroup) gets its own box: a field
        -- id is drawn once on a page.
        local keyBody = card.body:gsub('data%-gt%-level="lvl', 'data-gt-level="keylvl')
            :gsub('id="gtc%-field%-lvl', 'id="gtc-field-keylvl')
        key[#key + 1] = '<div class="gt-cards-line" id="' .. anchor .. '" style="' .. style .. '">' ..
            '<div class="gt-cards-line-number">[[#' .. spec.id .. '|' .. (card.label or tostring(number)) .. ']]</div>' ..
            '<div>\\n' .. keyBody .. '\\n</div></div>'"""
DRAFTS_BY_TITLE["Module:GameTable"].append((GT_CARDS_OLD, GT_CARDS_NEW))

# A box can be widened for a narrow card: `digits`, the most digits it shows
# without scrolling (the Palette's colours have no max level to size it by).
GT_DIGITS_OLD = """    local digits = math.max(2, max and #max or 3)
"""
GT_DIGITS_NEW = """    local digits = row.digits or math.max(2, max and #max or 3)
"""
GT_GROUP_DOC_OLD = """---   maxLevel, minLevel  its limits
---   body      the text the box drives
function p.levelGroup(spec)"""
GT_GROUP_DOC_NEW = """---   maxLevel, minLevel  its limits
---   digits    how many digits the box shows (default: the max level's, else 3)
---   body      the text the box drives
function p.levelGroup(spec)"""
DRAFTS_BY_TITLE["Module:GameTable"] += [(GT_DIGITS_OLD, GT_DIGITS_NEW), (GT_GROUP_DOC_OLD, GT_GROUP_DOC_NEW)]
GA_DIGITS_OLD = """            body = T.levelGroup({ name = 'palette' .. one.index, minLevel = 0,"""
GA_DIGITS_NEW = """            body = T.levelGroup({ name = 'palette' .. one.index, minLevel = 0, digits = 5,"""
DRAFTS_BY_TITLE["Module:Gaming"] = [(GA_REQUIRE_OLD, GA_REQUIRE_NEW),
                                    (GA_PALETTE_OLD, GA_PALETTE_NEW.replace(GA_DIGITS_OLD, GA_DIGITS_NEW))]
MODULES[-2] = ("Module:GameTable", "costs: `lines` (which lines, by label) and `prefix` (before each figure); "
               "cards: the phone key's copy of a level box gets its own name; levelGroup: `digits`, the box's width.")
