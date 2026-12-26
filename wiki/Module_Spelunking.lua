-- Reads the spelunking data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives in the tables of Module:Spelunking/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.store   emits one SpelunkingStore per rock and one
--           SpelunkingTunnelStore per tunnel. Data:Spelunking calls this,
--           and that is what fills the two Cargo tables. A rock is one thing
--           and a tunnel is another, so each has its own table.
-- p.count   how many rocks the data holds.
-- p.bosses  how many of them are a tunnel's lore boss.
-- p.tunnels how many tunnels the game has named.
-- p.upgrades how many upgrades the shop sells.
-- p.chapters   the Lore Journal's chapters and each bonus's chance per read
-- p.pageReads  the lore levels one read gives, by the pages in the stack
-- p.auto       the Auto button's speeds, from data.auto
-- p.autoElixirs when Auto uses each elixir
-- p.autoValue  one number of the Auto rule, for a sentence
-- p.objects    one tunnel's objects as a table, for Template:SpelunkingTable

local T = require('Module:GameTable')
local p = T.subject('Spelunking', {})

local value = T.asText

function p.store(frame)
    local out = {}
    for _, one in ipairs(T.rows('Spelunking', 'rocks')) do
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
    for _, one in ipairs(T.rows('Spelunking', 'elixirs')) do
        out[#out + 1] = table.concat({
            '{{SpelunkingElixirStore',
            '|position=', value(one.position),
            '|description=', value(one.description),
            '|quantity=', value(one.quantity),
            '}}',
        })
    end
    for _, one in ipairs(T.rows('Spelunking', 'amber')) do
        out[#out + 1] = table.concat({
            '{{SpelunkingAmberStore',
            '|tier=', value(one.tier),
            '|denominator=', value(one.denominator),
            '|colour=', value(one.colour),
            '|unlockedBy=', value(one.unlockedBy),
            '}}',
        })
    end
    for _, one in ipairs(T.rows('Spelunking', 'chapters')) do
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
    for _, one in ipairs(T.rows('Spelunking', 'hauls')) do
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
    for _, one in ipairs(T.rows('Spelunking', 'upgrades')) do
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
    for _, one in ipairs(T.rows('Spelunking', 'tunnels')) do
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

-- Counted by walking. `mw.loadJsonData` hands back a read-only proxy, on which
-- the length operator is not implemented and returns 0; `ipairs` walks it
-- correctly.
function p.count()
    local found = 0
    for _ in ipairs(T.rows('Spelunking', 'rocks')) do found = found + 1 end
    return found
end

function p.bosses()
    local found = 0
    for _, one in ipairs(T.rows('Spelunking', 'rocks')) do
        if one.isBoss == 1 then found = found + 1 end
    end
    return found
end

function p.upgrades()
    local found = 0
    for _ in ipairs(T.rows('Spelunking', 'upgrades')) do found = found + 1 end
    return found
end

function p.tunnels()
    local found = 0
    for _ in ipairs(T.rows('Spelunking', 'tunnels')) do found = found + 1 end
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

    local drawn = {}
    for _, row in ipairs(rows) do
        local said = row.Description or ''
        said = said:gsub('{', tostring(row.Quantity or ''))
        -- `@` last: the game writes a space either side of it, and the two left
        -- behind collapse into one when the page is drawn. Any other mark
        -- becomes `?`, the same placeholder the shop uses.
        said = said:gsub('[%$#%^]', '?'):gsub('@', '')
        drawn[#drawn + 1] = { key = tostring(row.Position), cells = {
            image = '[[File:Spelunking Elixir ' .. tostring(row.Position) .. '.png|link=]]', effect = said } }
    end
    return T.draw(frame, { name = 'elixirs', caption = frame.args.caption or 'Spelunking Elixirs', rows = drawn,
        columns = { { id = 'image', head = 'Elixir' }, { id = 'effect', head = 'Effect' } } })
end

-- How many trailing zeros a number written out has, which for a power of ten is
-- its exponent.
local function zeros(text)
    return #(tostring(text):match('0*$') or '')
end

