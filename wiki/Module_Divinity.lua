-- Module:Divinity: lays out the tables of Module:Divinity/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Divinity|<table>}}. The tables: styles, offerings, links, blessings, divines (each god's links and blessing in one card), linkSources.
-- {{#invoke:Divinity|godRanks}} draws the bonuses God Rank scales as a list.

local T = require('Module:GameTable')

local layout = {}

layout.styles = {
    caption = 'Styles',
    columns = {
        { kind = 'picture', head = 'Style', id = 'style', field = 'style_file', size = 57 },
        { kind = 'amount', head = 'Level Requirement', id = 'level', field = 'level_required' },
        { kind = 'text', head = 'Description', id = 'text', field = 'description' },
    },
}

layout.offerings = {
    caption = 'Sacrifice Costs',
    collapsible = true,
    columns = {
        { kind = 'number', head = 'Divines Pleased Before', id = 'pleased', field = 'divines_pleased' },
        {
            kind = 'spread',
            id = 'c',
            field = 'costs',
            each = { kind = 'amount' },
            heads = { value = 'c_heads' },
        },
    },
}

layout.links = {
    wide = true,
    columns = {
        { kind = 'picture', head = 'Name', id = 'name', field = 'name_file', link = { field = 'name' } },
        { kind = 'text', head = 'Major Link Bonus', id = 'major', field = 'granted_major' },
        {
            kind = 'text',
            head = 'Minor Link Bonus (by Divinity Level)',
            id = 'minor',
            field = 'granted_passive',
            fill = { ['{'] = { kind = 'perLevel', field = 'passive_curve' } },
            under = { { kind = 'amount', field = 'granted_passive_max', before = 'Approaches ', small = true } },
        },
    },
}

layout.blessings = {
    max_level = 'blessing_max_level',
    wide = true,
    columns = {
        { kind = 'picture', head = 'Name', id = 'name', field = 'name_file', link = { field = 'name' } },
        {
            kind = 'text',
            head = 'Blessing (by Blessing Level)',
            id = 'blessing',
            field = 'blessing_bonus',
            fill = { ['{'] = { kind = 'perLevel', field = 'blessing_curve' } },
            under = { { kind = 'plain', field = 'blessing_note', small = true, italic = true } },
        },
        {
            kind = 'costs',
            head = 'Blessing Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'blessing_max_level' },
            format = { field = 'cost_format' },
            unit = { field = 'cost_unit' },
            today = {
                kind = 'price',
                field = 'total_cost',
                before = "'''Total:''' ",
                currency = { field = 'blessing_currency' },
            },
        },
    },
}

-- Each god once: its banner, then its link bonuses, then its blessing.
layout.divines = {
    caption = 'The Divines',
    max_level = 'blessing_max_level',
    wide = true,
    columns = {
        { kind = 'picture', head = 'Name', id = 'name', field = 'name_file' },
        { kind = 'text', head = 'Major Link Bonus', id = 'major', field = 'granted_major' },
        {
            kind = 'text',
            head = 'Minor Link Bonus (by Divinity Level)',
            id = 'minor',
            field = 'granted_passive',
            fill = { ['{'] = { kind = 'perLevel', field = 'passive_curve' } },
            under = { { kind = 'amount', field = 'granted_passive_max', before = 'Approaches ', small = true } },
        },
        {
            kind = 'text',
            head = 'Blessing (by Blessing Level)',
            id = 'blessing',
            field = 'blessing_bonus',
            fill = { ['{'] = { kind = 'perLevel', field = 'blessing_curve' } },
            under = { { kind = 'plain', field = 'blessing_note', small = true, italic = true } },
        },
        {
            kind = 'costs',
            head = 'Blessing Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'blessing_max_level' },
            format = { field = 'cost_format' },
            unit = { field = 'cost_unit' },
            today = {
                kind = 'price',
                field = 'total_cost',
                before = "'''Total:''' ",
                currency = { field = 'blessing_currency' },
            },
        },
    },
}

-- What gives a Divine's link bonuses to characters not linked to it.
layout.linkSources = {
    caption = 'Other Sources of Link Bonuses',
    wide = true,
    columns = {
        { kind = 'link', head = 'Source', card = 'head', id = 'source', field = 'title', to = { field = 'page' } },
        { kind = 'plain', head = 'Divines', card = 'fields', id = 'divines', field = 'divines' },
        { kind = 'plain', head = 'Major Link Bonus', card = 'fields', id = 'major', field = 'majorFrom' },
        {
            kind = 'plain',
            head = 'Minor Link Bonus',
            card = 'fields',
            id = 'minor',
            field = 'minorFrom',
            under = { { kind = 'plain', field = 'note', small = true, italic = true } },
        },
        { kind = 'plain', head = 'Characters', card = 'fields', id = 'characters', field = 'characters' },
        { kind = 'plain', head = 'How to Get It', card = 'fields', id = 'how', field = 'how' },
    },
}

local p = T.subject('Divinity', layout)

-- The boxes Nobisect's Blessing reads (the character's efficiency and stats), once for a page that
-- draws the blessings or divines table: the blessing follows them through the gadget.
function p.blessingInputs(frame)
    local out = {}
    for _, one in ipairs(T.values('Divinity', 'blessings').inputs or {}) do
        out[#out + 1] = T.pageInput({ name = one.name, label = one.label })
    end
    return frame:preprocess(table.concat(out))
end

-- Every bonus the game scales by God Rank, one line each: where it comes from,
-- then what each rank adds. A source the data names nowhere is Divinity's own.
function p.godRanks(frame)
    local out = {}
    for _, one in ipairs(T.rows('Divinity', 'godRanks')) do
        local per = (one.past or 0) > 0 and (' per God Rank above ' .. one.past) or ' per God Rank'
        local says
        if one.gods then
            local gods = {}
            for _, god in ipairs(one.gods) do gods[#gods + 1] = '[[' .. god .. ']]' end
            says = '{1 + {{Numdisplay|' .. one.perRank .. '}}' .. per .. '}x higher Blessing bonus for ' ..
                table.concat(gods, ', ')
        elseif one.form == 'power' then
            says = '{1 + its bonus}x ' .. one.stat .. per .. ', multiplied together'
        elseif one.perRank then
            says = '+{{Numdisplay|' .. one.perRank .. '}}% ' .. one.stat .. per
        else
            says = '+% ' .. one.stat .. per
        end
        local from = 'Innate'
        if one.name then
            from = one.system ~= one.name and ('[[' .. one.page .. '|' .. one.system .. ']]: ' .. one.name)
                or ('[[' .. one.page .. '|' .. one.name .. ']]')
        end
        out[#out + 1] = '* ' .. from .. ' &ndash; ' .. says ..
            (one.note and ('<br><small>' .. one.note .. '</small>') or '')
    end
    return frame:preprocess(table.concat(out, '\n'))
end

-- The minor link bonus's rule in words, then a calculator of the multiplier the Coral Kid upgrade's
-- screen shows and the factor the code applies, by Divinity level and the upgrade's level (the data
-- page's minorLink), as a table with each formula in words, and the generated note where the two differ.
function p.minorLink(frame)
    local one = T.values('Divinity', 'values').minorLink[1]
    local out = { "Minor link bonus = " .. one.rule,
        T.calculator({ name = 'minorLink', inputs = one.inputs, outputs = one.outputs, frame = frame }) }
    if one.note then out[#out + 1] = "<small>" .. one.note .. "</small>" end
    return frame:preprocess(table.concat(out, '\n'))
end

-- The Polytheism talent's bonus by its level and the multiplier it gives Divinity points, from a box
-- for the talent's level (the data page's polytheism), as a table with each formula in words.
function p.polytheism(frame)
    local one = T.values('Divinity', 'values').polytheism[1]
    local out = { T.calculator({ name = 'polytheism', inputs = one.inputs, outputs = one.outputs, frame = frame }) }
    return frame:preprocess(table.concat(out, '\n'))
end

return p
