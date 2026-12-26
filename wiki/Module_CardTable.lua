local p = {}
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

-- Lists the cards of a set. Called by {{CardTable}}.
--
-- The columns are fixed, because a card list has one shape: the effect, what it
-- is worth at each star, what each star costs, and how often the card drops.

-- Cards the game prices on its own curve rather than the usual one.
local ODD_CARD = { ['Chaotic Chizoar Card'] = 1.5 }

-- How many stars a card can reach.
local STARS = 6

-- How many cards one set may hold.
local MOST = '500'

--- What reaching each star costs, in cards found since the star before it.
--
-- The game's own curve: a tier's total is
-- `ceil(requirement * (i + 1 + floor(i/3) + 16*floor(i/4) + 100*floor(i/5))^2)`,
-- and what a reader wants is the step from the tier before, so each total has
-- the one under it taken off. Chaotic Chizoar is priced
-- `1.5 * (i + 1 + floor(i/3))^2` instead.
--
-- Shared with `Module:ItemBox`, which draws the same numbers down the side of a
-- card's infobox.
--
-- @param requirement the card's `TierRequirement`
-- @param name the card's page name, for the one card priced differently
-- @param most how many stars to price
-- @return a list of numbers, empty where the card has no requirement
function p.costs(requirement, name, most)
    local number = tonumber(requirement)
    if number == nil or number == 0 then return {} end
    local odd = ODD_CARD[name]

    local function total(at)
        if odd then
            return math.ceil(odd * (at + 1 + math.floor(at / 3)) ^ 2)
        end
        return math.ceil(number * (at + 1 + math.floor(at / 3) +
            16 * math.floor(at / 4) + 100 * math.floor(at / 5)) ^ 2)
    end

    local out = {}
    for at = 0, most - 1 do
        out[#out + 1] = total(at) - (at > 0 and total(at - 1) or 0)
    end
    return out
end

--- A number as a reader writes it, whole where it is whole.
local figure = T.figure

-- The mark the game leaves where a number goes. `+{% Base HP` is the sentence
-- and the columns beside it are the numbers, so the mark comes out.
local function unmarked(text)
    if text == nil then return '' end
    return (text:gsub('[{}@]', ''))
end

--- A card's effect with its mark filled per tier: `{` is the bonus once for
--- every tier (`Card.bonus_curve`, the bonus a tier, which `CardData.Bonus`
--- carries), `}` one plus it in hundredths. A card counts its tiers from 1, the
--- base; each star is a tier more.
local function filled(text, bonus)
    if text == nil then return '' end
    if not bonus then return unmarked(text) end
    local curve = { kind = 'add', per = bonus, counter = 'tier' }
    return T.text((text:gsub('@', ' ')), { ['{'] = PerLevel.text(curve), ['}'] = PerLevel.text(curve, 'multi') })
end

--- The note on a card whose bonus the game stops counting short of its seventh
--- tier (the bot's, `capped` of Module:Cards/data.json); nil for any other card.
--- Shared with `Module:ItemRows` and `Module:ItemBox`, which draw the same cards.
local capped
function p.capNote(name)
    if not capped then
        capped = {}
        for _, one in ipairs(T.rows('Cards', 'capped')) do capped[one.name] = one.capNote end
    end
    return capped[name]
end

--- The list.
--
-- @param category one or more `CardData.Category` values, separated by commas
-- @param caption what to call the table, and the anchor a page links to
-- @param where an extra condition, for a set a category alone does not describe
function p.render(frame)
    local kinds = {}
    for one in mw.text.gsplit(frame.args.category or '', ',') do
        one = mw.text.trim(one)
        if one ~= '' then kinds[#kinds + 1] = '"' .. one .. '"' end
    end

    local where = {}
    if #kinds > 0 then
        where[#where + 1] = 'CardData.Category IN (' .. table.concat(kinds, ',') .. ')'
    end
    if (frame.args.where or '') ~= '' then
        where[#where + 1] = '(' .. frame.args.where .. ')'
    end
    if #where == 0 then return "'''{{CardTable}} needs a category.'''" end

    -- The card's own name comes from `ItemData`; everything else from
    -- `CardData`. A card with no item row is a card with no page to link.
    local rows = mw.ext.cargo.query('CardData,ItemData',
        'ItemData.Name=Name,CardData.Effect=Effect,CardData.Bonus=Bonus,' ..
        'CardData.TierRequirement=TierRequirement,' ..
        'CardData.DropChance=DropChance,CardData.DropSource=DropSource,CardData.DropFormula=DropFormula,' ..
        'CardData.Category=Category',
        {
            join = 'CardData.Item=ItemData.InternalName',
            where = table.concat(where, ' AND '),
            orderBy = 'CardData.Ordering',
            limit = MOST,
        })
    if #rows == 0 then return "''No card matches.''" end

    local caption = frame.args.caption
    if caption == nil or caption == '' then caption = rows[1].Category or 'Cards' end

    local columns = {
        { id = 'name', head = 'Name', align = 'center' },
        { id = 'img', head = 'Img', align = 'center' },
        { id = 'effect', head = 'style="width:10%;"|Effect', align = 'center' },
        { id = 'star0', head = 'style="width:10%;"|Base', align = 'center' },
    }
    for at = 1, STARS do
        columns[#columns + 1] = { id = 'star' .. at, align = 'center',
            head = 'style="width:10%;"|{{Icons|Star' .. at .. (at == 1 and '|16' or '') .. '}}',
            -- A phone's card labels each cell: in words, for the picture would be drawn again in every row.
            cardLabel = at .. '★' }
    end
    columns[#columns + 1] = { id = 'tiers', head = 'style="width:10%;"|Tier Requirements', role = 'plain' }
    columns[#columns + 1] = { id = 'chance', head = 'style="width:10%;"|Dropchance' }

    local drawn = {}
    for _, row in ipairs(rows) do
        local name = row.Name or ''
        local bonus = tonumber(row.Bonus)
        local cells = { name = '[[' .. name .. ']]', img = '[[File:' .. name .. '.png|center|50px|link=]]',
            effect = filled(row.Effect, bonus) .. (p.capNote(name) and ('<br>' .. p.capNote(name)) or '') }
        -- Base, then what the card is worth at each star: the bonus once more
        -- for every star it carries.
        for at = 0, STARS do
            cells['star' .. at] = bonus and figure(bonus * (at + 1)) or ''
        end
        -- As `{{Numdisplay}}` writes it: a seventh star can cost six figures, and
        -- the tooltip still carries the exact number.
        local costs, said = p.costs(row.TierRequirement, name, STARS), {}
        for _, cost in ipairs(costs) do
            said[#said + 1] = T.amount(cost)
        end
        cells.tiers = table.concat(said, '/')
        -- A rate of zero is the game carrying none, and draws nothing rather
        -- than `1 in INF`. A chance from anything but the card's own monster
        -- names its source; a source that gives the card every time is 100%;
        -- a source that rolls the card on the player's play shows the roll in
        -- words; a source that states no chance is named alone.
        local chance = tonumber(row.DropChance)
        if chance == 0 then chance = nil end
        local source = row.DropSource and row.DropSource ~= '' and row.DropSource or nil
        local from = source and (' (' .. source .. ')') or ''
        if chance == 1 then
            cells.chance = '100%' .. from
        elseif chance then
            cells.chance = '{{Chancedisplay|' .. figure(chance) .. '}}' .. from
        elseif row.DropFormula and row.DropFormula ~= '' then
            cells.chance = row.DropFormula .. from
        else
            cells.chance = source or ''
        end
        -- Sorted by what the card asks for, not by the six numbers as text;
        -- and by the rate, not by the words `1 in 20`.
        drawn[#drawn + 1] = { key = name, cells = cells, placeholder = 'Tier', attrs = {
            tiers = 'align="center" data-sort-value="' .. figure(tonumber(row.TierRequirement) or 0) .. '"',
            chance = 'align="center" data-sort-value="' .. (chance and figure(chance) or '0') .. '"' } }
    end
    return T.draw(frame, { name = 'cards', title = 'name', class = 'wikitable sortable mw-collapsible',
        -- The anchor a page's navigation links to.
        caption = '<span id="' .. caption .. '">' .. caption .. '</span>', rows = drawn, columns = columns })
end

return p