-- Reads the companion data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives in the tables of Module:Companion/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.store   emits one CompanionStore per companion. Data:Companions calls
--           this, and that is what fills the Cargo table.
-- p.count   how many companions the data holds, for a page that wants to say.
-- p.table   one banner's companions, drawn by Module:GameTable, with the notes
--           on Data:Companion Notes. Template:CompanionTable calls it.

local T = require('Module:GameTable')
local p = T.subject('Companion', {})

local value = T.asText

-- The upgraded copy's effect as stored: where the game's text for it is the
-- companion's own, it says so, so the row shows both and the table's own test (an
-- upgraded effect equal to the effect is hidden) does not hide it.
local function upgradedEffect(c)
    if c.effectUpgraded ~= nil and c.effectUpgraded == c.effect then
        return c.effectUpgraded .. ' (no change in bonus)'
    end
    return c.effectUpgraded
end

function p.store(frame)
    local out = {}
    for _, c in ipairs(T.rows('Companion', 'companions')) do
        local ch = c.chances or {}
        out[#out + 1] = table.concat({
            '{{CompanionStore',
            '|name=', value(c.name),
            '|nameKey=', value(c.nameKey),
            '|internal=', value(c.internalName),
            '|order=', value(c.order),
            '|effect=', value(c.effect),
            '|bonus=', value(c.bonus),
            '|effectUpgraded=', value(upgradedEffect(c)),
            '|bonusUpgraded=', value(c.bonusUpgraded),
            '|recycle=', value(c.recycleCrystals),
            '|power=', value(c.tournamentPower),
            '|powerPlus=', value(c.tournamentPowerPlus),
            '|upgradeCost=', value(c.upgradeCost),
            '|group=', value(c.group),
            '|band=', value(c.band),
            '|chance1=', value(ch[1]),
            '|chance2=', value(ch[2]),
            '|chance3=', value(ch[3]),
            '|chance4=', value(ch[4]),
            '|chance5=', value(ch[5]),
            '|bundle=', value(c.bundle),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    return #T.rows('Companion', 'companions')
end

-- The editors' notes: Data:Companion Notes, one {{CompanionNote|<name>|...}} each.
local NOTES = 'Data:Companion Notes'

-- The row colour of each rarity band (band 0 the rarest); band 4, the commons,
-- is uncoloured. A note's colour by name, or as a CSS value.
local BAND = {
    [0] = 'rgba(140, 196, 255, 0.98)',
    [1] = 'rgba(255, 200, 63, 0.7)',
    [2] = 'rgba(251, 193, 255, 0.7)',
    [3] = 'rgba(100, 242, 94, 0.4)',
}
local COLOUR = { Blue = BAND[0], Yellow = BAND[1], Purple = BAND[2], Green = BAND[3] }
-- Banners given out rather than pulled carry no band.
local GIVEN = { ['Exclusive Pets'] = 'rgba(255, 159, 150, 0.75)', ['Spectacular Pets'] = 'rgba(241, 186, 72, 0.75)' }

local function set(text) return text ~= nil and text ~= '' end

local function colourOf(c, note)
    if BAND[c.band] then return BAND[c.band] end
    local named = note.colour or note.color
    if set(named) then return COLOUR[named] or named end
    return GIVEN[c.group]
end

-- Each food tier's chance, as a chip with the food's icon. A banner given out
-- has none: a dash.
local function chances(c)
    local chips = {}
    for tier, chance in ipairs(c.chances or {}) do
        chips[#chips + 1] = '<span class="gt-chip"><span class="gt-value">{{Icons|Pet_Food_' .. (tier - 1) ..
            '}} ' .. value(chance) .. '%</span></span>'
    end
    if #chips == 0 then return '&mdash;' end
    return '<div class="gt-chips">' .. table.concat(chips) .. '</div>'
end

-- The bonus, the upgraded bonus under it where the upgrade is released (a note's
-- hasUpgrade), then the note and its source.
local function effect(c, note)
    local out = { value(c.effect) }
    local upgraded = upgradedEffect(c)
    if set(note.hasUpgrade) and set(upgraded) then
        out[#out + 1] = "<br/>'''Upgraded:''' " .. upgraded
    end
    -- Where the game stops counting the bonus, which only an upgraded pet passes.
    if set(note.hasUpgrade) and set(c.capNote) then out[#out + 1] = '<br/>' .. c.capNote end
    if set(note.note) then out[#out + 1] = '<br/><small>' .. note.note .. '</small>' end
    if set(note.source) then out[#out + 1] = "<br/><small>'''Source''': " .. note.source .. '</small>' end
    return table.concat(out)
end

local POWER = '[[File:Tournament Power.png|link=]] '

local function power(c, note)
    if c.tournamentPower == nil then return '&mdash;' end
    local out = POWER .. T.amount(c.tournamentPower)
    if set(note.hasUpgrade) and c.tournamentPowerPlus ~= nil then
        out = out .. "<br/>'''Upgraded:''' " .. POWER .. T.amount(c.tournamentPowerPlus)
    end
    return out
end

local CRYSTALS = ' {{ItemDisplay|Pet Crystal}}s'

local function crystals(amount)
    if amount == nil then return '&mdash;' end
    return T.amount(amount) .. CRYSTALS
end

-- A Pet Mart price is paid exactly, so it is written in full.
local function petMart(note)
    if not (set(note.inPetMart) and set(note.petMartPrice)) then return '&mdash;' end
    return mw.getContentLanguage():formatNum(tonumber(note.petMartPrice) or 0) .. CRYSTALS
end

--- One banner's companions: {{#invoke:Companion|table|group=Legacy}}. also= adds
--- a second banner (the wiki's Exclusive tab holds Spectacular Pets too).
function p.table(frame)
    local args = frame.args
    local groups = { [mw.text.trim(args.group or '')] = true }
    if set(args.also) then groups[mw.text.trim(args.also)] = true end
    local notes = T.notes(NOTES, 'CompanionNote')
    local rows = {}
    for _, c in ipairs(T.rows('Companion', 'companions')) do
        if groups[c.group] then
            local note = notes.get('Companions', c.name) or {}
            local image = set(note.image) and note.image or (c.name .. ' Idle.gif')
            local colour = colourOf(c, note)
            rows[#rows + 1] = { key = c.name, line = colour and ('class="gt-tint" style="--gt-row:' .. colour .. ';"'), cells = {
                picture = '[[File:' .. image .. '|90px|link=]]',
                name = c.name,
                chances = chances(c),
                effect = effect(c, note),
                power = power(c, note),
                upgrade = set(note.hasUpgrade) and crystals(c.upgradeCost) or '&mdash;',
                petMart = petMart(note),
                recycle = crystals(c.recycleCrystals),
            } }
        end
    end
    local problems = notes.problems('Companions')
    return frame:preprocess(T.draw(frame, {
        name = 'Companions',
        class = 'wikitable',
        columns = {
            { id = 'picture', head = 'colspan="2" | Pet', role = 'image' },
            { id = 'name' },
            { id = 'chances', head = 'Chances' },
            { id = 'effect', head = 'Effect', role = 'long' },
            { id = 'power', head = 'Tournament Power' },
            { id = 'upgrade', head = 'Upgrade Cost' },
            { id = 'petMart', head = 'Pet Mart' },
            { id = 'recycle', head = 'Crystals For Recycle' },
        },
        rows = rows,
    })) .. table.concat(problems, '\n')
end

return p