-- How big an amber icon is drawn.
--
-- The files are uploaded at twice the game's size, so a size is given. Held to
-- a height rather than a width: the five tiers are one height and four widths,
-- and a width would leave them uneven on one line.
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
-- Counted in digits rather than divided: the shop's prices pass 1e38 and Lua's
-- number is a float. Every denominator is a power of ten, so dropping that many
-- digits off the end is the division, exactly.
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
    -- The bot's own row for each upgrade, by name: the formula its costs are priced by.
    local byName = {}
    for _, one in ipairs(T.rows('Spelunking', 'upgrades') or {}) do byName[one.name] = one end
    local PerLevel = require('Module:PerLevel')
    local drawn, seen = {}, nil
    for _, row in ipairs(rows) do
        -- Each shop column under a heading of its own.
        local column = tostring(row.ShopColumn or '')
        if column ~= seen then
            seen = column
            drawn[#drawn + 1] = { raw = "! colspan='6' | Column " .. column }
        end
        -- `filled` (the bot's data, else the store's `Filled`) is the game's
        -- sentence with the numbers a page can carry already in it, and `?`
        -- where the number is one only a save has. What is left for a page to
        -- do is the two marks that are presentation: `{`, the per-level bonus,
        -- and `@`, a line break the game already puts a space either side of.
        --
        -- `Description` is the fallback and is the raw sentence. Its marks
        -- become `?` rather than `x`: the game writes `x` after a multiplier
        -- itself.
        local one = byName[tostring(row.Name or '')] or {}
        local sentence = one.filled
        if sentence == nil or sentence == '' then sentence = row.Filled end
        if sentence == nil or sentence == '' then
            sentence = (row.Description or ''):gsub('[%$#%^~%[%]}]', '?')
        end
        -- The per-level bonus as Module:PerLevel's fill, so the row's level box computes it.
        local per = tonumber(row.BonusPerLevel)
        local said = sentence
            :gsub('{', function()
                return per and ("'''" .. PerLevel.text({ kind = 'add', per = per }) .. "'''")
                    or ("'''(" .. tostring(row.BonusPerLevel or '') .. "/Lvl)'''")
            end)
            :gsub('@', '')
        local most = tonumber(row.MaxLevel) or 0
        local capped = most > 0 and most < 99999 and most or nil
        drawn[#drawn + 1] = { key = tostring(row.Name or ''), maxLevel = capped, cells = {
            image = '[[File:SpelunkingShop' .. tostring(row.Ordering) .. '.png|link=]]',
            name = "'''" .. T.glyphs(row.Name, 'Spelunking Shop') .. "'''",
            -- Named 1=: a fill's span holds `=` in its attributes, which a bare
            -- argument would take for a parameter's name.
            effect = '{{Autolink|1=' .. said .. '}}' .. (one.capNote and ('<br>' .. one.capNote) or ''),
            -- Typed a level, the amber it costs: the bot's formula, before discounts.
            cost = (function(today)
                if not one.costFormula then return today end
                return T.costs({ formula = one.costFormula, max = capped, today = today, note = 'Before discounts.' })
            end)("'''Base unlock: '''" .. priced(row.UnlockCost, ladder) ..
                "<br>'''Base level 1: '''" .. priced(row.LevelCost, ladder) ..
                "<br>'''Increment: ''' " .. tostring(row.CostIncrement or '') .. 'x'),
            max = most >= 99999 and '&mdash;' or ('{{Numdisplay|' .. tostring(row.MaxLevel or '') .. '}}'),
            unlock = tostring(row.UnlockedBy or ''),
        } }
    end
    return T.draw(frame, { name = 'shop', class = 'wikitable mw-collapsible', title = 'name',
        caption = frame.args.caption or 'Spelunking Shop Upgrades', rows = drawn, columns = {
            { id = 'image', head = 'Image', card = 'head' }, { id = 'name', head = 'Name', card = 'head' },
            { id = 'effect', head = 'Description', role = 'long', card = 'body' },
            { id = 'cost', head = "[[File:Spelunking Amber 1.png|" .. AMBER .. "|link=]] Cost{{Tooltip|Base cost. " ..
                "A talent, a meal, bonuses from Sushi and Jelly Operator each discount what you actually pay.|*}}", role = 'plain',
                card = 'foot', cardLabel = 'Cost' },
            { id = 'max', head = 'Max Lv', card = 'fields', cardLabel = 'Max level' },
            { id = 'unlock', head = 'Upgrades To Unlock', card = 'fields' } } })
end

