"""Calculators, set 9: the subjects that waited on the per-level work.

Coral Reef (corals, Coral Kid), the Caverns (measurements, Fountain, Cove), the
Day and Night Markets, the Compass, Sushi Station, Jelly Operator (upgrades and
a box over the cell levels), Mr Minehead's upgrades and the meal levels.
`drafts.py --kind 9`, `render_drafts.py --kind 9` and `publish_kind.py 9 ...`
read this. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import (
    cooking,
    coral_reef,
    farming,
    jelly_operator,
    minehead,
    sushi_station,
    windwalker,
)
from idleonwikibot.core.wiki.subjects.caverns import page as caverns_page

# --- Coral Reef -----------------------------------------------------------------

CR_KID_OLD = """        if one.cost then
            cost = "'''Base: '''" .. T.amount(one.cost) .. "<br>'''Increment: ''' " .. figure(one.costGrowth) .. 'x'
        end"""
CR_KID_NEW = """        if one.cost then
            cost = "'''Base: '''" .. T.amount(one.cost) .. "<br>'''Increment: ''' " .. figure(one.costGrowth) .. 'x'
            -- Typed a level, its costs from the bot's formula.
            if one.costFormula then cost = T.costs({ formula = one.costFormula, today = cost }) end
        end"""
CR_NEXT_OLD = """-- The next level's cost at the level in the coral's level box (lvl<index>,
-- drawn by Module:GameTable because the formula names it): base x
-- growth^(levels owned), rounded up, in full as the reef's screen shows it.
-- Before a level is typed it is the first level's cost; at the most levels
-- there is none.
local function nextCost(one)
    local level = 'coalesce(lvl' .. one.index .. ', 0)'
    return "Next level: '''{{GameCalculator|type=plain|format=full|formula=ifless(" .. level .. ', ' ..
        figure(one.maxLevel) .. ', ceil(' .. figure(one.costBase) .. ' * pow(' .. figure(one.costGrowth) ..
        ', ' .. level .. ')), 0/0)|NaN-text=none (max level)|default=' ..
        T.amount(math.ceil(one.costBase)) .. "}}'''"
