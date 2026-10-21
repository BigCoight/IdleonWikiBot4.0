local p = {}

local Lookup = require('Module:ItemLookup')
local Sources = require('Module:ItemSources')

-- An item's tooltip, as {{ItemDetails}} draws it: the values
-- [[Template:ItemDetails/tooltipbox]] shows, read in one query.

-- A stamp's material is named in its own query (`material`): Cargo refuses ItemData's own name in a
-- query that also joins ItemData under an alias.
local TABLES = 'ItemData,CardData,StampData,FishingToolkits'

local JOIN = 'ItemData.InternalName=CardData.Item,' ..
    'ItemData.InternalName=StampData.Item,' ..
    'ItemData.InternalName=FishingToolkits.Item'

local FIELDS = table.concat({
    'ItemData.Name=Name', 'ItemData.InternalName=Internal', 'ItemData.ItemClass=Class',
    'ItemData.LevelReqToEquip=Level', 'ItemData.WeaponPower=WeaponPower',
    'ItemData.SkillPower=SkillPower', 'ItemData.Speed=UseSpeed',
    'ItemData.Strength=STR', 'ItemData.Agility=AGI', 'ItemData.Wisdom=WIS',
    'ItemData.Luck=LUCK', 'ItemData.Defence=Defence', 'ItemData.Reach=Reach',
    'ItemData.UpgradeSlotsLeft=Upgrade', 'ItemData.Misc1=MISC',
    'ItemData.Misc2=MISC2', 'ItemData.Description=Description',
    'CardData.Category=CardSet', 'CardData.Effect=CardEffect',
    'CardData.Bonus=CardBonus', 'CardData.TierRequirement=TierReq',
    'StampData.EffectText=StampEffect', 'StampData.MaterialItem=StampMatItem',
    'FishingToolkits.FishingSpeed=FishSpeed',
    'FishingToolkits.FishingPower=FishPower',
    'FishingToolkits.FishingExp=ExpBonus',
    'FishingToolkits.Depth1=GreenDepth', 'FishingToolkits.Depth2=YellowDepth',
    'FishingToolkits.Depth3=RedDepth', 'FishingToolkits.Depth4=PurpleDepth',
}, ',')

-- Numbers the box draws only above zero. Zero is the game holding no value.
local NUMBERS = {
    'WeaponPower', 'SkillPower', 'UseSpeed', 'STR', 'AGI', 'WIS', 'LUCK',
    'Defence', 'Reach', 'Upgrade', 'FishSpeed', 'FishPower', 'ExpBonus',
    'GreenDepth', 'YellowDepth', 'RedDepth', 'PurpleDepth',
}

-- Words the box draws as given, where the game has written one.
local WORDS = { 'Class', 'MISC', 'MISC2' }

-- Values the game writes where there is nothing to say.
local NOTHING = { [''] = true, ['0'] = true, ['None'] = true, ['Null'] = true }

-- A level requirement of 1 is no requirement.
local NO_REQUIREMENT = 1

--- A value made safe for the tooltip. The box is HTML written as entities,
--- inside a `data-simple-tooltip` attribute: a line break is written the same
--- way, and a double quote would end the attribute.
local function safe(text)
    local said = mw.ustring.gsub(text, '"', '&quot;')
    -- `@` is the game's line break, padded with runs of them.
    said = mw.ustring.gsub(said, '%s*@[%s@]*', '&lt;br&gt;')
    return (mw.ustring.gsub(said, '^&lt;br&gt;', ''))
end

-- The mark the game leaves where a number goes. The box draws the number
-- beside the sentence.
local function unmarked(text)
    return (mw.ustring.gsub(text, '[{}@]', ''))
end

-- How many sources a tooltip names before it counts the rest.
local SOURCES_MOST = 3

-- A card is drawn at seven star tiers, the bonus times 1 to 7.
local CARD_TIERS = 7

-- A number as `{{Numdisplay}}` shows it, without its own hover: a tooltip
-- cannot hold another.
local function shown(frame, number)
    local said = frame:expandTemplate { title = 'Numdisplay', args = { number } }
    return (mw.ustring.gsub(said, '<[^>]+>', ''))
end

--- The materials one craft takes, as the anvil lists them: the recipe's own,
-- not the materials those are made of. '' for an item no recipe makes.
local function recipe(frame, internal)
    local rows = mw.ext.cargo.query('ItemRecipeSteps,ItemData',
        'ItemData.Name=Name,ItemRecipeSteps.Quantity=Quantity', {
            join = 'ItemRecipeSteps.Item=ItemData.InternalName',
            where = 'ItemRecipeSteps.Recipe="' .. internal .. '" AND ItemRecipeSteps.Indent=0',
            orderBy = 'ItemRecipeSteps.Ordering', limit = '20' })
    local out = {}
    for _, one in ipairs(rows) do
        out[#out + 1] = shown(frame, one.Quantity) .. ' ' .. one.Name
    end
    return table.concat(out, ', ')
end

--- A card's bonus with its mark filled by every star tier: `+{ Base HP` at
-- a bonus of 12 is `+12/24/36/48/60/72/84 Base HP`.
local function tiers(effect, bonus)
    local rate = tonumber(bonus)
    if rate == nil then return unmarked(effect) end
    local each = {}
    for tier = 1, CARD_TIERS do
        each[#each + 1] = string.format('%g', rate * tier)
    end
    local said = mw.ustring.gsub(effect, '{', function() return table.concat(each, '/') end)
    return unmarked(said)
end

local function given(value)
    return value ~= nil and not NOTHING[mw.text.trim(value)]
end

--- The tooltip for an item, or '' where no single item has the name.
--
-- @param 1 the item's name or page title
function p.tooltip(frame)
    local row = Lookup.named(frame.args[1], TABLES, FIELDS, JOIN)
    if row == nil then return '' end

    local args = { Item = row.Name, Type = row.Type }
    local level = tonumber(row.Level)
    if level and level > NO_REQUIREMENT then args.Level = row.Level end
    for _, key in ipairs(NUMBERS) do
        local number = tonumber(row[key])
        if number and number > 0 then args[key] = row[key] end
    end
    for _, key in ipairs(WORDS) do
        if given(row[key]) then args[key] = safe(row[key]) end
    end
    if given(row.Description) then args.Description = safe(row.Description) end

    if given(row.CardEffect) then
        args.Type = (row.CardSet or '') .. ' Card'
        args.Bonus = safe(tiers(row.CardEffect, row.CardBonus))
        if given(row.TierReq) then args.TierReq = row.TierReq end
    elseif given(row.StampEffect) then
        args.Bonus = safe(unmarked(row.StampEffect))
        local material = given(row.StampMatItem) and Lookup.one(row.StampMatItem) or nil
        if material and given(material.Name) then args.StampMat = safe(material.Name) end
    end

    if given(row.Internal) then
        local made = recipe(frame, row.Internal)
        if made ~= '' then args.Recipe = safe(made) end
        local from = Sources.brief(row.Internal, row.Name, SOURCES_MOST)
        if from ~= '' then args.Sources = safe(from) end
    end

    return frame:expandTemplate { title = 'ItemDetails/tooltipbox', args = args }
end

return p