-- One chapter bonus's sentence with its curve written into it.
--
-- Both of the game's marks here are the row's own curve: `{` where the game
-- writes it as a percentage or a flat number, `}` where it writes it as a
-- multiplier -- "}x Total Spelunking POW". The curve is form/x1/x2 from the
-- game's own row.
--
-- The curve as every generated table writes one, inside the per-level braces:
-- `add` is '''{N per level}''', `decay` is '''{x1 × level ÷ (x2 + level)}''' (it
-- approaches x1, half of it at level x2), and `decayMulti` is that plus 1, a
-- multiplier '''{1 + x1 × level ÷ (x2 + level)}'''. A curve of any other form
-- is shown with its function's name and both arguments.
--
-- The mark is never simply dropped: "x Total Spelunking POW" is a finished
-- sentence missing its number, which reads as if there were none.
local function curved(row)
    local text = row.bonus or ''
    local form = row.form or ''
    if form == '' then
        return (text:gsub('[{}]', '?'))
    end
    local x1, x2 = tostring(row.x1 or ''), tostring(row.x2 or '')
    local PerLevel = require('Module:PerLevel')
    local written
    -- Module:PerLevel writes the three kinds, so the row's level box computes them.
    if form == 'add' and tonumber(row.x1) then
        written = "'''" .. PerLevel.text({ kind = 'add', per = tonumber(row.x1) }) .. "'''"
    elseif (form == 'decay' or form == 'decayMulti') and tonumber(row.x1) and tonumber(row.x2) then
        written = "'''" .. PerLevel.text({ kind = form, x1 = tonumber(row.x1), x2 = tonumber(row.x2) }) .. "'''"
    else
        written = "'''(" .. x1 .. '/' .. x2 .. ' ' .. form .. ")'''"
    end
    return (text:gsub('[{}]', function() return written end))
end

-- A page count as {{Numdisplay}} draws it.
local function pages(count)
    return '{{Numdisplay|' .. string.format('%d', count) .. '}}'
end

-- The Lore Journal's chapters: a heading per chapter, then a row per bonus
-- with the fewest pages that can raise it and its chance per read of a stack
-- of at least each of the chapter's thresholds. Read from the data itself,
-- not from Cargo: a chapter is a heading over its bonuses, which a query
-- does not group.
-- How many entries a list holds: `#` on mw.loadJsonData's tables is 0.
local function count(list)
    local n = 0
    for _ in ipairs(list or {}) do n = n + 1 end
    return n
end

