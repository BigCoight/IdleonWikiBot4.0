-- Draws Gaming's Superbits and Palette from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Gaming/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.superbits  one page of Superbits as the screen lays it out (page=0, 1, 2)
-- p.palette    the Palette board, colour by colour as the screen lays it out
-- p.mutations  every mutation's effect, the plant's name from Data:Gaming Notes
-- p.shellRanks the plant evolutions each Elegant Seashell rank needs, and a
--              box for any rank past the table
-- p.fertilizer the three Fertilizer upgrades: effect and cost at any level
-- p.bogLog     each Bog Log guess: the time it wins and the chance it is safe
-- p.snails     every snail rank's title
-- p.paletteTips the Palette screen's instructions
--
-- Superbits and Palette are boards (Module:GameTable's p.cards): the game's
-- shape on every screen, full text on a wide one, numbered tiles and a key on a
-- phone. Every amount of bits is written by Module:BitDisplay, as the game
-- writes it.

local data = mw.loadJsonData('Module:Gaming/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')
local BitDisplay = require('Module:BitDisplay')

local p = {}

-- A name with each word capitalised; the game writes some in lower case.
local function title(name)
    return (name:gsub("(%w)([%w']*)", function(first, rest) return first:upper() .. rest end))
end

-- The game's text: its glyph for Bits written out, its @ a line break, and each
-- per-level fill in bold.
local function said(text)
    local out = text:gsub('₣', ' Bits'):gsub('%s*@%s*', '<br>'):gsub('%s+', ' ')
    return (mw.text.trim(out):gsub('(%b{})', "'''%1'''"))
end

-- A cost in bits, as the game writes it.
local function cost(value)
    return BitDisplay.amount(value)
end

-- One page of Superbits as a board of cards: the screen's rows of 6, each card
-- a numbered tile with a key below it on a narrow screen.
function p.superbits(frame)
    local page = tonumber(frame.args.page) or 0
    local cards, columns = {}, 0
    for _, one in ipairs(data.superbits) do
        if one.page == page then
            columns = math.max(columns, one.column + 1)
            cards[#cards + 1] = { row = one.row, column = one.column,
                body = "'''" .. title(one.name) .. "'''<br>''" .. said(one.text) .. "''<br>" .. cost(one.cost) }
        end
    end
    return T.cards(frame, { id = 'superbits-' .. tostring(page), columns = columns, cards = cards })
end

-- The Palette as a board of cards: the board's alternating rows of 7 and 8 (a
-- row of 7 sits half a colour over), each card a numbered tile in its own
-- colour with a key below it on a narrow screen.
-- A colour's text with each mark filled from its curve, in bold: { and # the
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
            body = T.levelGroup({ name = 'palette' .. one.index, minLevel = 0, digits = 5,
                body = "<br>'''" .. one.name .. "'''<br>''" .. filled(one) .. "''<br><small>" ..
                    "'''Unlock Chance:''' " .. T.chance(one.unlock) .. '<br>' ..
                    T.costs({ formula = one.levelUpFormula, prefix = '1 in ', today = chances,
                        lines = { { 'Lvl Up Chance', 'next' } }, note = 'Before Palette Luck.' }) .. '</small>' })
        end
        cards[#cards + 1] = { row = one.row, column = one.column, half = not one.shifted,
            style = ' background-color: rgba(' .. table.concat({ one.rgb[1], one.rgb[2], one.rgb[3] }, ', ') ..
                ', 0.5);',
            body = body }
    end
    return T.cards(frame, { id = 'palette', columns = columns, cards = cards })
end

local notes
local function reader()
    notes = notes or T.notes('Data:Gaming Notes')
    return notes
end

function p.mutations(frame)
    local rows = {}
    for _, one in ipairs(data.mutations) do
        local plant = one.index + 1
        local named = (reader().get('mutations', plant) or {}).plant or ''
        rows[#rows + 1] = { key = plant, cells = {
            name = '[[File:Gaming Plant ' .. string.format('%d', plant) .. '.gif|link=]]<br/>' .. named,
            effect = said(one.text),
        } }
    end
    return T.draw(frame, { name = 'mutations', notes = reader(), form = 'table', rows = rows, columns = {
        { id = 'name', head = 'Mutation/<br/>Plant Name' }, { id = 'effect', head = 'Effect' } } })
end

