-- Module:Clamworks: lays out the tables of Module:Clamworks/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Clamworks|<table>}}. The tables: promotions, upgrades, scurge.

local T = require('Module:GameTable')

local layout = {}

layout.promotions = {
    caption = 'Bonuses from the Clamworks',
    columns = {
        { kind = 'plain', head = 'Level', id = 'level', field = 'level' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = { ['}'] = { kind = 'plain', field = 'class_exp' } },
        },
    },
}

layout.upgrades = {
    caption = 'Upgrades',
    page_input = { name = 'promotion', label = 'Promotion', least = 0 },
    columns = {
        { kind = 'name', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['}'] = {
                    kind = 'choose',
                    by = { field = 'multi_kind' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'per_level', bold = true, form = 'multi' },
                        text = { kind = 'plain', field = 'multi_text', bold = true },
                    },
                },
                ['$'] = {
                    kind = 'choose',
                    by = { field = 'dollar_kind' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'dollar_curve', bold = true },
                        text = { kind = 'plain', field = 'dollar_text', bold = true },
                    },
                },
            },
            costs = {
                kind = 'costs',
                formula = { field = 'cost_formula' },
                note = 'At the promotion above; before discounts.',
            },
        },
    },
}

-- The Scurgeworks, the second page of the Clamworks' upgrades: bought with Scurge
-- points, each opening at a Scurge level. A card's level box drives its bonus and
-- its cost lines; a mark the game fills from other upgrades or the players on the
-- map (the first and last upgrades' `$`) is X.
layout.scurge = {
    caption = 'Scurgeworks Upgrades',
    columns = {
        { kind = 'name', head = 'Upgrade', id = 'name', field = 'name' },
        { kind = 'amount', head = 'Needs Scurge Lv', id = 'level', field = 'level_required' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['}'] = { kind = 'perLevel', field = 'per_level', bold = true, form = 'multi' },
                ['$'] = { kind = 'perLevel', field = 'dollar_curve', bold = true },
            },
            costs = {
                kind = 'costs',
                formula = { field = 'cost_formula' },
                format = 'game',
                unit = ' Scurge points',
            },
        },
    },
}

local p = T.subject('Clamworks', layout)
local drawScurge = p.scurge

-- The Scurge level box: the page field the EXP lines read, as the Menagerie's rank box does.
local SCURGE = 'scurgeLv'

local function scurgeBox(values)
    local exp = values.exp_formula
    local function field(id, formula)
        return '<span class="gtc-field" id="gtc-field-' .. id .. '" data-calculator-type="plain" ' ..
            'data-calculator-formula="' .. mw.text.encode(formula) .. '" data-calculator-format="game" ' ..
            'data-calculator-note="the formula below"></span>'
    end
    return table.concat({
        '<div class="gt-page-input" style="margin:0.5em 0.75em;padding:6px 10px;border:1px solid var(--accent-1);' ..
            'border-radius:3px;background-color:var(--base-2)">',
        "<div>'''Scurge level calculator'''</div>",
        "<div class=\"gt-level\">'''Scurge Lv''' <span class=\"gtc-field\" id=\"gtc-field-" .. SCURGE ..
            '" data-calculator-type="number" data-calculator-placeholder="Lv" data-calculator-min="0" ' ..
            'data-calculator-size="6" style="font:inherit;font-weight:bold;color:inherit;' ..
            'background-color:var(--base-1);border:1px solid var(--contrast-3);border-radius:12px;' ..
            'padding:1px 4px 1px 8px;line-height:1.4"></span></div>',
        "<div>'''Scurge EXP the next level takes:''' " .. field(SCURGE .. '_1', 'atlevel(' .. SCURGE .. ', ' .. exp .. ')') .. '</div>',
        "<div>'''Scurge EXP spent reaching this level:''' " ..
            field(SCURGE .. '_2', 'atlevel(' .. SCURGE .. ', sumlevels(0, L, ' .. exp .. '))') .. '</div>',
        '<div><small>The game\'s rule for the next level: ' .. mw.text.nowiki(exp:gsub('L', 'Scurge Lv')) ..
            '. Until a level is typed each line shows the formula.</small></div></div>',
        '[[Category:Pages using gadget GameCalculator]]',
    })
end

-- The Scurgeworks section: what opens it, the Scurge level box, and the upgrades.
function p.scurge(frame)
    local first = T.rows('Clamworks', 'scurge')[1]
    local values = T.values('Clamworks', 'scurge')
    if not first or not values.exp_formula then return '' end
    local intro = "The Scurgeworks is the second page of the Clamworks' upgrades. It opens with the " ..
        "[[Luminous Menagerie#Unlocks|Luminous Menagerie]] unlock ''" .. values.unlock_text .. "'' (Lumi Rank " ..
        string.format('%d', values.unlock_rank) .. '). While it is open, active kills of a ' ..
        (values.monster and ('[[' .. values.monster .. ']]') or 'clam') ..
        " give Scurge EXP, and each Scurge level reached gives Scurge points to spend on these upgrades: the " ..
        'points left are the Scurge level less those spent. An upgrade opens at the Scurge level shown.\n\n'
    return frame:preprocess(intro .. scurgeBox(values) .. '\n' .. drawScurge(frame))
end

return p
