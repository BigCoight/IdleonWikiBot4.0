local V = require('Module:Values')
local p = {}

local Lookup = require('Module:ItemLookup')
local Sources = require('Module:ItemSources')
local Cards = require('Module:CardTable')

-- Draws an item's infobox from the bot's Cargo tables. Called by
-- {{ItemInfobox}}.
--
-- One of four shapes, in this order: a card, a stamp, a fishing toolkit, or an
-- ordinary item. The shape follows the data -- a `CardData` row makes it a
-- card, a `StampData` row a stamp -- not the item's `Type`.
--
-- Stores nothing.

-- How fast a weapon swings, in the game's own words.
local SPEED = {
    [0] = 'Immobile', 'Molasses', 'Sluggish', 'Slower', 'Slow', 'Medium',
    'Quick', 'Fast', 'Faster', 'Turbo', 'Supersonic', 'Warpspeed',
}

-- Level requirements at or below this are no requirement: a character starts at
-- level 1, and half the items carrying one say 1.
local NO_REQUIREMENT = 1

-- Types whose picture is several pictures. The gallery captions are the wiki's.
local GALLERY = {
    Statue = { { '', 'Normal' }, { ' Gold', 'Gold' }, { ' Void', 'Onyx' },
               { ' Zenith', 'Zenith' } },
    Nametag = { { '', 'Item Icon' }, { ' Nameplate', 'Nameplate' } },
    ['Chat Ring'] = { { '', 'Item Icon' }, { ' Chat Box', 'Chat Message' } },
    Cape = { { '', 'Item Icon' }, { ' Full Spread', 'Full View' } },
}

-- A sentence with the game's marks taken out: `+{% Catching Away Gains` reads
-- `+% Catching Away Gains`. `{`, `}` and `@` are where the running game writes
-- a number, and the box shows the number in its own row.
local function unmarked(text)
    if text == nil then return '' end
    return (text:gsub('[{}@]', ''))
end

--- The game's text with its line breaks drawn.
--
-- `@` is how the game writes a new line, and it pads a box with runs of them
-- -- `better the boost! @ @ @ @ @ @ @ @ @ You can view` is one line break in
-- the game. A run, spaces and all, is one break here.
-- An item's description as the tooltip shows it: `@` breaks a line, and a `{`
-- beside a digit is the tooltip font's plus sign ("Dungeon Rank 10{" reads
-- "Dungeon Rank 10+", "give it {1 all stat" reads "give it +1 all stat").
local function lines(text)
    if text == nil then return '' end
    local said = mw.ustring.gsub(text, '%s*@[%s@]*', '<br>')
    said = mw.ustring.gsub(mw.ustring.gsub(said, '(%d){', '%1+'), '{(%d)', '+%1')
    return (mw.ustring.gsub(said, '^<br>', ''))
end

local blank = V.blank