-- The Elegant Seashell's ranks, grouped by the picture the Gaming screen draws
-- them with (the game's own rule: each early rank its own, then five ranks to
-- a picture, the last picture for every rank after). The data holds the ranks
-- as the game stores them; the screen shows each one higher ("Rank_" + (rank +
-- 1)), and so does this table. A rank's total is the plant evolutions it takes
-- to reach it; its rank-up, those past the rank before. Counts are exact and
-- written in full. Three pictures to a row.
function p.shellRanks(frame)
    local lang = mw.getContentLanguage()
    local groups, order, last = {}, {}, -1
    for _, one in ipairs(data.shellRanks) do
        if one.picture then
            if not groups[one.picture] then
                groups[one.picture] = {}
                order[#order + 1] = one.picture
            end
            table.insert(groups[one.picture], one)
            last = math.max(last, one.picture)
        end
    end
    local before = {}
    local previous = 0
    for _, one in ipairs(data.shellRanks) do
        before[one.rank] = previous
        previous = one.evolutions
    end
    local rows = {}
    for _, picture in ipairs(order) do
        local ranks = groups[picture]
        local first, final = ranks[1].rank + 1, ranks[#ranks].rank + 1
        local label
        if picture == last then
            label = 'Ranks ' .. string.format('%d', first) .. '+'
        elseif first == final then
            label = 'Rank ' .. string.format('%d', first)
        else
            label = 'Ranks ' .. string.format('%d', first) .. ' ~ ' .. string.format('%d', final)
        end
        local lines = {}
        for _, one in ipairs(ranks) do
            local total = lang:formatNum(one.evolutions)
            local up = lang:formatNum(one.evolutions - (before[one.rank] or 0))
            if #ranks == 1 then
                lines[#lines + 1] = "'''Total:''' " .. total .. "<br>'''To Rank Up:''' " .. up
            else
                lines[#lines + 1] = "* '''Total For Rank " .. string.format('%d', one.rank + 1) .. ":''' " .. total ..
                    "<br>'''To Rank Up:''' " .. up
            end
        end
        local need = (#ranks > 1 and '\n' or '') .. table.concat(lines, '\n')
        -- The last picture's cell holds a box for any rank past it, from the
        -- game's rule (the bot's formula on the rank the screen shows, L).
        if picture == last and data.shellRankFormula then
            local before = data.shellRankFormula:gsub('%f[%w]L%f[%W]', '(L - 1)')
            need = need .. '\n' .. T.atLevel({ name = 'shellRank', label = 'Rank', min = final + 1, outputs = {
                { label = 'Total', formula = data.shellRankFormula, format = 'full' },
                { label = 'To Rank Up', formula = data.shellRankFormula .. ' - ' .. before, format = 'full' } } })
        end
        rows[#rows + 1] = { key = string.format('%d', picture), cells = {
            rank = '[[File:Elegant Seashell Tier ' .. string.format('%d', picture + 1) .. ".png|link=]]<br>'''" .. label .. "'''",
            need = need,
        } }
    end
    return T.draw(frame, { name = 'shellRanks', form = 'table', class = 'wikitable mw-collapsible', perRow = 3, head = false,
        caption = 'Total Plants Evolved Requirement For Rank Up', rows = rows,
        columns = { { id = 'rank', align = 'center' }, { id = 'need' } } })
end

-- The three Fertilizer upgrades as cards. Each has a level box: typed a level,
-- the effect at it and the cost of the next level, what reaching it spent and,
-- where the game caps the effect, what is left to the cap, from the bot's
-- formulas. The game's { is filled with the effect written out. Costs and a
-- value in bits are written as the game writes bits. A row's Notes are the
-- editors', from Data:Gaming Notes (table fertilizer, row the upgrade's name).
function p.fertilizer(frame)
    local rows = {}
    local server = data.fertilizerServer
    for _, one in ipairs(data.fertilizer or {}) do
        local bits = one.effectUnit == 'bits'
        local effect = said((one.text:gsub('{', (one.effectFill:gsub('%%', '%%%%'))))) ..
            T.costs({ formula = one.effectFormula, lines = { { 'At This Level', 'next' } },
                format = bits and 'bits' or 'full', unit = not bits and (' ' .. one.effectUnit) or nil })
        local costs = T.costs({ formula = one.costFormula, max = one.maxLevel, format = 'bits',
            today = "'''Level 0:''' " .. cost(one.firstCost) })
        -- Sprout Value's price reads a value the game's server holds.
        if one.index == 0 and server then
            costs = costs .. "<br><small>Priced with the game server's " .. server.name .. ' of ' ..
                string.format('%d', server.value) .. ', read ' ..
                mw.getContentLanguage():formatDate('j F Y', server.taken) ..
                '; the developer can change it without a patch.</small>'
        end
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
            picture = '[[File:Gaming Fertilizer ' .. string.format('%d', one.index + 1) .. '.png|link=]]',
            name = one.name, effect = effect, cost = costs, note = '',
        } }
    end
    return T.draw(frame, { name = 'fertilizer', notes = reader(), caption = 'Fertilizer Upgrades', rows = rows,
        columns = { { id = 'picture', head = 'Image', role = 'image' }, { id = 'name', head = 'Upgrade' },
            { id = 'effect', head = 'Effect' }, { id = 'cost', head = 'Cost' }, { id = 'note', head = 'Notes' } } })
end

function p.bogLog(frame)
    local rows = {}
    for _, one in ipairs(data.bogLog) do
        rows[#rows + 1] = { key = one.guess, cells = {
            guess = string.format('%d', one.guess),
            time = T.amount(one.hours) .. (one.hours == 1 and ' Hour' or ' Hours'), chance = T.chance(one.safe),
        } }
    end
    return T.draw(frame, { name = 'bogLog', form = 'table', class = 'wikitable mw-collapsible', caption = 'Time Forward For Guesses',
        rows = rows, columns = { { id = 'guess', head = 'Guess #' }, { id = 'time', head = 'Time' }, { id = 'chance', head = 'Chance' } } })
end

function p.snails(frame)
    local rows = {}
    for at, one in ipairs(data.snails) do
        rows[#rows + 1] = { key = at - 1, cells = { title = title(one) .. ' Snail' } }
    end
    return T.draw(frame, { name = 'snails', form = 'table', class = 'wikitable mw-collapsible', caption = 'Snail Titles', head = false,
        rows = rows, columns = { { id = 'title' } } })
end

function p.paletteTips(frame)
    local rows = {}
    for at, one in ipairs(data.paletteTips) do
        rows[#rows + 1] = { key = at, cells = { tip = said(one) } }
    end
    return T.draw(frame, { name = 'paletteTips', notes = reader(), form = 'table', class = 'wikitable mw-collapsible', style = 'width:100%',
        caption = 'Palette Instructions', head = false, rows = rows, columns = { { id = 'tip' } } })
end

return p