end"""
CR_NEXT_NEW = """-- The coral's costs at the level in its row's box, from the bot's formula
-- (base x growth^level, the game's ReefCost): the next level, spent and to max.
-- Before a level is typed it is the first level's cost.
local function nextCost(one)
    local first = "Next level: '''" .. T.amount(math.ceil(one.costBase)) .. "'''"
    if not one.costFormula then return first end
    return T.costs({ formula = one.costFormula, max = one.maxLevel, today = first })
end"""

# --- Caverns --------------------------------------------------------------------

CV_MEASURE_OLD = """            STATS[one.statIndex] or titled(one.stat), resource(one.currency),
        }"""
CV_MEASURE_NEW = """            STATS[one.statIndex] or titled(one.stat),
            -- Typed a level, its costs from the bot's formula, before the Fountain's cut.
            resource(one.currency) .. (one.costFormula and T.costs({ formula = one.costFormula,
                note = "Before the Fountain's cut." }) or ''),
        }"""
CV_FOUNTAIN_OLD = """            one.name, resource(one.currency), figure(one.baseCost), figure(one.costScaling),"""
CV_FOUNTAIN_NEW = """            one.name, resource(one.currency), figure(one.baseCost),
            figure(one.costScaling) .. (one.costFormula and T.costs({ formula = one.costFormula }) or ''),"""
CV_COVE_OLD = """                currency(one.shape, CURRENCY) .. ' [[' .. one.shape .. ']]', cost,"""
CV_COVE_NEW = """                currency(one.shape, CURRENCY) .. ' [[' .. one.shape .. ']]',
                cost .. (one.costFormula and T.costs({ formula = one.costFormula,
                    note = 'Before the discounts a save gives.' }) or ''),"""

# --- Farming markets ------------------------------------------------------------

FM_OLD = """            if one.maxLevel > 1 then lines[#lines + 1] = "'''Increment:''' " .. figure(one.costExponent) .. 'x/Lvl' end"""
FM_NEW = """            if one.maxLevel > 1 then lines[#lines + 1] = "'''Increment:''' " .. figure(one.costExponent) .. 'x/Lvl' end
            -- Typed a level, its costs from the bot's formula, before the Emperor's and
            -- the Exotic Market's cuts. The Day Market's crop changes with the level,
            -- so it shows the next level's count only.
            if one.costFormula and one.maxLevel > 1 then
                lines[#lines + 1] = T.costs({ formula = one.costFormula, max = one.maxLevel,
                    lines = market == 'day' and { { 'Next Level', 'next' } } or nil,
                    unit = market == 'day' and ' crops' or nil })
            end"""
FM_ROW_OLD = """            rows[#rows + 1] = { key = one.name, cells = { card = table.concat(lines, '<br>') } }"""
FM_ROW_NEW = """            rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = { card = table.concat(lines, '<br>') } }"""

# --- Compass --------------------------------------------------------------------

WW_OLD = """            local cost = dust(one.dust) .. "<br>'''Base Cost: '''" .. T.amount(one.cost) ..
                "<br>'''Increment: '''" .. string.format('%.10g', one.growth) .. '&times;' ..
                "<br>'''Total Cost: '''" .. T.amount(one.costToMax)
            local row = { key = one.name, cells = {"""
WW_NEW = """            local cost = dust(one.dust) .. "<br>'''Base Cost: '''" .. T.amount(one.cost) ..
                "<br>'''Increment: '''" .. string.format('%.10g', one.growth) .. '&times;' ..
                "<br>'''Total Cost: '''" .. T.amount(one.costToMax)
            -- Typed a level, its costs in dust from the bot's formula: at the least
            -- dust price, before the reductions a save gives. A one-level purchase
            -- keeps its price as it is.
            if one.costFormula and one.maxLevel ~= 1 then
                cost = dust(one.dust) .. T.costs({ formula = one.costFormula, max = one.costToMax and one.maxLevel,
                    today = "<br>'''Base Cost: '''" .. T.amount(one.cost) .. "<br>'''Increment: '''" ..
                        string.format('%.10g', one.growth) .. '&times;' .. "<br>'''Total Cost: '''" ..
                        T.amount(one.costToMax), note = 'At the least dust price, before reductions.' })
            end
            local row = { key = one.name, maxLevel = one.costToMax and one.maxLevel, cells = {"""

# --- Sushi Station --------------------------------------------------------------

SU_OLD = """            drawn[#drawn + 1] = { key = tostring(one.name), cells = {
                image = '[[File:SushiUpg' .. tostring(one.row) .. '.png|link=]]',
                research = amount(one.researchLevel), name = "'''" .. tostring(one.name) .. "'''",
                bonus = said(text, fill), perLevel = amount(one.bonusPerLevel), max = amount(one.maxLevel),
                first = amount(one.firstCost), mult = amount(one.costExponent), toMax = amount(one.costToMax),
            } }"""
SU_NEW = """            -- Typed a level, its costs from the bot's formula, before discounts.
            local first = amount(one.firstCost)
            if one.costFormula and one.maxLevel ~= 1 then
                first = T.costs({ formula = one.costFormula, max = one.costToMax and one.maxLevel, today = first,
                    note = 'Before discounts.' })
            end
            drawn[#drawn + 1] = { key = tostring(one.name), maxLevel = one.costToMax and one.maxLevel, cells = {
                image = '[[File:SushiUpg' .. tostring(one.row) .. '.png|link=]]',
                research = amount(one.researchLevel), name = "'''" .. tostring(one.name) .. "'''",
                bonus = said(text, fill), perLevel = amount(one.bonusPerLevel), max = amount(one.maxLevel),
                first = first, mult = amount(one.costExponent), toMax = amount(one.costToMax),
            } }"""

# --- Jelly Operator -------------------------------------------------------------

JO_OLD = """        local unbought = one.maxLevel == 0
        rows[#rows + 1] = { key = one.name, cells = {"""
JO_NEW = """        local unbought = one.maxLevel == 0
        -- Typed a level, its costs from the bot's formula, before discounts.
        local first = unbought and 'Cannot be bought' or cost(one.firstCost)
        if one.costFormula and not unbought and one.maxLevel ~= 1 then
            first = T.costs({ formula = one.costFormula, max = one.maxLevel <= NO_LIMIT and one.maxLevel or nil,
                today = first, note = 'Before discounts.' })
        end
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel <= NO_LIMIT and one.maxLevel or nil, cells = {"""
JO_FIRST_OLD = """            first = unbought and 'Cannot be bought' or cost(one.firstCost),"""
JO_FIRST_NEW = """            first = first,"""
JO_CELLS_OLD = """    return T.draw(frame, { name = 'cellLevels', form = 'table', notes = notes, caption = frame.args.caption,"""
JO_CELLS_NEW = """    -- Any level, past the listed ones, from the bot's formulas.
    local box = (data.cellExpFormula and data.cellDamageFormula) and T.atLevel({ name = 'cellLevels',
        label = 'Cell LV', min = 0, outputs = {
            { label = 'EXP to Next LV', formula = data.cellExpFormula },
            { label = 'EXP from LV 0', formula = 'sumlevels(0, L, ' .. data.cellExpFormula .. ')' },
            { label = 'Damage Bonus %', formula = data.cellDamageFormula } } }) or ''
    return box .. T.draw(frame, { name = 'cellLevels', form = 'table', notes = notes, caption = frame.args.caption,"""

# --- Minehead -------------------------------------------------------------------

MH_OLD = """            effect = T.text(one.text, { ['{'] = PerLevel.text(one.curve),
                ['}'] = PerLevel.text(one.curve, 'multi'), ['$'] = dollar(one) }),"""
MH_NEW = """            effect = T.text(one.text, { ['{'] = PerLevel.text(one.curve),
                ['}'] = PerLevel.text(one.curve, 'multi'), ['$'] = dollar(one) }) ..
                -- Typed a level, its costs from the bot's formula, before discounts. A
                -- max past 998 is no limit a player reaches: no To Max line.
                ((one.costFormula and one.maxLevel ~= 1) and T.costs({ formula = one.costFormula,
                    max = one.maxLevel <= 998 and one.maxLevel or nil,
                    note = 'Before discounts, at the server\\'s mine cost of ' .. tostring(data.mineCost) .. '.' }) or ''),"""
MH_ROW_OLD = """        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Minehead Upgrade ' .. at .. '.png|link=]]',"""
MH_ROW_NEW = """        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
            image = '[[File:Minehead Upgrade ' .. at .. '.png|link=]]',"""

# --- Meal levels ----------------------------------------------------------------

CK_OLD = """    local out = T.cards(frame, { id = frame.args.id or 'meal-levels', caption = frame.args.caption or 'Meal Level Requirements',
        columns = columns, cards = cards })"""
CK_NEW = """    -- Any meal level, from the bot's formula: the cost of reaching it and the
    -- total from level 1, as the cards list them.
    local box = data.mealLevelFormula and T.atLevel({ name = 'mealLevel', label = 'Meal LV', min = 1, outputs = {
        { label = 'Cost', formula = 'atlevel(L - 1, ' .. data.mealLevelFormula .. ')' },
        { label = 'Total', formula = 'sumlevels(1, L, ' .. data.mealLevelFormula .. ')' } } }) or ''
    local out = box .. T.cards(frame, { id = frame.args.id or 'meal-levels', caption = frame.args.caption or 'Meal Level Requirements',
        columns = columns, cards = cards })"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:CoralReef": [(CR_KID_OLD, CR_KID_NEW), (CR_NEXT_OLD, CR_NEXT_NEW)],
    "Module:Caverns": [(CV_MEASURE_OLD, CV_MEASURE_NEW), (CV_FOUNTAIN_OLD, CV_FOUNTAIN_NEW), (CV_COVE_OLD, CV_COVE_NEW)],
    "Module:Farming": [(FM_OLD, FM_NEW), (FM_ROW_OLD, FM_ROW_NEW)],
    "Module:WindWalker": [(WW_OLD, WW_NEW)],
    "Module:SushiStation": [(SU_OLD, SU_NEW)],
    "Module:JellyOperator": [(JO_OLD, JO_NEW), (JO_FIRST_OLD, JO_FIRST_NEW), (JO_CELLS_OLD, JO_CELLS_NEW)],
    "Module:Minehead": [(MH_OLD, MH_NEW), (MH_ROW_OLD, MH_ROW_NEW)],
    "Module:Cooking": [(CK_OLD, CK_NEW)],
}

PAGES = {
    "Coral Reef": ("Module:CoralReef", coral_reef.coral_reef_data),
    "Coral Kid": ("Module:CoralReef", coral_reef.coral_reef_data),
    "The Caverns/Minau": ("Module:Caverns", caverns_page.caverns_data),
    "The Caverns/Sentinel Passages": ("Module:Caverns", caverns_page.caverns_data),
    "Farming": ("Module:Farming", farming.farming_data),
    "Wind Walker": ("Module:WindWalker", windwalker.windwalker_data),
    "Sushi Station": ("Module:SushiStation", sushi_station.sushi_station_data),
    "Jelly": ("Module:JellyOperator", jelly_operator.jelly_operator_data),
    "Mr Minehead's Depth Charge": ("Module:Minehead", minehead.minehead_data),
    "Cooking": ("Module:Cooking", cooking.cooking_data),
}

MODULES = [
    ("Module:CoralReef", "Coral Kid's upgrades and the corals: cost lines from the data's formula."),
    ("Module:Caverns", "Measurements, the Fountain and the Cove: cost lines from the data's formulas."),
    ("Module:Farming", "The Day and Night Markets: cost lines from the data's formula."),
    ("Module:WindWalker", "The Compass: cost lines in dust from the data's formula."),
    ("Module:SushiStation", "Each upgrade's cost lines from the data's formula."),
    ("Module:JellyOperator", "Each upgrade's cost lines; a Cell LV box over the cell levels."),
    ("Module:Minehead", "Each upgrade's cost lines from the data's formula."),
    ("Module:Cooking", "A Meal LV box over the meal levels: the cost of a level and the total from level 1."),
]
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {
    "Module:CoralReef/data.json": ("coral_reef", "coral_reef_data", ("corals", "kid"), {"costFormula"}, set()),
    "Module:Caverns/data.json": ("caverns.page", "caverns_data", ("measurements", "fountain[]", "cove"),
                                 {"costFormula"}, set()),
    "Module:Farming/data.json": ("farming", "farming_data", "markets", {"costFormula"}, set()),
    "Module:WindWalker/data.json": ("windwalker", "windwalker_data", "compass", {"costFormula"}, set()),
    "Module:SushiStation/data.json": ("sushi_station", "sushi_station_data", "upgrades", {"costFormula"}, set()),
    "Module:JellyOperator/data.json": ("jelly_operator", "jelly_operator_data", "upgrades",
                                       {"costFormula", "cellExpFormula", "cellDamageFormula"}, set()),
    "Module:Minehead/data.json": ("minehead", "minehead_data", "upgrades", {"costFormula", "mineCost"}, set()),
    "Module:Cooking/data.json": ("cooking", "cooking_data", (), {"mealLevelFormula"}, set()),
}
