-- Reads the spelunking data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Spelunking/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one {{SpelunkingStore}} per rock and one
--           {{SpelunkingTunnelStore}} per tunnel. Data:Spelunking calls this,
--           and that is what fills the two Cargo tables. A rock is one thing
--           and a tunnel is another, so each has its own table.
-- p.count   how many rocks the data holds.
-- p.bosses  how many of them are a tunnel's lore boss.
-- p.tunnels how many tunnels the game has named.
-- p.upgrades how many upgrades the shop sells.

local data = mw.loadJsonData('Module:Spelunking/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.rocks) do
        out[#out + 1] = table.concat({
            '{{SpelunkingStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|tunnel=', value(one.tunnel),
            '|order=', value(one.order),
            '|pow=', value(one.powRequirement),
            '|powMulti=', value(one.powMulti),
            '|infinite=', value(one.infinitePowScaling),
            '|health=', value(one.health),
            '|amber=', value(one.amberMultiplier),
            '|depth=', value(one.minimumDepth),
            '|boss=', value(one.isBoss),
            '}}',
        })
    end
    for _, one in ipairs(data.elixirs) do
        out[#out + 1] = table.concat({
            '{{SpelunkingElixirStore',
            '|position=', value(one.position),
            '|description=', value(one.description),
            '|quantity=', value(one.quantity),
            '}}',
        })
    end
    for _, one in ipairs(data.amber) do
        out[#out + 1] = table.concat({
            '{{SpelunkingAmberStore',
            '|tier=', value(one.tier),
            '|denominator=', value(one.denominator),
            '|colour=', value(one.colour),
            '|unlockedBy=', value(one.unlockedBy),
            '}}',
        })
    end
    for _, one in ipairs(data.chapters) do
        out[#out + 1] = table.concat({
            '{{SpelunkingChapterStore',
            '|chapter=', value(one.chapter),
            '|chapterName=', value(one.chapterName),
            '|chapterItem=', value(one.chapterItem),
            '|order=', value(one.order),
            '|bonus=', value(one.bonus),
            '|form=', value(one.form),
            '|x1=', value(one.x1),
            '|x2=', value(one.x2),
            '|requiredPages=', value(one.requiredPages),
            '}}',
        })
    end
    for _, one in ipairs(data.hauls) do
        out[#out + 1] = table.concat({
            '{{SpelunkingHaulStore',
            '|position=', value(one.position),
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|colour=', value(one.colour),
            '|x1=', value(one.x1),
            '}}',
        })
    end
    for _, one in ipairs(data.upgrades) do
        out[#out + 1] = table.concat({
            '{{SpelunkingShopStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|order=', value(one.order),
            '|column=', value(one.column),
            '|tier=', value(one.tier),
            '|unlockCost=', value(one.unlockCost),
            '|levelCost=', value(one.levelCost),
            '|description=', value(one.description),
            '|filled=', value(one.filled),
            '|totalBonus=', value(one.totalBonus),
            '|bonusPerLevel=', value(one.bonusPerLevel),
            '|costBase=', value(one.costBase),
            '|costIncrement=', value(one.costIncrement),
            '|maxLevel=', value(one.maxLevel),
            '|unlockedBy=', value(one.unlockedBy),
            '}}',
        })
    end
    for _, one in ipairs(data.tunnels) do
        out[#out + 1] = table.concat({
            '{{SpelunkingTunnelStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|position=', value(one.position),
            '|bossDepth=', value(one.bossDepth),
            '|lore=', value(one.loreBonus),
            '|rocks=', value(one.rocks),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.rocks` is 0 here, not 115. mw.loadJsonData hands back a read-only
-- proxy table, and the length operator is not implemented on it -- `ipairs`
-- walks it correctly, so the two disagree and only the count is wrong. Counted
-- by walking for that reason.
function p.count()
    local found = 0
    for _ in ipairs(data.rocks) do found = found + 1 end
    return found
end

function p.bosses()
    local found = 0
    for _, one in ipairs(data.rocks) do
        if one.isBoss == 1 then found = found + 1 end
    end
    return found
end

function p.upgrades()
    local found = 0
    for _ in ipairs(data.upgrades) do found = found + 1 end
    return found
end

function p.tunnels()
    local found = 0
    for _ in ipairs(data.tunnels) do found = found + 1 end
    return found
end

-- The elixirs as a grid, four to a row.
--
-- Drawn here rather than by a Cargo query because a query fills a table's ROWS:
-- it emits one result after another and cannot wrap them every fourth. The data
-- still comes from Cargo, so a page querying the elixirs and this grid cannot
-- disagree.
local ACROSS = 4

function p.elixirs(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'SpelunkingElixirs',
        'Position,Description,Quantity', { orderBy = 'Position', limit = '50' })
    if not ok or not rows or #rows == 0 then return '' end

    local out = {
        '{| class=wikitable',
        '|+ ' .. (frame.args.caption or 'Spelunking Elixirs'),
    }
    for index, row in ipairs(rows) do
        if (index - 1) % ACROSS == 0 then out[#out + 1] = '|-' end
        local said = row.Description or ''
        said = said:gsub('{', tostring(row.Quantity or ''))
        -- `@` last: the game writes a space either side of it, and the two left
        -- behind collapse into one when the page is drawn. No elixir carries
        -- any of the other marks today, so `?` never appears here; it is the
        -- same placeholder the shop uses, so that one added by a patch does not
        -- read differently three tables apart.
        said = said:gsub('[%$#%^]', '?'):gsub('@', '')
        out[#out + 1] = table.concat({
            '|style="text-align: center"|[[File:Spelunking Elixir ',
            tostring(row.Position), '.png|link=]]<br>', said,
        })
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

-- How many trailing zeros a number written out has, which for a power of ten is
-- its exponent.
local function zeros(text)
    return #(tostring(text):match('0*$') or '')
end

-- How big an amber icon is drawn.
--
-- The files are uploaded at twice the game's size, so left to itself one draws
-- 60 pixels wide and towers over the sentence it sits in. Held to a height
-- rather than a width: the five tiers are 27 pixels tall and between 27 and 30
-- wide, so a width would leave them at four different heights on one line.
local AMBER = 'x20px'

-- The amber ladder: a bullet per tier, saying what one is worth in every tier
-- below it.
--
-- Drawn here because that is a cross-product -- five tiers against the four
-- under each -- and a query returns rows, not a triangle of them. The
-- denominators arrive as strings: the top one is 1e36 and Lua's number is a
-- float, which cannot hold it. Dividing by counting zeros is exact.
function p.amber(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'SpelunkingAmber',
        'Tier,Denominator,Colour', { orderBy = 'Tier DESC', limit = '20' })
    if not ok or not rows or #rows == 0 then return '' end

    local base = frame.args.base or 'Orange'
    local function named(row)
        local colour = row.Colour
        if colour == nil or colour == '' then return base end
        return colour
    end

    local out = {}
    for _, row in ipairs(rows) do
        local mine, said = zeros(row.Denominator or '1'), {}
        for _, other in ipairs(rows) do
            local theirs = zeros(other.Denominator or '1')
            if theirs < mine then
                said[#said + 1] = table.concat({
                    '{{Numdisplay|1e', tostring(mine - theirs), '}} ',
                    '[[File:Spelunking Amber ', tostring(tonumber(other.Tier) + 1),
                    '.png|', AMBER, '|link=]] ', named(other), ' Amber',
                })
            end
        end
        out[#out + 1] = table.concat({
            '* [[File:Spelunking Amber ', tostring(tonumber(row.Tier) + 1),
            '.png|', AMBER, '|link=]] ', named(row), ' Amber - ',
            #said > 0 and table.concat(said, ', ') or (named(row) .. ' Amber'),
        })
    end
    return frame:preprocess(table.concat(out, '\n'))
end

-- The amber ladder, biggest rung first: a tier and how many zeros its
-- denominator has. Read from Cargo so the shop and the amber list cannot
-- disagree about what a Blue Amber is worth.
local function rungs()
    local ok, rows = pcall(mw.ext.cargo.query, 'SpelunkingAmber',
        'Tier,Denominator', { orderBy = 'Tier DESC', limit = '20' })
    local found = {}
    if not ok or not rows then return found end
    for _, row in ipairs(rows) do
        local tier = tonumber(row.Tier) or 0
        if tier > 0 then
            found[#found + 1] = { tier = tier, zeros = zeros(row.Denominator or '1') }
        end
    end
    return found
end

-- A price, and the same price again in the biggest amber it is worth at least
-- one of -- `238.1 K (blue 238)`.
--
-- Counted in digits rather than divided. The far corner of the shop costs more
-- than 1e38 and Lua's number is a float, so dividing would round the answer
-- before it reached the page. Every denominator is a power of ten, so dropping
-- that many digits off the end IS the division, and it is exact.
local function priced(value, ladder)
    local digits = tostring(value or ''):gsub('[^%d]', '')
    if digits == '' then return '' end
    local said = '{{Numdisplay|' .. digits .. '}}'
    for _, rung in ipairs(ladder) do
        if #digits > rung.zeros then
            return said .. ' ([[File:Spelunking Amber ' .. tostring(rung.tier + 1)
                .. '.png|' .. AMBER .. '|link=]] {{Numdisplay|'
                .. digits:sub(1, #digits - rung.zeros) .. '}})'
        end
    end
    return said
end

-- The shop, laid out as the hand-written table laid it out: a column's upgrades
-- under one spanning cell.
--
-- Drawn here rather than by a Cargo query because of that cell. A query emits
-- one row after another and cannot span a variable number of them, and the
-- number varies -- a column holds two upgrades or five.
--
-- Ordered by column and then by the shop's own order, which is what the
-- hand-written table did: column 12 comes before column 13 even though its two
-- upgrades are stored after them.
function p.shop(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'SpelunkingShop',
        'Name,Ordering,ShopColumn,Description,Filled,BonusPerLevel,UnlockCost,'
        .. 'LevelCost,CostIncrement,MaxLevel,UnlockedBy',
        { orderBy = 'ShopColumn, Ordering', limit = frame.args.limit or '200' })
    if not ok or not rows or #rows == 0 then return '' end

    local ladder = rungs()

    -- how many upgrades each column holds, which is what its cell spans
    local held = {}
    for _, row in ipairs(rows) do
        local column = tostring(row.ShopColumn or '')
        held[column] = (held[column] or 0) + 1
    end

    local out = {
        '{| class="wikitable mw-collapsible"',
        '|+ ' .. (frame.args.caption or 'Spelunking Shop Upgrades'),
        '!Column!!Image!!Name!!Description',
        "!style='min-width:20%'|[[File:Spelunking Amber 1.png|" .. AMBER
            .. "|link=]] Cost<br><small>Base cost. A talent, a meal and a Sushi "
            .. "bonus each discount what you actually pay.</small>",
        '!Max Lv!!Upgrades To Unlock',
    }
    local seen = nil
    for _, row in ipairs(rows) do
        local column = tostring(row.ShopColumn or '')
        if column ~= seen then
            seen = column
            out[#out + 1] = '|-'
            out[#out + 1] = '!rowspan="' .. tostring(held[column] + 1) .. '"|' .. column
        end
        -- `Filled` is the game's sentence with the numbers a page can carry
        -- already in it, and `?` where the number is one only a save has. What
        -- is left for a page to do is the two marks that are presentation: `{`,
        -- the per-level bonus, which the wiki writes as '''(N/Lvl)''', and `@`,
        -- a line break the game already puts a space either side of.
        --
        -- `Description` is the fallback, and it is the raw sentence: a wiki
        -- whose store has not been re-run since `Filled` was declared has an
        -- empty column, and printing the game's marks at a reader is worse than
        -- printing `?`. **The placeholder is not `x`** -- the game writes `x`
        -- after a multiplier itself, and `x` here printed "xx more amber".
        local sentence = row.Filled
        if sentence == nil or sentence == '' then
            sentence = (row.Description or ''):gsub('[%$#%^~%[%]}]', '?')
        end
        local said = sentence
            :gsub('{', "'''(" .. tostring(row.BonusPerLevel or '') .. "/Lvl)'''")
            :gsub('@', '')
        local most = tonumber(row.MaxLevel) or 0
        out[#out + 1] = '|-'
        out[#out + 1] = table.concat({
            '|[[File:SpelunkingShop', tostring(row.Ordering), '.png|link=]]',
            "||'''", tostring(row.Name or ''), "'''",
            '||{{Autolink|', said, '}}',
            "||'''Base unlock: '''", priced(row.UnlockCost, ladder),
            "<br>'''Base level 1: '''", priced(row.LevelCost, ladder),
            "<br>'''Increment: ''' ", tostring(row.CostIncrement or ''), 'x',
            '||', most >= 99999 and '&mdash;'
                or ('{{Numdisplay|' .. tostring(row.MaxLevel or '') .. '}}'),
            '||', tostring(row.UnlockedBy or ''),
        })
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

-- One chapter bonus's sentence with its curve written into it.
--
-- Both of the game's marks here are the row's own curve: `{` where the game
-- writes it as a percentage or a flat number, `}` where it writes it as a
-- multiplier -- "}x Total Spelunking POW". The curve is Form/X1/X2 from the
-- game's own row.
--
-- An `add` curve is a flat amount per level, so it is written the way the shop
-- writes one, '''(N/Lvl)'''. Anything else takes both arguments and what the
-- second means depends on the first, so both are shown with the function that
-- reads them.
--
-- **Dropping the mark is not an option.** That is what this did before Form
-- reached the table, and the cell read "x Total Spelunking POW": a finished
-- sentence missing its number, which reads as if there were none.
local function curved(row)
    local text = row.Bonus or ''
    local form = row.Form or ''
    if form == '' then
        return (text:gsub('[{}]', '?'))
    end
    local written
    if form == 'add' then
        written = "'''(" .. tostring(row.X1 or '') .. "/Lvl)'''"
    else
        written = "'''(" .. tostring(row.X1 or '') .. '/' .. tostring(row.X2 or '')
            .. ' ' .. form .. ")'''"
    end
    return (text:gsub('[{}]', function() return written end))
end

-- The lore journal's chapters, one row each with its bonuses stacked in the
-- cell. Cargo returns one row per BONUS -- a chapter is a heading over three or
-- four of them -- and grouping rows back together is not what a query does.
function p.chapters(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'SpelunkingChapters',
        'Chapter,ChapterName,ChapterItem,Ordering,Bonus,Form,X1,X2,'
        .. 'RequiredPages',
        { orderBy = 'Chapter, Ordering', limit = '200' })
    if not ok or not rows or #rows == 0 then return '' end

    local out = {
        '{| class="wikitable mw-collapsible"',
        '|+ ' .. (frame.args.caption or 'Chapter Bonuses'),
        '!Page!!Chapter Bonuses',
    }
    local seen, page, cell = nil, '', {}
    local function flush()
        if seen == nil then return end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. page
        out[#out + 1] = '|' .. table.concat(cell, '<br>')
        cell = {}
    end
    for _, row in ipairs(rows) do
        if row.ChapterName ~= seen then
            flush()
            seen = row.ChapterName
            -- The article's Page cell is the chapter's ITEM, with its picture:
            -- what a reader collects and what the wiki has a page for.
            local item = row.ChapterItem
            if item == nil or item == '' then
                page = seen
            else
                page = '[[File:' .. item .. '.png|link=]][[' .. item .. ']]'
            end
        end
        local bonus = curved(row)
        cell[#cell + 1] = table.concat({
            "'''", bonus, "'''<br><small>Required pages: ",
            '{{Numdisplay|', tostring(row.RequiredPages or ''), '}}</small>',
        })
    end
    flush()
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

return p