--- One row, or nothing where there is no value to show.
local function row(out, label, value)
    if blank(value) then return end
    out[#out + 1] = '<data><label>' .. label .. '</label><default>' ..
        value .. '</default></data>'
end

local function group(out, header, rows)
    local kept = {}
    for _, one in ipairs(rows) do
        if one ~= nil and one ~= '' then kept[#kept + 1] = one end
    end
    if #kept == 0 then return end
    out[#out + 1] = '<group><header>' .. header .. '</header>' ..
        table.concat(kept) .. '</group>'
end

--- Rows side by side, every one drawn; a blank value shows as `-`. A fishing
-- toolkit's depths and bonuses, laid out as the box it replaces laid them.
local function side_by_side(name, pairs_list)
    local out = { '<group name="' .. name .. '" layout="horizontal">' }
    for _, one in ipairs(pairs_list) do
        out[#out + 1] = '<data><label>' .. one[1] .. '</label><default>' ..
            (blank(one[2]) and '-' or one[2]) .. '</default></data>'
    end
    out[#out + 1] = '</group>'
    return table.concat(out)
end

--- The rows of one group, built into a list this can hand to `group`.
local function rows_of(pairs_list)
    local out = {}
    for _, one in ipairs(pairs_list) do
        row(out, one[1], one[2])
    end
    return out
end

local function picture(name, kind, file)
    local shots = GALLERY[kind]
    if shots == nil then
        -- A file name, which PortableInfobox's <image> draws as the box's
        -- image and links to the file. `file` is the picture the item data
        -- names where it is not `<name>.png`.
        return 'File:' .. (file or (name .. '.png'))
    end
    local out = { '<gallery>' }
    for _, shot in ipairs(shots) do
        out[#out + 1] = 'File:' .. name .. shot[1] .. '.png|' .. shot[2]
    end
    out[#out + 1] = '</gallery>'
    return table.concat(out, '\n')
end

-- A craftable item's sell price: its raw materials summed, each at its own
-- price. Not the game's `SellPrice`, which is a different number -- Wooden
-- Spear is 265 in the files and 7 here.
--
-- The materials are the recipe's leaves, a leaf being a step no deeper step
-- follows. Nil where the item is not craftable.
local function craft_value(internal)
    local steps = mw.ext.cargo.query(
        'ItemRecipeSteps,ItemData',
        'ItemRecipeSteps.Indent=Indent,ItemRecipeSteps.Quantity=Quantity,' ..
        'ItemData.SellPrice=SellPrice',
        {
            join = 'ItemRecipeSteps.Item=ItemData.InternalName',
            where = 'ItemRecipeSteps.Recipe="' .. internal .. '"',
            orderBy = 'ItemRecipeSteps.Ordering',
            limit = '500',
        })
    if #steps == 0 then return nil end
    local total = 0
    for at, one in ipairs(steps) do
        local next_one = steps[at + 1]
        local deeper = next_one ~= nil and
            tonumber(next_one.Indent or 0) > tonumber(one.Indent or 0)
        if not deeper then
            total = total + (tonumber(one.Quantity) or 0) * (tonumber(one.SellPrice) or 0)
        end
    end
    return total
end

local function one_row(table_name, fields, internal)
    local got = mw.ext.cargo.query(table_name, fields,
        { where = 'Item="' .. internal .. '"', limit = '1' })
    return got[1]
end

-- A set's sentence with its mark filled in. `{` is the bonus and `}` the bonus
-- as a multiplier, so 25 gives `+25%` one way and `1.25x` the other.
local function filled(effect, bonus)
    if blank(effect) then return '' end
    local number = tonumber(bonus) or 0
    local whole = (number % 1 == 0) and string.format('%d', number) or tostring(number)
    local said = effect:gsub('{', whole)
    return (said:gsub('}', V.figure(1 + number / 100)))
end

-- `Module:SetTable` draws the same sentence for a whole set.
p.filled = filled

--- A card's chance: its own monster's, else the best other source's, named; where that source
--- rolls the card on the player's play, the roll in words; else nothing.
local function dropChance(card)
    local shown = not blank(card.DropChance) and ('{{Chancedisplay|' .. card.DropChance .. '}}')
        or (not blank(card.DropFormula) and card.DropFormula) or ''
    if shown == '' then return '' end
    return shown .. (blank(card.DropSource) and '' or (' (' .. card.DropSource .. ')'))
end

--- The Type row: a link to the type's page where it has one, the game's own
--- word where it does not.
--
-- 53 of the 116 types have no page, so linking every one of them would put a
-- red link on the box of the items carrying them. `exists` is an expensive
-- parser call and a page is allowed 100, which is ample for the one this asks.
local function kind_link(frame, kind)
    local plural = frame:preprocess('{{Pluralizer|' .. kind .. '}}')
    local page = mw.title.new(plural)
    if page and page.exists then
        return '[[' .. plural .. ']]'
    end
    return kind
end

--- The level a reader has to reach, or '' where there is none to reach.
local function required_level(one)
    local said = one.LevelReqToEquip
    if blank(said) then said = one.Level end
    if blank(said) then return '' end
    return (tonumber(said) or 0) > NO_REQUIREMENT and said or ''
end

-- A card's bonus at each star, side by side: the bonus times one through
-- `most`. Seven on a card's own page, six on the item it depicts.
--
-- `from` is the star the row starts on. A bonus row starts on Star0, the
-- unlevelled card; a tier requirement row starts on Star1, because it says what
-- reaching that star costs and there is nothing to pay for the one you have.
local function stars(bonus, most, from)
    local number = tonumber(bonus)
    if number == nil then return '' end
    from = from or 0
    local out = { '<group layout="horizontal">' }
    for at = 1, most do
        out[#out + 1] = '<data><label>[[File:Star' .. (at - 1 + from) ..
            '.png|class=CardStar|link=]]</label><default>' ..
            string.format('%g', number * at) .. '</default></data>'
    end
    out[#out + 1] = '</group>'
    return table.concat(out)
end

-- What the tier group is headed, and the note the old box hovered on it.
local TIER_HEADER = '{{Tooltip|Number of cards since unlocking previous tier ' ..
    'required to unlock indicated tier.|Tier Requirements<sup>*</sup>|nocolor=true}}'

--- What reaching each star costs, down the side of the box.
--
-- The curve is `Module:CardTable`'s, which draws the same numbers across a
-- card list.
--
-- Not `stars`, which multiplies: this curve is not a multiple of anything, and
-- drawing it as one said a 7-star Floofie cost 21 cards rather than 43,935.
local function tier_costs(requirement, name, most)
    local costs = Cards.costs(requirement, name, most)
    if #costs == 0 then return '' end
    -- Star0 costs nothing; its column keeps each star over its own column in
    -- the bonus row above.
    local out = { '<group layout="horizontal"><data><label>[[File:Star0.png|' ..
        'class=CardStar|link=]]</label><default>&mdash;</default></data>' }
    for at, cost in ipairs(costs) do
        out[#out + 1] = '<data><label>[[File:Star' .. at ..
            '.png|class=CardStar|link=]]</label><default>{{Numdisplay|' ..
            string.format('%d', cost) .. '}}</default></data>'
    end
    out[#out + 1] = '</group>'
    return table.concat(out)
end

function p.render(frame)
    local given = frame.args[1] or frame.args.item or ''
    local one, problem = Lookup.one(given, table.concat({
        'Picture', 'Type', 'ItemClass', 'LevelReqToEquip', 'Level', 'Rarity', 'WeaponPower',
        'SkillPower', 'Speed', 'Strength', 'Agility', 'Wisdom', 'Luck', 'Misc1',
        'Misc2', 'MaxCharge', 'Reach', 'UpgradeSlotsLeft', 'Defence', 'Skill',
        'Description', 'SellPrice', 'Tier', 'Family',
    }, ','))
    if problem then return problem end

    local internal = one.InternalName
    local name = one.Name or mw.title.getCurrentTitle().subpageText
    local kind = one.Type or ''
    local card = one_row('CardData', 'Effect,Bonus,TierRequirement,Category,Ordering,DropChance,DropSource,DropFormula', internal)
    local stamp = one_row('StampData', 'EffectText,MaterialItem,ItemId', internal)
    local toolkit = one_row('FishingToolkits',
        'Depth1,Depth2,Depth3,Depth4,FishingExp,FishingSpeed,FishingPower', internal)
    local statue = one_row('StatueData', 'Effect', internal)
    local sets = mw.ext.cargo.query('ItemSets', 'SetName,Effect,Bonus',
        { where = 'Item="' .. internal .. '"', limit = '1' })

    local out = {}
    -- `SlabOrder` is the Slab's own number, counted from 1.
    local slab = ''
    if not blank(one.SlabOrder) then
        slab = '<data source="slab"><default><div class="SlabBadge" style="display:inline-flex; align-items:center; ' ..
            'gap:4px; font-weight:bold">[[File:The Slab Icon.png|24px|link=The Slab]]' ..
            '[[The Slab|#' .. one.SlabOrder .. ']]</div></default></data>'
    end
    out[#out + 1] = '<title><default>' .. name .. '</default></title>'
    -- The Slab's number sits under the picture: in the title it covered the
    -- name's first letters.
    out[#out + 1] = '<panel><section><image><default>' ..
        picture(name, kind, not blank(one.Picture) and one.Picture or nil) .. '</default>' ..
        (blank(one.Description) and ''
            or ('<caption><default>' .. lines(one.Description) .. '</default></caption>')) ..
        '</image>' .. slab .. '</section></panel>'

    if kind == 'Trophy' then
        group(out, 'Character Effect',
              rows_of({ { 'Title', '[[File:' .. name .. '_Title.png|link=]]' } }))
    end

    -- A card's own rows go in the last group with the sell price and the
    -- source, under one heading. Two groups both headed Other is what it read
    -- as when they were separate.
    local extra = {}
    if card then
        group(out, 'Card Bonus', rows_of({ { 'Effect', unmarked(card.Effect) },
            { 'Limit', Cards.capNote(name) or '' } }))
        out[#out + 1] = stars(card.Bonus, 7)
        local costs = tier_costs(card.TierRequirement, name, 6)
        if costs ~= '' then
            out[#out + 1] = '<header>' .. TIER_HEADER .. '</header>'
            out[#out + 1] = costs
        end
        extra = {
            { 'Dropchance', dropChance(card) },
            -- The set's picture and a link to it, as the card box it replaces
            -- drew them.
            { 'Category', blank(card.Category) and '' or
                ('[[File:' .. card.Category .. '_Cardset.png|24px|link=]] [[Cards#' ..
                 card.Category .. '|' .. card.Category .. ']]') },
            { 'Order', card.Ordering },
        }
    elseif stamp then
        local material = stamp.MaterialItem or ''
        if material ~= '' then
            local got = mw.ext.cargo.query('ItemData', 'Name',
                { where = 'InternalName="' .. material .. '"', limit = '1' })
            if got[1] then material = '{{ItemDisplay|' .. got[1].Name .. '}}' end
        end
        -- Type is drawn once, by the Other group below.
        group(out, 'Stamp Info', rows_of({
            { 'Number', stamp.ItemId },
            { 'Bonus', unmarked(stamp.EffectText) },
            { 'Material', material },
        }))
    elseif toolkit then
        out[#out + 1] = '<header>Fishing Stats</header>' ..
            side_by_side('FishDepth', {
                { '[[File:Fishing Depth G.png|class=FishDepth|link=]]', toolkit.Depth1 },
                { '[[File:Fishing Depth Y.png|class=FishDepth|link=]]', toolkit.Depth2 },
                { '[[File:Fishing Depth R.png|class=FishDepth|link=]]', toolkit.Depth3 },
                { '[[File:Fishing Depth P.png|class=FishDepth|link=]]', toolkit.Depth4 },
            }) ..
            side_by_side('FishBonus', {
                { 'Fish Exp', toolkit.FishingExp },
                { 'Fish Speed', toolkit.FishingSpeed },
                { 'Fish POW', toolkit.FishingPower },
            })
    else
        group(out, 'Requirements', rows_of({
            { 'Class', one.ItemClass },
            { 'Level', required_level(one) },
        }))
        if #sets > 0 and not blank(sets[1].SetName) then
            group(out, 'Set Info', rows_of({
                { 'Set(s)', '[[Equipment_Sets#' .. sets[1].SetName .. '|' ..
                            sets[1].SetName .. ']]' },
                { 'Effect', filled(sets[1].Effect, sets[1].Bonus) },
            }))
        end
        local speed = ''
        if not blank(one.Speed) then
            speed = one.Speed .. (SPEED[tonumber(one.Speed)] and
                    (' (' .. SPEED[tonumber(one.Speed)] .. ')') or '')
        end
        group(out, 'Stats', rows_of({
            { 'Weapon Power', one.WeaponPower },
            { (one.Skill or 'Skill') .. ' Power', one.SkillPower },
            { 'Bonus', statue and unmarked(statue.Effect) or '' },
            { 'Speed', speed },
            { 'Strength', one.Strength },
            { 'Agility', one.Agility },
            { 'Wisdom', one.Wisdom },
            { 'Luck', one.Luck },
            { 'Reach', one.Reach },
            { 'Misc', one.Misc1 },
            { 'Misc2', one.Misc2 },
            { 'Max Charge', blank(one.MaxCharge) and '' or (one.MaxCharge .. '%') },
            { 'Defence', one.Defence },
            { 'Upgrade Slots', one.UpgradeSlotsLeft },
        }))
    end

    -- The card depicting this item, which is not the same as this item being a
    -- card: an ore, a log, a fish and a bug each have one. The card's `Monster`
    -- column holds the internal name of what it depicts. Only a card in one of
    -- the game's Resources categories depicts an item: a monster card's
    -- `Monster` can share an item's internal name (`Crystal6` is both the
    -- Crystal Cuttlefish and Gem to W7) without depicting it.
    --
    -- Held back until the item's own rows are drawn, so the page is about the
    -- item before it is about the card of it.
    local depicted = {}
    if card == nil then
        local depicts = mw.ext.cargo.query('CardData,ItemData',
            'ItemData.Name=Name,CardData.Effect=Effect,CardData.Bonus=Bonus,' ..
            'CardData.Category=Category,CardData.DropChance=DropChance',
            {
                join = 'CardData.Item=ItemData.InternalName',
                where = 'CardData.Monster="' .. internal .. '" AND CardData.Category LIKE "%Resources"',
                limit = '1',
            })
        if #depicts > 0 then
            local its = depicts[1]
            group(depicted, 'Card Info', rows_of({
                { 'Card', '{{ItemDisplay|' .. its.Name .. '|24}}' },
                { 'Effect', unmarked(its.Effect) },
                { 'Category', its.Category },
                { 'Dropchance', blank(its.DropChance) and ''
                    or ('{{Chancedisplay|' .. its.DropChance .. '}}') },
            }))
            -- Six here, seven on the card's own page.
            depicted[#depicted + 1] = stars(its.Bonus, 6)
        end
    end

    -- The craft value where there is one, the game's price otherwise.
    local worth = craft_value(internal) or tonumber(one.SellPrice)
    local price = ''
    if worth ~= nil and worth ~= 0 then
        price = '{{Coindisplay|' .. string.format('%d', worth) .. '}}'
    end
    -- A card's own rows lead and the source closes, as the card box this
    -- replaces ordered them.
    local last = {}
    for _, one in ipairs(extra) do last[#last + 1] = one end
    -- A card cannot be sold: its infobox has no Sell Price row.
    local first = { 'Sell Price', card and '' or price }
    local second = { 'Type', blank(kind) and '' or kind_link(frame, kind) }
    -- A fishing toolkit's Type leads its Sell Price, as the toolkit box had it.
    if toolkit then first, second = second, first end
    for _, one in ipairs({
        first,
        second,
        -- `Rarity` is the word already -- Bronze, Granite, Molten -- not a
        -- number standing for one.
        { 'Rarity', one.Rarity },
        { 'Tier', one.Tier },
        { 'Family', one.Family },
        { 'Source', Sources.summary(internal, name) },
    }) do last[#last + 1] = one end
    group(out, (card or toolkit) and 'Other Details' or 'Other', rows_of(last))
    for _, one_part in ipairs(depicted) do out[#out + 1] = one_part end

    -- WikiSEO sets the page's image and summary; PageImages uses that image as
    -- the search thumbnail. An item icon is below the size PageImages picks on
    -- its own, so the image is named here.
    local summary = 'Type: ' .. kind
    if not blank(one.Description) then
        summary = summary .. ' ' .. mw.ustring.gsub(lines(one.Description), '<br>', ' ')
    end
    -- The empty first argument is `{{#seo: |image=...}}`'s: the function
    -- refuses a call with no unnamed argument at all.
    frame:callParserFunction('#seo', { '', image = name .. '.png', description = summary })
    return frame:preprocess('{{TableNotes|note=ItemWrittenSourceStore|what=source}}' .. '<templatestyles src="Template:Infobox/styles.css" /><infobox>' .. table.concat(out) .. '</infobox>')
end

return p