function p.chapters(frame)
    local chapters, order = {}, {}
    for _, row in ipairs(T.rows('Spelunking', 'chapters')) do
        if not chapters[row.chapter] then
            chapters[row.chapter] = {}
            order[#order + 1] = row.chapter
        end
        table.insert(chapters[row.chapter], row)
    end
    local widest = 0
    for _, number in ipairs(order) do
        widest = math.max(widest, count(chapters[number][1].thresholds))
    end
    local columns = { { id = 'bonus' }, { id = 'pages' } }
    for at = 1, widest do columns[#columns + 1] = { id = 'stack' .. at } end
    local drawn = {}
    for _, number in ipairs(order) do
        local rows = chapters[number]
        local first = rows[1]
        local item = first.chapterItem
        local page = (item and item ~= '') and ('[[File:' .. item .. '.png|40px|link=]] [[' .. item .. ']]')
            or first.chapterName
        -- Each chapter under its own heading and its own stack sizes.
        drawn[#drawn + 1] = { raw = '! colspan="' .. tostring(widest + 2) .. '" | ' .. page }
        local heads = { 'Bonus', 'Min. pages per stack' }
        for at, stack in ipairs(first.thresholds) do
            heads[#heads + 1] = (at == 1 and 'Stack of ' or '') .. pages(stack) .. '+'
        end
        for _ = count(first.thresholds) + 1, widest do heads[#heads + 1] = '' end
        drawn[#drawn + 1] = { raw = '! ' .. table.concat(heads, ' !! ') }
        for _, row in ipairs(rows) do
            local cells = { bonus = curved(row), pages = pages(row.leastPages) }
            for at, chance in ipairs(row.readChances) do cells['stack' .. at] = T.chance(chance) end
            drawn[#drawn + 1] = { key = row.chapter .. ':' .. tostring(row.leastPages), cells = cells }
        end
    end
    return T.draw(frame, { name = 'chapters', form = 'table', head = false, class = 'wikitable mw-collapsible',
        caption = frame.args.caption or 'Chapter Bonuses', columns = columns, rows = drawn })
end

-- The lore levels one read gives, by the pages in the stack: for each count,
-- the fewest pages that can give it and the fewest that always give at least
-- it. A read gives the curve's whole part or one more, the game's draw deciding,
-- so each count can come from a smaller stack than the one that guarantees it.
function p.pageReads(frame)
    local reads = T.values('Spelunking', 'values').pageReads
    if not reads then return '' end
    local rows, marked = {}, false
    for _, one in ipairs(reads.rows) do
        if one.pastCap and not marked then
            -- No stack holds more than the stack cap; a Red Jellyfish's running total of a chapter's pages has no cap.
            marked = true
            rows[#rows + 1] = { raw = '! colspan="3" | More than ' .. pages(reads.stackCap) ..
                " pages: only a Red Jellyfish's page total for a chapter reaches these, as no stack holds so many" }
        end
        rows[#rows + 1] = { key = one.levels, cells = {
            levels = string.format('%d', one.levels),
            can = pages(one.canFrom),
            always = one.alwaysFrom and pages(one.alwaysFrom) or '&mdash;',
        } }
    end
    local out = T.draw(frame, { class = 'wikitable mw-collapsible', style = 'text-align:center;',
        form = 'table', caption = frame.args.caption or 'Levels per Read', rows = rows, columns = {
            { id = 'levels', head = 'Levels gained' }, { id = 'can', head = 'Fewest pages that can give it' },
            { id = 'always', head = 'Fewest pages that always give it' } } })
    if reads.boostedBy then
        -- The bonus's own sentence, from its first word: "{% extra Chapter LVs from Pages".
        local named = mw.text.trim((reads.boostedBy:gsub('^[%+{}%%%s]+', '')))
        out = out .. '\n' .. frame:preprocess("''Without the chapter bonus '''" .. named ..
            "''', which multiplies the levels a read gives.''")
    end
    return out
end

-- The Auto button: one row per speed, from data.auto.
--
-- Every time is the game's own: an action every so many engine updates, ten
-- milliseconds apart. The bot works them out; this only draws them.
local function number(n)
    return '{{Numdisplay|' .. T.figure(n) .. '}}'
end

local function seconds(n)
    return number(n) .. '&nbsp;s'
end

function p.auto(frame)
    local auto = T.values('Spelunking', 'values').auto
    if not auto then return '' end
    local gems = '[[Gem Shop|' .. auto.gemPurchase .. ']]'
    local drawn = {}
    for _, one in ipairs(auto.tiers) do
        local needs
        if one.purchases == 0 then
            needs = "the Shop's [[#Shop|" .. auto.shopUpgrade .. ']], or 1 ' .. gems
        else
            needs = number(one.purchases) .. ' ' .. gems
        end
        drawn[#drawn + 1] = { key = one.tier, cells = {
            tier = number(one.tier), needs = needs, between = seconds(one.seconds), perSecond = number(one.perSecond),
            relative = '&times;' .. number(one.relative), elixir = seconds(one.afterElixir),
            hole = seconds(one.afterHole) } }
    end
    -- Tiers read down their columns: it stays a table.
    return T.draw(frame, { name = 'auto', form = 'table', style = 'text-align:center', rows = drawn, columns = {
        { id = 'tier', head = 'Clicks on AUTO' }, { id = 'needs', head = 'Needs' },
        { id = 'between', head = 'Time between actions' }, { id = 'perSecond', head = 'Actions a second' },
        { id = 'relative', head = 'Compared with one click' }, { id = 'elixir', head = 'After an elixir' },
        { id = 'hole', head = 'After the hole is found' } } })
end

-- When Auto uses each elixir, one row per elixir the game lists.
--
-- The pictures are 92 px, so a size is given: held to a height, which keeps
-- each picture's own shape, and smaller where one sits inside a sentence.
local function elixirIcon(position, size)
    return '[[File:Spelunking Elixir ' .. position .. '.png|' .. (size or 'x40px') .. '|link=]]'
end

local function autoRule(one)
    local when = one.when
    if when == 'never' then
        return 'Never. Use it by hand.'
    elseif when == 'always' then
        return 'Straight away, then again each action while any are left. Each use adds to the last.'
    elseif when == 'inactive' then
        return 'Whenever its effect is not already running.'
    elseif when == 'stamina' then
        return 'Once the stamina spent in the delve passes ' .. number(one.percent)
            .. "% of the crew's combined max stamina, then each action while any are left."
    elseif when == 'decayed' then
        return 'After a swing fails for lack of POW, when its effect is off or has worn off: it starts at &times;'
            .. number(one.decayBase) .. ' and loses ' .. number(one.decayPercent)
            .. '% each depth, so it is below &times;1 after ' .. number(one.decayDepths) .. ' depths.'
    elseif when == 'flag' and one.source == 'new_depth' then
        local said = 'Once on each new depth.'
        if one.notWhile then
            said = said .. ' Not while ' .. elixirIcon(one.notWhile, 'x20px') .. "'s effect is running."
        end
        return said
    elseif when == 'flag' and one.source == 'new_depth_chance' then
        return 'Sometimes on a new depth: each floor space the depth before had adds a '
            .. '{{Chancedisplay|' .. string.format('%.10f', one.chance):gsub('0+$', '') .. '}} chance.'
    end
    return '<span class="error">Module:Spelunking: no wording for the Auto rule ' .. mw.text.nowiki(tostring(when)) .. '</span>'
end

function p.autoElixirs(frame)
    local auto = T.values('Spelunking', 'values').auto
    if not auto then return '' end
    local drawn = {}
    for _, one in ipairs(auto.elixirs) do
        drawn[#drawn + 1] = { key = one.position, cells = { elixir = elixirIcon(one.position), rule = autoRule(one) },
            attrs = { elixir = 'style="text-align:center"' } }
    end
    return T.draw(frame, { name = 'autoElixirs', form = 'table', rows = drawn, columns = {
        { id = 'elixir', head = 'Elixir' }, { id = 'rule', head = 'When Auto uses it' } } })
end

-- One number of the Auto rule, for a sentence: spotTries, tutorialSteps, updateMs.
local AUTO_VALUES = { spotTries = true, tutorialSteps = true, updateMs = true }

function p.autoValue(frame)
    local name = frame.args[1] or ''
    local auto = T.values('Spelunking', 'values').auto
    if not AUTO_VALUES[name] or not auto or auto[name] == nil then
        return '<span class="error">Module:Spelunking: no Auto value ' .. mw.text.nowiki(name) .. '</span>'
    end
    return frame:preprocess(number(auto[name]))
end

-- One tunnel's objects, drawn here rather than by a Cargo query with a row
-- template: each row's template and its six {{#invoke:PerLevel}} calls were
-- counted towards the page's include size at every level they were nested in,
-- and ten tunnels came to most of the 2 MB limit.
--   {{#invoke:Spelunking|objects|tunnel=Pebble Cove|caption=Pebblecove objects}}
-- `tunnel` is the game's name; `bosses=yes` keeps the tunnel's lore boss;
-- `limit` the most rows. A rock's display on Data:Spelunking Notes (a
-- {{SpelunkingNote}}, joined on the name without apostrophes) is shown for its name.
local PerLevel = require('Module:PerLevel')
local Notes = require('Module:Notes')
local Numbers = require('Module:NumberFormater')
local SHARES = { { '100%', 1 }, { '75%', 0.75 }, { '50%', 0.5 }, { '25%', 0.25 }, { '10%', 0.1 }, { '5%', 0.05 } }
local BELOW = "Can't appear at this depth"

local function joinKey(name)
    return (tostring(name or ''):gsub('&#39;', ''):gsub("'", ''))
end

local function displays()
    local out = {}
    for _, note in ipairs(Notes.read('Data:Spelunking Notes', 'SpelunkingNote').notes) do
        local display = note.args.display
        if display and display ~= '' then out[joinKey(note.args[1] or note.args.name)] = display end
    end
    return out
end

-- A figure as {{#expr}} writes it: fourteen significant digits, PHP's
-- precision, so the table's numbers are the ones the template's arithmetic gave.
local function expr(x)
    return tonumber(string.format('%.14g', x))
end

-- A whole number as plain digits from its fourteen significant ones: written
-- through a float, 8e23 would read 799999999999999991611392.
local function digits(x)
    local text = string.format('%.14g', x)
    local mantissa, exponent = text:match('^([%d.]+)e%+?(%d+)$')
    if not mantissa then return text end
    local whole, fraction = mantissa:match('^(%d+)%.?(%d*)$')
    return whole .. fraction .. string.rep('0', tonumber(exponent) - #fraction)
end

-- The requirement at a share of full power: POW x share^(5/3), as
-- Template:SpelunkingPOW writes it, where that formula and its reason are kept.
local function shareText(pow, share)
    local at = pow * share ^ (5 / 3)
    if at < 1 then return tostring(expr(math.floor(at * 100 + 0.5) / 100)) end
    return Numbers.formatnumberwithtootip(digits(math.floor(at + 0.5)))
end

local function depthBox(id, depth)
    return "'''Depth''' <span class=\"gtc-field\" id=\"gtc-field-" .. id .. '" data-calculator-type="number" ' ..
        'data-calculator-placeholder="' .. depth .. '" style="width:calc(4ch + 30px);box-sizing:border-box;' ..
        'font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);border:1px solid var(--contrast-3);' ..
        'border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4">' .. depth .. '</span>'
end

local function powCell(one, id)
    local lines, pow = {}, one.powRequirement or 0
    local infinite = one.infinitePowScaling == 1
    if infinite then lines[1] = depthBox(id, value(one.minimumDepth or 0)) end
    for _, share in ipairs(SHARES) do
        local shown
        if infinite then
            local depth = one.minimumDepth or 0
            shown = PerLevel.text({ kind = 'power', per = one.powMulti or 1, base = expr(pow * share[2] ^ (5 / 3)),
                offset = -depth, counter = 'depth', from = depth, below = BELOW })
        else
            shown = shareText(pow, share[2])
        end
        lines[#lines + 1] = "'''" .. share[1] .. ":''' " .. shown
    end
    return table.concat(lines, '<br>')
end

local function objectRow(one, position, shown)
    local id = 'depth' .. value(one.tunnel) .. '_' .. value(one.order)
    local infinite = one.infinitePowScaling == 1
    return '<tr' .. (infinite and (' data-gt-level="' .. id .. '" data-gt-counter="depth"') or '') .. '>' ..
        '<td>[[File:SpelunkingTunnel' .. (position + 1) .. 'Object' .. value(one.order) .. '.png]]</td>' ..
        '<td>' .. (shown[joinKey(one.nameKey or one.name)] or ("'''" .. value(one.name) .. "'''")) .. '</td>' ..
        '<td>' .. powCell(one, id) .. '</td>' ..
        '<td>' .. (infinite and (value(one.powMulti) .. 'x') or '&mdash;') .. '</td>' ..
        '<td>' .. value(one.health) .. '</td><td>' .. value(one.amberMultiplier) .. '</td><td>' ..
        value(one.minimumDepth) .. '</td></tr>'
end

function p.objects(frame)
    local args = frame.args
    local tunnel = mw.text.trim(args.tunnel or '')
    local position
    for _, one in ipairs(T.rows('Spelunking', 'tunnels')) do
        if one.name == tunnel then position = one.position end
    end
    if position == nil then
        return '<span class="error">No tunnel called ' .. mw.text.nowiki(tunnel) .. ' in Module:Spelunking/data.json</span>'
    end
    local bosses, limit = args.bosses == 'yes', tonumber(args.limit) or 100
    local rocks = {}
    for _, one in ipairs(T.rows('Spelunking', 'rocks')) do
        if one.tunnel == position and (bosses or one.isBoss ~= 1) then rocks[#rocks + 1] = one end
    end
    table.sort(rocks, function(a, b) return (a.order or 0) < (b.order or 0) end)
    local shown = displays()
    local caption = mw.text.trim(args.caption or '') ~= '' and args.caption or (tunnel .. ' objects')
    local out = { '{| class="wikitable gtc-container"', '|+' .. caption, '!Image', '!Name', '!POW Requirement',
        '!POW Requirement Multi', '!Health', '!Amber Amount Multiplier', '!Minimum Depth To Spawn' }
    for i = 1, math.min(#rocks, limit) do out[#out + 1] = objectRow(rocks[i], position, shown) end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

--- What a broken rock's misc drop gives: each drop's chance per object, the shop upgrade the roll
--- needs, and how many one drop gives. haul= keeps the one drop of that name
--- ({{#invoke:Spelunking|miscDrops|haul=Snail Mail}}).
function p.miscDrops(frame)
    local wanted = mw.text.trim(frame.args.haul or '')
    local rows = {}
    for name, one in pairs(T.values('Spelunking', 'values').miscDrops or {}) do
        if wanted == '' or wanted == name then
            rows[#rows + 1] = { key = name, cells = { drop = '[[' .. name .. ']]', chance = one.chanceWords,
                needs = '[[Spelunking#' .. one.upgrade .. '|' .. one.upgrade .. ']]', count = tostring(one.count or 1) } }
        end
    end
    table.sort(rows, function(a, b) return a.key < b.key end)
    return T.draw(frame, { name = 'miscDrops', class = 'wikitable', caption = frame.args.caption, rows = rows,
        columns = { { id = 'drop', head = 'Drop' }, { id = 'chance', head = 'Chance per object', role = 'long' },
            { id = 'needs', head = 'Needs' }, { id = 'count', head = 'Per drop' } } })
end

return p
