-- Draws The Caverns' tables from the data IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:Caverns/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.bellActions, p.justiceCases and p.gambitChallenges join the editors' notes
-- on Data:Caverns Notes (see the block above p.bellActions).
--
-- p.villagerExp  one villager's EXP table: villager=<name>, from=<first level>,
--               to=<last level>. The EXP each level takes to finish, laid
--               out in three column pairs as the villager pages have them.
-- p.layers       one layered cavern's table: cavern=<0 Motherlode, 1 Undying
--               Hive, 2 Evertree, 3 fishing>, to=<last layer>, resource=<the
--               column's word>, caption=. The efficiency the screen shows and
--               the resource each layer takes, in two column pairs.

local T = require('Module:GameTable')
-- The Justice cases' styles (picker, colours, a narrow screen's icons).
local STYLES = 'Template:Caverns/styles.css'
local PerLevel = require('Module:PerLevel')
local Numbers = require('Module:NumberFormater')
local p = T.subject('Caverns', {})

-- What the wiki calls each villager, by the game's index. The game names them
-- only by role (Explorer, Engineer, Conjuror, Measurer, Librarian). Editors
-- keep this, one line per villager.
local NAMES = {
    Polonai = 0,
    Kaipu = 1,
    Cosmo = 2,
    Minau = 3,
    Bolaia = 4,
}

-- The column pairs a table is laid out in.
local COLUMNS = 3

-- Every amount is drawn as {{Numdisplay}} draws it: the game's own notation,
-- the exact figure on hover. '%.0f' writes the whole number out in full, which
-- NumberFormater needs: it refuses exponent notation.
local function amount(value)
    if value == nil then return '&mdash;' end
    return Numbers.formatnumberwithtootip(string.format('%.0f', value))
end

-- The game's text where it ships underscores for spaces ('Ringing_the_Bell').
local function unscored(text)
    return (tostring(text or ''):gsub('_', ' '))
end

-- A sampled series' steps (rows of { key, steps = { { at, values } } }) under
-- one key, or nil.
local function series(rows, key)
    for _, one in ipairs(rows or {}) do
        if one.key == tostring(key) then return one.steps end
    end
    return nil
end

-- A grid's first value at each step, by its `at`.
local function byAt(steps)
    local out = {}
    for _, step in ipairs(steps or {}) do out[step.at] = step.values[1] end
    return out
end

local function villager(name)
    local index = NAMES[name]
    if index == nil then return nil end
    return series(T.rows('Caverns', 'villagers'), index)
end

-- Entries the page lays down its columns, `groups` side by side, listed in
-- the order a reader meets them across each row (for Module:GameTable's
-- perRow), and how many rows that makes.
local function acrossRows(list, groups)
    local per = math.ceil(#list / groups)
    local ordered = {}
    for at = 1, per do
        for group = 0, groups - 1 do
            local one = list[at + group * per]
            if one then ordered[#ordered + 1] = one end
        end
    end
    return ordered, per
end

function p.villagerExp(frame)
    local one = villager(frame.args.villager)
    local first = tonumber(frame.args.from) or 2
    local last = tonumber(frame.args.to)
    if one == nil or last == nil or last < first then
        return '<span class="error">Caverns villagerExp needs villager=, from= and to=</span>'
    end
    -- The step at k finishes level k, so reaching level L takes the step at L - 1.
    local exp = {}
    for at, value in pairs(byAt(one)) do exp[at + 1] = value end
    local levels = {}
    for level = first, last do levels[#levels + 1] = level end
    local ordered = acrossRows(levels, COLUMNS)
    local rows = {}
    for _, level in ipairs(ordered) do
        rows[#rows + 1] = { key = level, cells = { level = tostring(level), exp = amount(exp[level]) } }
    end
    return T.draw(frame, { name = 'villagerExp', class = 'wikitable mw-collapsible', caption = 'EXP Requirements',
        perRow = COLUMNS, rows = rows, columns = { { id = 'level', head = 'Level' }, { id = 'exp', head = 'Xp required' } } })
end

function p.layers(frame)
    local wanted = tonumber(frame.args.cavern)
    local last = tonumber(frame.args.to)
    local resource = frame.args.resource or ''
    local steps = wanted and series(T.rows('Caverns', 'layers'), wanted)
    -- The screen shows a layer's efficiency times the cavern's shownEfficiency.
    local shown
    for _, one in ipairs(T.rows('Caverns', 'caverns')) do
        if one.index == wanted then shown = one.shownEfficiency end
    end
    if steps == nil or shown == nil or last == nil or resource == '' then
        return '<span class="error">Caverns layers needs cavern=, to= and resource=</span>'
    end
    -- Each step is a layer: `at` the layer, its values the efficiency and the
    -- resource it takes.
    local list = {}
    for _, step in ipairs(steps) do
        if step.at <= last then list[step.at] = step end
    end
    local rows = {}
    for _, step in ipairs((acrossRows(list, 2))) do
        rows[#rows + 1] = { key = step.at, cells = { layer = tostring(step.at), eff = amount(step.values[1] * shown),
            needs = amount(step.values[2]) } }
    end
    return T.draw(frame, { name = 'layers', caption = frame.args.caption, perRow = 2, rows = rows, columns = {
        { id = 'layer', head = 'Layer' }, { id = 'eff', head = 'Eff' }, { id = 'needs', head = resource } } })
end

-- One rule-per-step table: grid=<name in the data's grids>, heads=<the
-- column headings of one group, comma-separated, the step's first>,
-- groups=<how many groups side by side>, caption=, collapsible=yes.
function p.grid(frame)
    local rows = T.values('Caverns', 'values').grids[frame.args.grid or '']
    local heads = mw.text.split(frame.args.heads or '', ',', true)
    local groups = tonumber(frame.args.groups) or 1
    if rows == nil or #heads < 2 then
        return '<span class="error">Caverns grid needs grid= and heads=</span>'
    end
    local list = {}
    for _, row in ipairs(rows) do list[#list + 1] = row end
    local columns = {}
    for i, head in ipairs(heads) do columns[i] = { id = 'c' .. i, head = head } end
    local drawn = {}
    for _, row in ipairs((acrossRows(list, groups))) do
        local cells = { c1 = tostring(row.at) }
        for i, value in ipairs(row.values) do cells['c' .. (i + 1)] = amount(value) end
        drawn[#drawn + 1] = { key = row.at, cells = cells }
    end
    local class = 'wikitable'
    if frame.args.collapsible == 'yes' then class = class .. ' mw-collapsible' end
    -- One step per row, groups side by side when asked: a table read down its
    -- columns.
    return T.draw(frame, { name = frame.args.grid, form = 'table', class = class, caption = frame.args.caption,
        perRow = groups, columns = columns, rows = drawn })
end

-- The tables read from the game's own tables, below. Each takes, besides its
-- own arguments, wiki-written text the game does not hold:
--   note<k>=   appended under row k's last game cell, with a line break
--   <Column>:<k>=  row k's cell in a column only the wiki writes; the column
--              is named, with its place, in extra=<Column>@<place>,...
-- Rows count from 1 in the order the table draws them.

-- What the wiki calls each of the Hole's resources, by the game's index. The
-- game draws each as a glyph and names none of them. 0-9 the Well's sediments,
-- 10-19 the harp notes, 20-29 the rupies, 30 on the Fountain's currencies.
-- Editors keep this: file= the picture, text= the name beside it.
local RESOURCES = {
    [0] = { file = 'Gravel', text = 'Gravel' },
    [1] = { file = 'Goldust', text = 'Goldust' },
    [2] = { file = 'Redstone', text = 'Redstone' },
    [3] = { file = 'Mythril', text = 'Mythril' },
    [4] = { file = 'Cobaltine', text = 'Cobaltine' },
    [5] = { file = 'Bruntine', text = 'Bruntine' },
    [6] = { file = 'Freezium', text = 'Freezium' },
    [7] = { file = 'Sweetium', text = 'Sweetium' },
    [8] = { file = 'Rad Coral', text = 'Rad Coral' },
    [9] = { file = 'Hyper Coral', text = 'Hyper Coral' },
    [10] = { file = 'Harp Note0', text = 'Crotchet Note', plain = true },
    [11] = { file = 'Harp Note1', text = 'Natural Note', plain = true },
    [12] = { file = 'Harp Note2', text = 'Bass Note', plain = true },
    [13] = { file = 'Harp Note3', text = 'Treble Note', plain = true },
    [14] = { file = 'Harp Note4', text = 'Eighth Note', plain = true },
    [15] = { file = 'Harp Note5', text = 'Quaver Note', plain = true },
    [16] = { file = 'Harp Note6', text = 'Sharp Note', plain = true },
    [17] = { file = 'Harp Note7', text = '(F)Clef Note', plain = true },
    [18] = { file = 'Harp Note8', text = '(G)Clef Note', plain = true },
    [19] = { file = 'Harp Note9', text = 'Sixteenth Note', plain = true },
    [30] = { file = 'HoleFountainCoin0', text = 'Bronze Coin' },
    [31] = { file = 'HoleFountainCoin1', text = 'Silver Coin' },
    [32] = { file = 'HoleFountainCoin2', text = 'Gold Coin' },
    [33] = { file = 'HoleFountainCoin3', text = 'Dollar Bill' },
    [34] = { file = 'HoleFountainCoin4', text = 'Credit Bill' },
    [35] = { file = 'HoleFountainCoin5', text = 'Treasury Bill' },
    [36] = { file = 'HoleFountainCoin6', text = 'Moolah Stack' },
    [37] = { file = 'HoleFountainCoin7', text = 'Shilling Stack' },
    [38] = { file = 'HoleFountainCoin8', text = 'Greane Stack' },
}
-- A currency picture (beside a price, a cost or a requirement), drawn by
-- Module:CurrencyIcon: at its own size, no wider than 24px, or 16px for a
-- harp note. Each table that draws one loads the stylesheet once.
local Icon = require('Module:CurrencyIcon')
local CURRENCY, NOTE = 24, 16

local function currency(file, max, extension)
    return Icon.icon(file, { max = max, extension = extension })
end

-- The stylesheet follows the table on a line of its own: a table's `{|` opens
-- one only at the start of a line.
local function styled(text)
    return text .. '\n' .. Icon.styles()
end

-- What the wiki calls each rupie, by the game's number. The game draws them
-- and names none. Editors keep this, one line per rupie.
local RUPIE_NAMES = {
    [0] = 'Basic Red Rupie',
    [1] = 'Basic Green Rupie',
    [2] = 'Basic Blue Rupie',
    [3] = 'Decent Yellow Rupie',
    [4] = 'Decent Pink Rupie',
    [5] = 'Decent Green Rupie',
    [6] = 'Elegant Orange Rupie',
    [7] = 'Elegant Blue Rupie',
    [8] = 'Elegant Purple Rupie',
    [9] = 'Master Rupie',
    [10] = 'White Rupie',
    [11] = 'Dark Rupie',
}
-- Rupies 0 to 9 are also resources 20 to 29, drawn with their picture and name.
for rupie = 0, 9 do RESOURCES[20 + rupie] = { file = 'Rupie' .. rupie, text = RUPIE_NAMES[rupie] } end

-- A rupie with its picture and the wiki's name for it.
local function rupie(number)
    return currency('Rupie' .. number, CURRENCY) .. ' '
        .. (RUPIE_NAMES[number] or ('Rupie ' .. number))
end

-- What the wiki shows for each measurement's stat, by the stat's index in the
-- game's list (GLOOMIE_KILLS, CROPS_FOUND, ...). A stat not listed shows the
-- game's name.
local STATS = {
    [0] = '[[Gloomie Mushroom]] Kills',
    [1] = '[[Farming|Crops]] Found',
    [2] = 'Account Level',
    [3] = '[[Tome]] Score',
    [4] = 'Total [[Skills]] level',
    [6] = '[[Deathnote]] PTS',
    [7] = 'Highest Damage Dealt',
    [8] = '[[Slab]] Items',
    [9] = '[[The_Caverns#Bolaia,_Student_of_Cavern_Lore|Studies]] done',
    [10] = '[[Ancient Golem]] Kills',
}

-- The harp strings' letters and pictures, by string. The game draws them.
local STRINGS = {
    [0] = { 'C', 'Note String' }, [1] = { 'D', 'Opal Twine' }, [2] = { 'E', 'Power Chord' },
    [3] = { 'F', 'Triplet String' }, [4] = { 'G', 'Melodic Twine' },
    [5] = { 'A', 'Resonant String' }, [6] = { 'B', 'Kunwonn Twine' },
}

-- The jars' names, the rupie kinds each gives, and what the Bell's methods are
-- paid with: the game draws all three and names none.
local JARS = {
    [0] = 'Simple Jar', [1] = 'Tall Jar', [2] = 'Ornate Jar', [3] = 'Great Jar',
    [4] = 'Enchanted Jar', [5] = 'Artisan Jar', [6] = 'Epic Jar', [7] = 'Gilded Jar',
    [8] = 'Ceremony Jar', [9] = 'Heirloom Jar',
}
local RUPIE_KINDS = { [0] = 'Basic', [3] = 'Decent', [5] = 'White', [6] = 'Elegant', [8] = 'Dark', [9] = 'Master' }
local METHOD_COSTS = {
    [0] = function () return currency('Coins', CURRENCY, 'gif') .. '[[Coins]]' end,
    [1] = function () return currency('Mythril', CURRENCY) .. ' Mythril' end,
    [2] = function () return currency('Bits', CURRENCY) .. ' [[Bits]]' end,
    [3] = function () return currency('Harp Note4', NOTE) .. ' Eighth Note' end,
    [4] = function () return currency('Atoms', CURRENCY) .. '[[Atom Collider|Atoms]]' end,
    [5] = function () return rupie(5) end,
}

-- A number as written, never in exponent notation: whole numbers in full,
-- fractions to what they hold.
local function written(value)
    if value == math.floor(value) then return string.format('%.0f', value) end
    local text = string.format('%.6f', value):gsub('0+$', '')
    return text
end

-- An amount as {{Numdisplay}} draws it, keeping a fraction the game keeps.
local function figure(value)
    if value == nil then return '&mdash;' end
    return Numbers.formatnumberwithtootip(written(value))
end

local function picture(file, size)
    return '[[File:' .. file .. '.png|' .. (size and (size .. 'px|') or '') .. 'link=]]'
end

-- One of the Hole's resources, as the wiki shows it.
local function resource(index)
    local one = RESOURCES[index]
    if one == nil then return 'Resource ' .. tostring(index) end
    if one.file == nil then return one.text end
    local cap = one.file:find('^Harp Note') and NOTE or CURRENCY
    if one.text == nil then return currency(one.file, cap) end
    if one.plain then return currency(one.file, cap) .. ' ' .. one.text end
    return currency(one.file, cap) .. '&nbsp;' .. one.text
end

-- Words the game writes in capitals that stay in capitals.
local UPPER = { EXP = true, AFK = true, DMG = true, MP = true, HP = true, LV = true, EMP = true, POW = true }

-- 'THE WELL' as 'The Well'. The game writes these names in capitals.
local function titled(text)
    return (tostring(text):gsub("(%w[%w']*)", function (word)
        if UPPER[word:upper()] then return word:upper() end
        return word:sub(1, 1):upper() .. word:sub(2):lower()
    end))
end

-- A line of a description that reads the player's save back to them ("Total
-- Bonus: +$%", "This will happen in #"): it holds no fact about the game.
local function readout(line)
    return line:find('[%$#%^~]') or line:find('|[%%x]') or line:find('Total Bonus', 1, true)
        or mw.text.trim(line):match('^%u$')
end

-- The game's text as a page shows it. `@` is a line break (a run of them one,
-- none at either end), and a line after the first that is a readout of the
-- save is left out; `|` breaks a line in a small box and is a space here.
-- `value`, where given, stands for `{` (and `1 + value/100` for `}`); every
-- other mark is a number the game fills from a save, and is shown as X.
-- `drop` removes the marks instead, where the article writes the bonus bare.
-- `fill`, where given, is what each mark is written as (a mark it does not
-- name is still X). A phrase that only reports the player's total ("Total
-- bonus: $x") is left out wherever it sits.
local function said(text, value, drop, fill)
    local raw = tostring(text or '')
    local kept = {}
    for line in mw.text.gsplit(raw, '@', true) do
        if line:match('%S') and (#kept == 0 or not readout(line)) then
            kept[#kept + 1] = mw.text.trim(line)
        end
    end
    local out = table.concat(kept, '<br>')
    out = out:gsub('%s*Total [Bb]onus:%s*[{}%$#%^~][x%%]?', '')
    -- Sentences that report the player's own counts: "You have mined # so far!",
    -- "I see you currently have $ different strings ... worth } more!", and the
    -- per-class tally "Beginner:!, Warrior:#, Archer:$, Mage:%".
    out = out:gsub('%s*You have [^.!<]-[%$#%^~][^.!<]-[.!]', '')
    out = out:gsub('%s*I see you currently have [^!<]-!', '')
    -- The schematic's BESTS: label (a glyph, 尬) heads the tally and goes with it.
    out = out:gsub('\229\176\172(%s*Beginner:)', '%1')
    out = out:gsub('%s*Beginner:[^<]-Mage:%%', '')
    out = out:gsub('{~}', 'MinDmg-MaxDmg')
    out = out:gsub('|', ' ')
    if fill then
        -- One pass, so a filled mark's own braces are never read as marks.
        out = out:gsub('[{}%$%^~#]', function(mark) return fill[mark] or 'X' end)
        return (out:gsub('%s+', ' '):gsub('^ ', ''))
    elseif drop then
        out = out:gsub('{', ''):gsub('}%%', '%%'):gsub('}x', 'x'):gsub('}', 'x')
    elseif value ~= nil then
        out = out:gsub('{', written(value)):gsub('}', written(1 + value / 100))
    end
    out = out:gsub('[{}%$%^~#]', 'X')
    return (out:gsub('%s+', ' '):gsub('^ ', ''))
end

-- A per-level bonus, written through Module:PerLevel: `{` is the bonus, `}` one
-- plus it in hundredths (the game's x follows), a bonus that compounds
-- (`compounds` times a level) is that number to the level's power, and `$`
-- is `dollar`, a curve of the level, where the data gives one.
--- The text with `{` filled by its curve and `}` one plus it in hundredths,
--- where the data gives the bonus's curve (a measurement's, a monument reward's).
local function curved(text, curve)
    if curve == nil then return said(text, nil, true) end
    return said(text, nil, nil, { ['{'] = PerLevel.text(curve), ['}'] = PerLevel.text(curve, 'multi') })
end

-- A generated note under a cell: what the game shows in place of a number, or its doubling.
local function generatedNote(note)
    if not note or note == '' then return '' end
    return "<br><small>''" .. note .. "''</small>"
end

local function perLevel(text, value, compounds, dollar)
    if value == nil then return said(text, nil, true) end
    local curve = compounds and { kind = 'power', per = compounds } or { kind = 'add', per = value }
    local fill = { ['{'] = PerLevel.text(curve), ['}'] = PerLevel.text(curve, 'multi') }
    if dollar then fill['$'] = PerLevel.text(dollar) end
    return said(text, nil, false, fill)
end

-- The wiki's own columns: extra=<Column>@<place>,... and <Column>:<k>= per row.
local function extras(frame)
    local list = {}
    for one in mw.text.gsplit(frame.args.extra or '', ',', true) do
        local name, place = one:match('^%s*(.-)@(%d+)%s*$')
        if name then list[#list + 1] = { name = name, place = tonumber(place) } end
    end
    table.sort(list, function (a, b) return a.place < b.place end)
    return list
end

-- A row's note is the wiki's: Data:Caverns Notes, TableNote|<table>|<row>|note=,
-- the row counted from 1. It follows the row's last cell (or its noteAt cell).
local function withExtras(frame, cells, k, heads, notes, name)
    local list = extras(frame)
    local noted = notes and name and notes.get(name, k)
    local note = noted and noted.note
    local at = cells.noteAt or #cells
    if note and note ~= '' and #cells > 0 then cells[at] = cells[at] .. '<br>' .. note end
    for _, one in ipairs(list) do
        local cell = heads and one.name or (frame.args[one.name .. ':' .. k] or '')
        table.insert(cells, math.min(one.place, #cells + 1), cell)
    end
    return cells
end

-- The line under a table: the wiki's own words about it (what a column means),
-- from Data:Caverns Notes, TableNote|<table>|footer|note=.
local function footer(notes, name)
    local noted = notes.get(name, 'footer')
    if noted and noted.note and noted.note ~= '' then return '\n' .. noted.note end
    return ''
end

-- A table from rows of cells: head is the column names, rows a list of cells.
-- `name` names the table on Data:Caverns Notes, where its rows' notes and its
-- footer are.
local function drawn(frame, class, caption, head, rows, name)
    local notes = name and T.notes('Data:Caverns Notes')
    local heads = withExtras(frame, head, 0, true)
    -- A table with no headings (a list of lines) takes its columns from its
    -- widest row and draws no heading row.
    local count = #heads
    for _, cells in ipairs(rows) do count = math.max(count, #cells) end
    local columns = {}
    for i = 1, count do
        local head = heads[i] or ''
        columns[i] = { id = 'c' .. i, head = head }
        -- A cost scaling with its formula is long text; its card line keeps its label.
        if head == 'Cost Scaling' then columns[i].role, columns[i].chip = 'plain', 'big' end
        -- A cost is a labelled chip on a card: its calculator would read as text, whose label a card hides.
        if head:find('Cost', 1, true) and head ~= 'Cost Scaling' then columns[i].card = 'chips' end
    end
    local width, out, raw = #heads, {}, false
    for k, cells in ipairs(rows) do
        local before = frame.args['before' .. k]
        if before and before ~= '' then
            out[#out + 1] = { raw = '!colspan="' .. width .. '"|' .. before }
        end
        local filled = withExtras(frame, cells, k, nil, notes, name)
        if cells.header then
            -- A row opening with a heading cell of its own (a level spanning
            -- rows) is written as it stands, so the table stays a table.
            raw = true
            out[#out + 1] = { raw = '|-\n' .. cells.header .. '\n|' .. table.concat(filled, '||') }
        else
            local row = {}
            for i, cell in ipairs(filled) do row['c' .. i] = cell end
            out[#out + 1] = { key = k, cells = row }
        end
    end
    return styled(T.draw(frame, { name = 'drawn', form = raw and 'table' or nil, class = class, caption = caption,
        head = #heads > 0, columns = columns, rows = out })) .. (notes and footer(notes, name) or '')
end

local function list(rows)
    local out = {}
    for _, row in ipairs(rows) do out[#out + 1] = row end
    return out
end

local function classOf(frame, default)
    local class = frame.args.class
    if class == nil or class == '' then class = default or 'wikitable' end
    return class
end

function p.sediments(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Caverns', 'sediments')) do
        local needs = one.index == 0 and 'Unlocked from start'
            or ('Clear ' .. figure(one.rocksToClear) .. ' ' .. currency('Rock Layer', CURRENCY))
        rows[#rows + 1] = { resource(one.index), needs }
    end
    return drawn(frame, classOf(frame), frame.args.caption, { 'Sediment', 'Rocks to Unlock' }, rows, 'sediments')
end

-- How many measurements have a picture on the wiki (Measure 1 Icon to Measure
-- 16 Icon; the first is drawn as an opal). Editors raise it as they upload.
local MEASURE_PICTURES = 17

-- How many schematics have a picture on the wiki (Schematic0 to Schematic105).
-- Editors raise it as pictures are uploaded.
local SCHEMATIC_PICTURES = 106

-- The Kaipu level that first offers a schematic: the lowest level whose
-- offered count (the data's grids.schematicsOffered) passes its position, or
-- nil where no level offers it.
local function offeredAt(position, offered)
    local best
    for _, step in ipairs(offered or {}) do
        if step.values[1] > position and (best == nil or step.at < best) then best = step.at end
    end
    return best
end

function p.schematics(frame)
    local rows, last = {}, false
    local offered = T.values('Caverns', 'values').grids.schematicsOffered
    for _, one in ipairs(T.rows('Caverns', 'schematics')) do
        local paid = RESOURCES[one.costResource]
        local row = {
            one.position < SCHEMATIC_PICTURES and picture('Schematic' .. one.position) or '',
            "'''" .. one.name .. "'''",
            figure(one.cost) .. ((paid and (paid.plain or paid.file == nil)) and ' ' or '')
                .. resource(one.costResource),
            T.glyphs(said(one.description), 'Caverns Schematics'),
        }
        local at = offeredAt(one.position, offered)
        local level = at and tostring(at) or 'Never'
        row.header = '!' .. (level ~= last and level or '')
        last = level
        rows[#rows + 1] = row
    end
    return drawn(frame, classOf(frame, 'wikitable mw-collapsible'), frame.args.caption,
        { 'level', 'Image', 'Name', 'Cost', 'Bonus' }, rows, 'schematics')
end

-- A block grouped by the game's numbers from 0: mw.loadJsonData reads the keys
-- "0", "1", "2" as a list from 1.
local function grouped(block, number)
    return block and block[number + 1]
end

function p.majiks(frame)
    local group = grouped(T.values('Caverns', 'values').majiks, tonumber(frame.args.group) or 0)
    if group == nil then return '<span class="error">Caverns majiks needs group=0, 1 or 2</span>' end
    local rows = {}
    for _, one in ipairs(group) do
        -- The game's enhanceMaxLevel counts levels from 0: the last level is one more.
        rows[#rows + 1] = {
            one.name, perLevel(one.description, one.bonusPerLevel, one.compounds), tostring(one.enhanceMaxLevel + 1),
            noteAt = 2,
        }
    end
    return drawn(frame, classOf(frame), frame.args.caption or 'Hole Majik', { 'Name', 'Bonus', 'Max Level' }, rows,
        'majiks' .. (tonumber(frame.args.group) or 0))
end

function p.fountain(frame)
    local number = tonumber(frame.args.water) or 0
    local water = grouped(T.values('Caverns', 'values').fountain, number)
    if water == nil then return '<span class="error">Caverns fountain needs water=0, 1 or 2</span>' end
    local rows = {}
    for _, one in ipairs(water) do
        -- dollarShows names what the game draws for `$` where it is no number.
        local shows = one.dollarShows and ('The game shows ' .. one.dollarShows .. ' here.')
        rows[#rows + 1] = {
            picture('HoleFountainUpg' .. number .. '_' .. one.index),
            one.name, resource(one.resource), figure(one.baseCost),
            figure(one.costMultiplier) .. (one.cost and T.costs({ formula = one.cost }) or ''),
            T.glyphs(perLevel(one.description, one.bonusPerLevel, nil, one.dollarCurve), 'Caverns Fountain') .. generatedNote(shows),
        }
    end
    return drawn(frame, classOf(frame), frame.args.caption,
        { 'Image', 'Name', 'Currency', 'Base Cost', 'Cost Scaling', 'Bonus/Description' }, rows, 'fountain')
end

-- The Cove's upgrades on one page: page=0 Crystal, page=1 Jeweled. A level
-- costs base^LV + LV of the upgrade's shape, five times that on every second
-- upgrade, before the discounts a save gives.
function p.cove(frame)
    local page = tonumber(frame.args.page) or 0
    local rows = {}
    for _, one in ipairs(T.rows('Caverns', 'cove')) do
        if one.page == page then
            local cost = written(one.costBase) .. '<sup>LV</sup> + LV'
            if one.costTimes ~= 1 then cost = written(one.costTimes) .. ' &times; (' .. cost .. ')' end
            rows[#rows + 1] = {
                one.name, perLevel(one.description, one.bonusPerLevel, nil, one.dollarCurve),
                currency(one.shape, CURRENCY) .. ' [[' .. one.shape .. ']]',
                cost .. (one.cost and T.costs({ formula = one.cost,
                    note = 'Before the discounts a save gives.' }) or ''),
            }
        end
    end
    return drawn(frame, classOf(frame), frame.args.caption, { 'Name', 'Bonus', 'Currency', 'Cost' }, rows, 'cove')
end

function p.measurements(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Caverns', 'measurements')) do
        local image = one.index == 0 and picture('Opal', 32)
            or (one.index < MEASURE_PICTURES and picture('Measure ' .. one.index .. ' Icon') or '')
        rows[#rows + 1] = {
            tostring(one.index + 1), image,
            T.glyphs(curved(titled(one.description), one.bonusCurve), 'Caverns Measurements'),
            -- A quantity of the stat typed, the multiplier it gives (the game's
            -- MeasurementMulti, on the bot's formula).
            (STATS[one.statIndex] or titled(one.stat)) .. (one.multi and T.atLevel({
                name = 'measure' .. one.index, label = 'Qty', min = 0,
                outputs = { { label = 'Multi', formula = one.multi } } }) or ''),
            -- Typed a level, its costs from the bot's formula, before the Fountain's cut.
            resource(one.costResource) .. (one.cost and T.costs({ formula = one.cost,
                note = "Before the Fountain's cut." }) or ''),
        }
    end
    return drawn(frame, classOf(frame), frame.args.caption or 'Measurements',
        { 'Level', 'Image', 'Bonus', 'Multi Stat', 'Cost' }, rows)
end

function p.studies(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Caverns', 'studies')) do
        rows[#rows + 1] = { titled(one.cavern), perLevel(one.description, one.bonusPerLevel) }
    end
    return drawn(frame, classOf(frame, 'wikitable mw-collapsible mw-uncollapsed'), frame.args.caption,
        { 'Cavern', 'Bonus' }, rows, 'studies')
end

-- A formula on L (the bot's plain arithmetic with pow) as a written fill:
-- (5000 + 800 * L) * pow(1.25, L) is {(5000 + 800 × level) × 1.25^level}.
local function formulaFill(formula)
    local text = tostring(formula):gsub('pow%(([^,()]+),%s*([^()]+)%)', '%1^%2')
    text = text:gsub('%*', '×'):gsub('/', '÷'):gsub('%f[%w]L%f[%W]', 'level')
    return '{' .. text .. '}'
end

-- The amplifiers: what each does to the hounds, its { the game's formula of
-- the amplifier's level (a per-level fill where the formula is linear).
-- The score an amplifier's level adds: its multiplier at level 1 less that at
-- level 0 (the data's grids.ampMulti).
function p.amplifiers(frame)
    local rows = {}
    local multis = T.values('Caverns', 'values').grids.ampMulti
    for _, one in ipairs(T.rows('Caverns', 'amplifiers')) do
        local fill = (one.curve and PerLevel.text(one.curve)) or (one.formula and formulaFill(one.formula))
        local effect = fill and said(one.description, nil, false, { ['{'] = fill }) or said(one.description)
        local multi = byAt(series(multis, one.index))
        local score = (multi[1] and multi[0]) and ('+' .. string.format('%.2f', multi[1] - multi[0]) .. 'x') or ''
        rows[#rows + 1] = {
            picture('Den Amplifier ' .. one.index), titled(one.name), effect,
            score, tostring(one.maxLevel),
        }
    end
    return drawn(frame, classOf(frame), frame.args.caption, { 'Image', 'Name', 'Buff', 'Score', 'Max Level' }, rows, 'amplifiers')
end

local function monument(frame)
    return T.rows('Caverns', 'monuments')[(tonumber(frame.args.monument) or 0) + 1]
end

function p.monumentUnlocks(frame)
    local one = monument(frame)
    if one == nil then return '<span class="error">Caverns monumentUnlocks needs monument=0, 1 or 2</span>' end
    local rows = {}
    for _, unlock in ipairs(one.unlocks) do rows[#rows + 1] = { figure(unlock.hours), said(unlock.bonus) } end
    return drawn(frame, classOf(frame), frame.args.caption or 'Monument Unlocks by Hours', { 'Hours', 'Bonus' }, rows, 'monumentUnlocks')
end

-- A monument's rewards: an opal, then each bonus with how it grows. A bonus
-- worth 30 or more a level decays toward that cap; a multiplier's cap is
-- written `1 + cap/100`x.
-- A monument's rewards: the Opal, then its ten rewards with the first wave each
-- can be offered at (from the game's roll). The Opal can replace a wave's first
-- choice from the first wave on (Bravery_OpalRewardChanceDEC and its kin). How
-- a reward stacks is the wiki's remark: a note on Data:Caverns Notes, one
-- table per monument (braveryRewards, justiceRewards, wisdomRewards):
-- TableNote <table>|<n>|type=, n the reward from 1, or Opal.
-- A reward's name, read from the game's text: its marks (`+{%`, `}x`, `{`) and
-- line breaks (`|`) taken out, so `}x Harp|Note Gain` is "Harp Note Gain".
local function rewardName(text)
    local name = mw.text.trim((tostring(text or ''):gsub('[{}%%|]', ' '):gsub('^%s*%+?%s*x?%s', ' '):gsub('%s+', ' ')))
    return (name:gsub('^%l', string.upper))
end

function p.monumentRewards(frame)
    local one = monument(frame)
    if one == nil then return '<span class="error">Caverns monumentRewards needs monument=0, 1 or 2</span>' end
    -- The heads keep their numbers (head4 the scale, not drawn), so an
    -- article's head5= is still the cap.
    local heads = { 'Bonus', 'Buff Type', 'Can Appear At', 'Scale Type', 'Cap' }
    local notes = T.notes('Data:Caverns Notes')
    local below = footer(notes, one.name:lower() .. 'Rewards')
    -- The game text starts with <nowiki/>, not a space: a space would start a
    -- card body's line as preformatted text, and a bare + after a table's | is
    -- a caption.
    -- The reward's name leads (a card's title), its game text with the curve
    -- below it, and the buff type is a tag beside where it appears. The curve
    -- shows how it scales, so the scale has no column. The buff type is the
    -- data's `stacks`: how the reward stacks in the stat it feeds, read from
    -- that stat's formula. The game's `x` and `%` marks are how the text reads,
    -- not how the bonus stacks (a monument's Bonuses Multi is added to Cosmo's
    -- bonus; its Opal chance multiplies the base chance). A note's type= still
    -- stands over it (the Opal's).
    local rows = { { key = 'Opal', cells = { name = 'Opal', bonus = '<nowiki/>+1 ' .. picture('Opal', 36) .. '&nbsp;Opal',
        type = '', wave = 'Wave 1+', cap = '' } } }
    for at, reward in ipairs(one.rewards) do
        local cap = ''
        if reward.decays then
            cap = tostring(reward.bonus):find('}', 1, true) and (written(1 + reward.value / 100) .. 'x')
                or (written(reward.value) .. '%')
        end
        rows[#rows + 1] = { key = at, cells = { name = rewardName(reward.bonus),
            bonus = '<nowiki/>' .. curved(reward.bonus, reward.curve), type = reward.stacks or '',
            wave = reward.wave and ('Wave ' .. reward.wave .. '+') or '', cap = cap } }
    end
    return T.draw(frame, { name = one.name:lower() .. 'Rewards', class = classOf(frame), notes = notes,
        caption = frame.args.caption, rows = rows, columns = {
            { id = 'name', head = 'Reward' }, { id = 'bonus', head = heads[1], role = 'long' },
            { id = 'type', head = heads[2] }, { id = 'wave', head = heads[3] },
            { id = 'cap', head = heads[5] } } }) .. below
end

local FOE_FONT = { ['['] = '%', [';'] = ':', [']'] = '/' }

function p.braveryLines(frame)
    local part, lines = frame.args.part, T.values('Caverns', 'values').braveryLines
    local rows, head = {}, nil
    if part == 'foes' then
        head = { 'Enemy', 'DIalogue' }
        -- The foe font draws `[` as a per cent sign, `;` as a colon and `]` as
        -- a slash (its pictures [_w, ;_w and ]_w).
        for _, one in ipairs(lines.foes) do
            local foe = said((one.foe:gsub('[%[;%]]', FOE_FONT)))
            rows[#rows + 1] = { foe, said(one.line) }
        end
    elseif part == 'defeat' or part == 'fled' then
        for _, line in ipairs(lines[part]) do rows[#rows + 1] = { said(line) } end
    else
        return '<span class="error">Caverns braveryLines needs part=foes, defeat or fled</span>'
    end
    -- A list of lines has no heading row: drawn leaves it out.
    return drawn(frame, classOf(frame), frame.args.caption, head or {}, rows, 'braveryLines')
end

-- The Justice monument's end-of-run lines: the judge's when no chest was
-- collected, then when one was.
function p.justiceEndings(frame)
    local endings = T.values('Caverns', 'values').justiceEndings
    local rows = {
        { said(endings.none.text), 'No Retirement Chests' },
        { said(endings.chests.text), 'Yes Retirement Chests' },
    }
    return drawn(frame, classOf(frame), frame.args.caption or 'Justice Monument Dialogue', { 'Dialogue', 'Ending' }, rows, 'justiceEndings')
end

function p.harpStrings(frame)
    local rows = {}
    local harp = T.values('Caverns', 'values').harp
    local rules, makers = harp.rules, -1
    for _, one in ipairs(harp.strings) do
        local names = STRINGS[one.index] or { '?', '?' }
        -- A string the game has made gives a bonus each level; one it has not gives none.
        local made = one.levelBonusPerLevel ~= 0
        -- Each string that creates notes makes 1 / divisor of the one before; the opal string's chance
        -- falls with each opal found.
        local more = ''
        if rules and made and tostring(one.strumEffect):find('^Creates') then
            makers = makers + 1
            if makers > 0 then more = ' (1/' .. math.floor(rules.divisor ^ makers) .. " of the first string's notes)" end
        elseif rules and made and tostring(one.strumEffect):find('opal') then
            more = ' (× ' .. rules.opalBase .. ' for each opal found)'
        end
        rows[#rows + 1] = {
            picture(names[1] .. ' String Letter'), '[[File:' .. names[2] .. '.png|link=]]',
            made and (said(one.strumEffect) .. more) or 'N/A', made and said(one.levelBonus, nil, true) or 'N/A',
            noteAt = 3,
        }
    end
    return drawn(frame, classOf(frame), frame.args.caption, { 'Letter', 'Name', 'Strum Effect', 'LV Bonus' }, rows, 'harpStrings')
end

-- A cost to the hundredth, as the harp's screen writes it.
local function hundredths(value)
    return math.floor(value * 100 + 0.5) / 100
end

-- The harp's notes: note 0 is known from the start, and note k + 1 costs what
-- the data's grids.harpNotes gives at k notes known, paid in note k.
function p.harpNotes(frame)
    local rows = {}
    local costs, count = {}, 0
    for _, step in ipairs(T.values('Caverns', 'values').grids.harpNotes) do
        costs[step.at + 1] = step.values[1]
        count = math.max(count, step.at + 2)
    end
    for number = 0, count - 1 do
        local note = RESOURCES[10 + number]
        local paid = costs[number]
        local cost = paid and (figure(hundredths(paid)) .. ' ' .. currency('Harp Note' .. (number - 1), NOTE))
            or 'Unlocked From Start'
        rows[#rows + 1] = { picture(note.file, 36), note.text, cost }
    end
    return drawn(frame, classOf(frame), frame.args.caption, { 'Image', 'Name', 'Cost to unlock' }, rows, 'harpNotes')
end

-- A Lamp wish's cost after the first: its base, then one more every
-- 1/costIncrement wishes, as the game floors `wishes * costIncrement + baseCost`.
-- What each further wish costs, written as a curve of the wishes already made
-- of that kind: a flat cost, a linear one through Module:PerLevel, or one of
-- the two wishes whose cost is a curve of its own (rounded down, as the game
-- does, where its power leaves a fraction).
-- A wish whose baseCost is this is one the game has not made.
local UNMADE = 999

-- Whether a wish is in the game.
local function made(one)
    return one.baseCost ~= UNMADE
end

-- Whether a wish's costs (the data's grids.lampCosts, by wishes made) are the
-- row's own rule, floor(made * costIncrement + baseCost), at every step.
local function linearCost(one, costs)
    for _, step in ipairs(costs or {}) do
        if math.floor(step.at * one.costIncrement + one.baseCost + 1e-9) ~= step.values[1] then return false end
    end
    return true
end

local function wishCost(one, costs)
    if not made(one) then return 'Not yet in the game' end
    if linearCost(one, costs) then
        if one.costIncrement == 0 then return written(one.baseCost) end
        if one.costIncrement >= 1 then
            return PerLevel.text({ kind = 'add', per = one.costIncrement, base = one.baseCost, counter = 'wish' })
        end
        return PerLevel.text({ kind = 'intervalAdd', x1 = one.baseCost, x2 = 1 / one.costIncrement, counter = 'wish' })
    end
    -- A wish whose cost is a curve of its own: {base + per × wish + wish^power},
    -- rounded down where the power leaves a fraction (the data's lampCostCurves).
    local curve
    for _, held in pairs(T.values('Caverns', 'values').lampCostCurves or {}) do
        if held.wish == one.index then curve = held end
    end
    if not curve then return '' end
    local text = written(curve.base) .. ' + ' .. written(curve.per) .. ' × wish + wish^' .. written(curve.power)
    if curve.power ~= math.floor(curve.power) then text = 'floor(' .. text .. ')' end
    return '{' .. text .. '}' .. (curve.below and (' (up to ' .. written(curve.below) .. ' wishes)') or '')
end

-- What a wish grants, from the game's text: the Lamp's reply, with each mark
-- filled as a curve of the wishes made. Where the bonuses are lines after the
-- reply's opening, the opening is left out. A wish whose text states no bonus
-- is the game's sentence; a note's buff= replaces it.
local function wishBuff(one)
    local fill = {}
    for mark, curve in pairs(one.markCurves or {}) do
        local perWish = { counter = 'wish' }
        for key, value in pairs(curve) do perWish[key] = value end
        fill[mark] = PerLevel.text(perWish)
    end
    local text = one.desc or ''
    if one.markCurves then
        local opening, rest = text:match('^([^@{}~#%$]*)@(.*)$')
        if opening and rest:find('[{}~#%$]') then text = rest end
    end
    return T.text(text, fill)
end

-- The Lamp's wishes. The wiki's notes (Data:Caverns Notes, TableNote
-- lampWishes|<name>) fill the Notes column and may replace a cell: buff=.
function p.lampWishes(frame)
    local heads = { 'Image', 'Name', 'Unlock<br>Cost', 'Buff', 'Cost per Wish', 'Notes' }
    local rows = {}
    local wishes = T.rows('Caverns', 'lamp')
    local grid = T.values('Caverns', 'values').grids.lampCosts
    -- Wish k (from 1) is unlocked by the k-th of the first wish (More Wishes):
    -- its cost at k - 1 of them made.
    local first
    for _, one in ipairs(wishes) do
        if one.index == 0 then first = byAt(series(grid, one.name)) end
    end
    for _, one in ipairs(wishes) do
        local unlock = one.index > 0 and first and first[one.index - 1]
        rows[#rows + 1] = { key = one.name, cells = {
            image = picture('Lamp Wish' .. one.index), name = one.name,
            unlock = unlock and figure(unlock) or '-',
            buff = wishBuff(one), cost = wishCost(one, series(grid, one.name)), notes = '' } }
    end
    return T.draw(frame, { name = 'lampWishes', title = 'name', class = classOf(frame),
        notes = T.notes('Data:Caverns Notes'), caption = frame.args.caption, rows = rows, columns = {
            { id = 'image', head = heads[1] }, { id = 'name', head = heads[2] }, { id = 'unlock', head = heads[3] },
            { id = 'buff', head = heads[4] }, { id = 'cost', head = heads[5], card = 'chips' }, { id = 'notes', head = heads[6] } } })
end

function p.rupies(frame)
    local heads = { 'Rupie', 'Req' }
    local rows = {}
    local rupies = list(T.values('Caverns', 'values').jars.rupies)
    local at = 1
    while at <= #rupies do
        local jar, span = rupies[at].jar, 0
        while rupies[at + span] and rupies[at + span].jar == jar do span = span + 1 end
        -- Each jar's rupies under a heading: its kind, and the jar that
        -- holds them.
        rows[#rows + 1] = { raw = '!colspan="2"|' .. (RUPIE_KINDS[jar] or '') .. ' &mdash; ' ..
            picture('HoleJar' .. jar) .. ' ' .. (JARS[jar] or '') }
        for k = at, at + span - 1 do
            local one = rupies[k]
            rows[#rows + 1] = { key = one.rupie, cells = { rupie = rupie(one.rupie),
                needs = one.needs and (figure(one.needs[2]) .. ' ' .. rupie(one.needs[1])) or 'NA' } }
        end
        at = at + span
    end
    return styled(T.draw(frame, { name = 'rupies', class = classOf(frame, 'wikitable mw-collapsible'),
        caption = frame.args.caption, rows = rows,
        columns = { { id = 'rupie', head = heads[1] }, { id = 'needs', head = heads[2] } } })) ..
        footer(T.notes('Data:Caverns Notes'), 'rupies')
end

-- Jar 0 is open from the start, and jar k + 1 costs what the data's
-- grids.jarCosts gives at k jars open, paid in rupie k.
function p.jars(frame)
    local rows = {}
    local costs = byAt(T.values('Caverns', 'values').grids.jarCosts)
    for _, one in ipairs(T.values('Caverns', 'values').jars.jars) do
        local cost = one.index > 0 and costs[one.index - 1]
        rows[#rows + 1] = {
            picture('HoleJar' .. one.index) .. '<br>' .. (JARS[one.index] or ''),
            said(one.description, nil, true),
            cost and (figure(cost) .. ' ' .. rupie(one.index - 1)) or 'Unlocked from start',
        }
    end
    return drawn(frame, classOf(frame, 'wikitable mw-collapsible'), frame.args.caption,
        { 'Name', 'Bonus', 'Cost To Unlock' }, rows, 'jars')
end

-- The collectibles' pictures where the wiki's file is not the name with
-- underscores.
local COLLECTIBLE_FILES = { ['Minceraft Gem'] = 'Minecraft_Gem', ['Tabula Rasastone'] = 'Tabule_Rasastone' }

function p.collectibles(frame)
    -- The page is the collectibles screen's, from the data; the picture is the
    -- wiki's file for the name. A row of the wiki's own before a collectible
    -- (the second page's unlock) is a note on Data:Caverns Notes, `before <Name>`.
    local heads = { 'Name', 'Bonus', 'Page' }
    local rows = {}
    for _, one in ipairs(T.values('Caverns', 'values').jars.collectibles) do
        local name = titled(one.name)
        local file = COLLECTIBLE_FILES[name] or (name:gsub(' ', '_'))
        rows[#rows + 1] = { key = name, cells = { name = picture(file) .. ' ' .. name, bonus = perLevel(one.description, one.bonusPerLevel),
            page = one.page and figure(one.page) or '' } }
    end
    return T.draw(frame, { name = 'collectibles', title = 'name', class = classOf(frame, 'wikitable mw-collapsible'),
        notes = T.notes('Data:Caverns Notes'), caption = frame.args.caption, rows = rows, columns = {
            { id = 'name', head = heads[1] }, { id = 'bonus', head = heads[2] }, { id = 'page', head = heads[3] } } })
end

-- The Bravery sword's damage: a box for each term the player holds, and a table of the damage worked
-- out from them, each formula the bot's from the game's rule (the data page's braverySword) and in words.
function p.braverySword(frame)
    local one = T.values('Caverns', 'values').braverySword[1]
    return T.calculator({ name = 'bravery', inputs = one.inputs, outputs = one.outputs, frame = frame })
end

-- A monument's reward chest level (monument= Bravery, Justice or Wisdom; one per page): a box for
-- each term the roll reads, and the least and the most level worked out, each formula the bot's from
-- the game's rule (the data page's monumentChests) and in words.
function p.monumentChest(frame)
    for _, one in ipairs(T.values('Caverns', 'values').monumentChests) do
        if one.monument == frame.args.monument then
            return T.calculator({ name = 'monument' .. one.monument, inputs = one.inputs, outputs = one.outputs, frame = frame })
        end
    end
    error('no monument chest named ' .. tostring(frame.args.monument))
end

-- The Gambit's bonuses, each with what it gives at the Total Gambit Points typed above the
-- table (the data page's atPoints, the game's rule): "locked" below the points it needs.
function p.gambitBonuses(frame)
    local rows = {}
    for k, one in ipairs(T.rows('Caverns', 'gambit')) do
        local text = T.glyphs(one.growsWithPoints and said(one.description, nil, true) or said(one.description, one.value),
            'Caverns Gambit')
        local at = one.atPoints and T.formulaField({ id = 'gambit' .. k, nan = 'locked', shown = 'locked',
            formula = 'ifless(gambitPoints, ' .. string.format('%.15g', one.points) .. ', NaN, ' .. one.atPoints .. ')' })
        rows[#rows + 1] = { figure(one.points), text, said(one.note), at or '' }
    end
    return T.pageInput({ name = 'gambitPoints', label = 'Total Gambit Points', min = 0 }) ..
        drawn(frame, classOf(frame), frame.args.caption, { 'Points', 'Bonus', 'Note', 'At your points' }, rows,
            'gambitBonuses')
end

function p.bellMethods(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Caverns', 'bellMethods')) do
        rows[#rows + 1] = { ' ' .. said(one.description, nil, true), (METHOD_COSTS[one.index] and METHOD_COSTS[one.index]() or '') }
    end
    return drawn(frame, classOf(frame), frame.args.caption, { 'Method', 'Cost' }, rows, 'bellMethods')
end

-- The wiki's own facts on the Bell, Justice and Gambit tables live on
-- Data:Caverns Notes, one TableNote call per note, read through Module:Notes:
--   TableNote|Bell|<action>        display= replaces the action's text; note= follows it
--   TableNote|JusticeNpc|<npc>     display= replaces the name the game gives
--   TableNote|Justice|<case>       text=, approve=, reject= replace those cells; note= fills Notes
--   TableNote|Gambit|<name>        description=, challenge=: a row of the challenges table
local Notes = require('Module:Notes')
local NOTES_PAGE = 'Data:Caverns Notes'
local NOTE_TEMPLATE = 'TableNote'

local notes_cache
local function notes()
    if notes_cache then return notes_cache end
    local read = Notes.read(NOTES_PAGE, NOTE_TEMPLATE)
    local by, order = {}, {}
    for _, one in ipairs(read.notes) do
        local list = (one.args[1] or ''):lower()
        by[list] = by[list] or {}
        order[list] = order[list] or {}
        local key = one.args[2] or ''
        if by[list][key] == nil then order[list][#order[list] + 1] = key end
        by[list][key] = one.args
    end
    notes_cache = { by = by, order = order, problems = read.problems }
    return notes_cache
end

local function note_for(list, key)
    local by = notes().by[list]
    return by and by[tostring(key)] or nil
end

local function given(note, field)
    return note and note[field] and note[field] ~= '' and note[field] or nil
end

-- Under a table: the notes page's unreadable calls, and every note on one of
-- the table's lists whose key matches nothing drawn.
local function notes_problems(out, lists)
    for _, problem in ipairs(notes().problems) do
        out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ', ' .. problem .. '</span>'
    end
    for list, keys in pairs(lists) do
        local stray = {}
        for key, _ in pairs(notes().by[list] or {}) do
            if not keys[key] then stray[#stray + 1] = key end
        end
        table.sort(stray)
        for _, key in ipairs(stray) do
            out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ': ' .. NOTE_TEMPLATE .. ' ' ..
                list .. ' ' .. mw.text.nowiki(key) .. ' matches nothing drawn</span>'
        end
    end
end

-- What the game says under a Bell action: a ring's bonuses, each a level, and a clean's chance to
-- unlock a new method for each number already unlocked.
local function bellMore(action)
    if action == 0 then
        local lines = {}
        for _, one in ipairs(T.rows('Caverns', 'bellBonuses')) do lines[#lines + 1] = perLevel(one.description, one.value) end
        return #lines > 0 and ('<br><small>' .. table.concat(lines, '<br>') .. '</small>') or ''
    end
    local odds = T.values('Caverns', 'values').bellOdds
    if action == 2 and odds then
        local chances, methods = {}, 0
        for _ in ipairs(T.rows('Caverns', 'bellMethods')) do methods = methods + 1 end
        for owned = 0, methods - 1 do
            chances[#chances + 1] = '{{Chancedisplay|' .. math.min(odds.base / math.max(1, odds.per * owned + 1), odds.most) .. '}}'
        end
        return '<br><small>With 0, 1, 2 … methods unlocked: ' .. table.concat(chances, ', ') .. '</small>'
    end
    return ''
end

-- The Bell's four actions: picture and what each does.
function p.bellActions(frame)
    local rows, keys = {}, {}
    for _, one in ipairs(T.rows('Caverns', 'bellActions')) do
        keys[tostring(one.index)] = true
        local note = note_for('bell', one.index)
        local text = given(note, 'display') or (unscored(one.description) .. bellMore(one.index))
        if given(note, 'note') then text = text .. given(note, 'note') end
        rows[#rows + 1] = { key = one.index, cells = { action = picture('HoleBellAction' .. one.index), text = text } }
    end
    local out = { T.draw(frame, { name = 'bellActions', wide = true, class = classOf(frame), caption = frame.args.caption,
        rows = rows, columns = { { id = 'action', head = 'Action' }, { id = 'text', head = 'Description' } } }) }
    notes_problems(out, { bell = keys })
    return frame:preprocess(table.concat(out, '\n'))
end

-- The Justice monument's currencies, by the letter a case's effects use:
-- the picture and the name the wiki writes. `c`, `h` and `r` are the
-- currencies the game checks before approval (coincheck, popcheck,
-- chestcheck).
local JUSTICE = {
    c = { file = 'Justice_CourtCoins', name = 'Court Coins' },
    h = { file = 'Justice_Popularity', name = 'Popularity' },
    m = { file = 'Justice_MentalHealth', name = 'Mental Health' },
    d = { file = 'Justice Dismissal', name = 'Dismissals' },
    r = { file = 'Monument_Chest', name = 'Chest', size = 24 },
}

-- The page's case box (Module:GameTable's page input), which every amount that
-- grows with the case reads.
local CASE = 'justicecase'

-- How the game counts an amount at a case (JusticeAccept and JusticeReject):
-- one marked to grow is times ceil(case / 5), and The Harbinger's Court Coins
-- on approving are also times 1 + 0.25 * floor((case - 1) / 13). Returns the
-- gadget's formula for the size of the amount, or nil for a fixed one.
local function grows(effect, harbinger)
    local size = math.abs(effect.amount)
    local formula = effect.scaled and (written(size) .. '*ceil(' .. CASE .. '/5)') or nil
    if harbinger then
        formula = 'round(' .. (formula or written(size)) .. '*(1+0.25*floor((' .. CASE .. '-1)/13)))'
    end
    return formula
end

-- An amount's size as the page writes it: the figure at cases 1 to 5, and a
-- field the case box recomputes where it grows.
local function sized(size, formula)
    if formula == nil then return written(size) end
    return '<span class="gtc-field" data-calculator-type="plain" data-calculator-formula="' .. formula .. '">'
        .. written(size) .. '</span>'
end

local GROWS = '{{Tooltip|Grows with the case: times ceil(case ÷ 5). Type a case number above to see it.|×}}'
local HARBINGER = '{{Tooltip|Grows with the case: times ceil(case ÷ 5) × (1 + 0.25 × floor((case − 1) ÷ 13)). '
    .. 'Type a case number above to see it.|×}}'

-- A currency's picture, its name beside it on a wide screen and in its hover.
local function justiceCurrency(code)
    local one = JUSTICE[code] or { name = code }
    if not one.file then return one.name end
    return '[[File:' .. one.file .. '.png|link=|' .. (one.size or 17) .. 'px|' .. one.name .. ']]'
        .. '<span class="cj-word">&nbsp;' .. one.name .. '</span>'
end

-- One verdict's effects, one a line: the amount signed and coloured (a gain
-- green, a loss red), × where it grows with the case, then the currency. A
-- verdict with no effect says Nothing.
local function verdict(effects, harbinger)
    local lines = {}
    for _, one in ipairs(effects) do
        local paid = harbinger and one.currency == 'c'
        local formula = grows(one, paid)
        lines[#lines + 1] = '<span class="' .. (one.amount < 0 and 'cj-loss' or 'cj-gain') .. '">'
            .. (one.amount < 0 and '−' or '+') .. sized(math.abs(one.amount), formula)
            .. (formula and (paid and HARBINGER or GROWS) or '') .. '</span> ' .. justiceCurrency(one.currency)
    end
    -- `#` counts nothing in mw.loadJsonData's tables, so an empty verdict is
    -- told by the lines drawn.
    if #lines == 0 then return '<span class="cj-none">Nothing</span>' end
    return table.concat(lines, '<br>')
end

-- What approving needs held first, from the case's check (the game greys out
-- Approve without it): as much of the currency as approving costs, or a
-- Dismissal left.
local CHECKS = { coincheck = 'c', popcheck = 'h', chestcheck = 'r' }

local function needs(case, harbinger)
    if case.approveCheck == 'dismisscheck' then
        return '<div class="cj-needs">Needs a ' .. justiceCurrency('d') .. ' left</div>'
    end
    local code = CHECKS[case.approveCheck]
    if not code then return '' end
    for _, one in ipairs(case.approve) do
        if one.currency == code then
            return '<div class="cj-needs">Needs ' .. sized(math.abs(one.amount), grows(one, harbinger and code == 'c'))
                .. ' ' .. justiceCurrency(code) .. '</div>'
        end
    end
    return ''
end

-- The amount the game writes for `{` (Court Coins) or `}` (Popularity) in what
-- an NPC says: the larger of approving's and rejecting's.
local function spoken(case, code, harbinger)
    local best, formulas = 0, {}
    for side, effects in pairs({ approve = case.approve, reject = case.reject }) do
        for _, one in ipairs(effects) do
            if one.currency == code then
                best = math.max(best, math.abs(one.amount))
                formulas[#formulas + 1] = grows(one, harbinger and side == 'approve' and code == 'c')
                    or written(math.abs(one.amount))
            end
        end
    end
    if #formulas == 0 then return 'X' end
    local formula = #formulas == 1 and formulas[1] or ('max(' .. table.concat(formulas, ',') .. ')')
    if not formula:find(CASE, 1, true) then return '<b>' .. written(best) .. '</b>' end
    return '<b>' .. sized(best, formula) .. '</b>'
end

local function said(case, harbinger)
    local text = case.text:gsub('{', function () return spoken(case, 'c', harbinger) end)
    return (text:gsub('}', function () return spoken(case, 'h', harbinger) end))
end

-- The Justice rules (the data page's appears, redrawn and changes, and the
-- justiceChanges table) in words. A rule is a list of tests, each an atom:
-- a currency by its letter, a mark by its name, the case drawn, who speaks,
-- the verdict, a chance as the game's expression.
local VERDICTS = { [0] = 'Approve', [1] = 'Reject', [2] = 'Dismiss' }
local SAYS = { ['<'] = 'below', ['>'] = 'above', ['<='] = 'at most', ['>='] = 'at least', ['=='] = 'at',
    ['!='] = 'not at' }

-- A mark's name as words: TimmyRejections is Timmy Rejections.
local function spaced(name)
    return (tostring(name):gsub('(%l)(%u)', '%1 %2'))
end

-- A currency's name alone, for inside an expression.
local function currencyName(code)
    return (JUSTICE[code] or { name = code }).name
end

-- The game's expression in words: currencies and marks named, the verdict's own
-- amount said as such, the arithmetic signs written out, rounding left out.
local function said_expression(expression)
    local e = tostring(expression)
    e = e:gsub('Math%.round%(', '('):gsub('Math%.ceil%(', '('):gsub('Math%.floor%(', 'floor(')
        :gsub('Math%.max%(', 'max('):gsub('Math%.min%(', 'min('):gsub('Math%.abs%(', 'abs(')
    e = e:gsub('approve_(%a)', function(code) return "\0approving's " .. currencyName(code) .. '\0' end)
    e = e:gsub('reject_(%a)', function(code) return "\0rejecting's " .. currencyName(code) .. '\0' end)
    e = e:gsub('%f[%w_]([chmdr])%f[^%w_]', function(code) return '\0' .. currencyName(code) .. '\0' end)
    e = e:gsub('%f[%w_](%u%w+)', function(name) return "\0''" .. spaced(name) .. "''\0" end)
    e = e:gsub('%+%-', ' − '):gsub('%*', ' × '):gsub('/', ' ÷ '):gsub('%+', ' + '):gsub('(%w)%-', '%1 − ')
    e = e:gsub('%f[%w%.]%.(%d)', '0.%1')
    return (e:gsub('%z', ''))
end

local function chance_said(expression)
    local whole = tostring(expression)
    local one_in = whole:match('^1/(%d+)$')
    if one_in then return '1 in ' .. one_in end
    local number = tonumber(whole)
    if number then return T.amount(number * 100) .. '%' end
    return 'a chance of ' .. said_expression(whole)
end

local atom_said

local function atoms_said(atoms, context, joiner)
    local parts = {}
    for _, one in ipairs(atoms or {}) do parts[#parts + 1] = atom_said(one, context) end
    return table.concat(parts, joiner or ', ')
end

-- One test in words. `context` holds the speakers' names and the cases that set each mark.
atom_said = function(atom, context)
    if atom.every then
        if atom.at == 0 then return "on every " .. atom.every .. "th case (The Harbinger's turn)" end
        return 'on the case ' .. atom.at .. ' after every ' .. atom.every .. 'th'
    elseif atom.stat then
        return justiceCurrency(atom.stat) .. ' ' .. (SAYS[atom.op] or atom.op) .. ' ' .. atom.value
    elseif atom.heard then
        return 'after ' .. (SAYS[atom.heard] or atom.heard) .. ' ' .. atom.value .. ' cases'
    elseif atom.mark then
        local setters = context.setBy[atom.mark]
        local from = setters and (' (from case ' .. mw.text.listToText(setters, ', ', ' or ') .. ')')
            or (context.setWhen[atom.mark] and (' (' .. context.setWhen[atom.mark] .. ')')) or ''
        if atom.held ~= nil then
            return (atom.held and 'while ' or 'unless ') .. "''" .. spaced(atom.mark) .. "''" .. from .. ' is held'
        end
        return "''" .. spaced(atom.mark) .. "''" .. from .. ' ' .. (SAYS[atom.op] or atom.op) .. ' ' .. atom.value
    elseif atom.case then
        if atom.plus then
            return (atom.case == '!=' and 'unless it is case ' or 'when it is case ') .. atom.value .. " + ''"
                .. spaced(atom.plus) .. "''"
        end
        return 'case ' .. (SAYS[atom.case] or atom.case) .. ' ' .. atom.value
    elseif atom.npc then
        return 'when ' .. (context.npcs[atom.npc] or ('NPC ' .. atom.npc)) .. ' arrives'
    elseif atom.verdict then
        return 'on ' .. (VERDICTS[atom.verdict] or atom.verdict)
    elseif atom.chance then
        return chance_said(atom.chance)
    elseif atom['not'] then
        return 'not (' .. atoms_said(atom['not'], context, ' and ') .. ')'
    elseif atom.all then
        return atoms_said(atom.all, context, ' and ')
    end
    return mw.text.nowiki(tostring(atom.code or ''))
end

-- One change: what it sets, its new value, and the tests beyond the one it is listed under.
local function change_said(change, context)
    local target = change.stat and justiceCurrency(change.stat) or ("''" .. spaced(change.mark) .. "''")
    local others = {}
    for _, atom in ipairs(change.when or {}) do
        if atom.verdict == nil then others[#others + 1] = atom end
    end
    local when = #others > 0 and (' <small>(' .. atoms_said(others, context) .. ')</small>') or ''
    return target .. ' → ' .. said_expression(change.value) .. when
end

-- The changes a verdict on a case makes beyond its effects, under that verdict's cell.
local function changes_on(case, verdict, context)
    local lines = {}
    for _, change in ipairs(case.changes or {}) do
        local on
        for _, atom in ipairs(change.when or {}) do
            if atom.verdict ~= nil then on = atom.verdict end
        end
        if on == verdict then lines[#lines + 1] = '<div class="cj-rule">' .. change_said(change, context) .. '</div>' end
    end
    return table.concat(lines)
end

-- How the picker brings a case: each pick that can give it, or that it is
-- never drawn at random, or the tests under which a draw of it is drawn again.
local function picked(case, context)
    local lines = {}
    for _, pick in ipairs(case.appears or {}) do
        lines[#lines + 1] = 'Appears ' .. atoms_said(pick.when, context)
    end
    for _, tests in ipairs(case.redrawn or {}) do
        local count = 0
        for _ in ipairs(tests) do count = count + 1 end
        lines[#lines + 1] = count == 0 and 'Never drawn at random' or ('Drawn again ' .. atoms_said(tests, context))
    end
    if #lines == 0 then return '' end
    return '<div class="cj-rule">' .. table.concat(lines, '<br>') .. '</div>'
end

-- The changes no one case makes: a speaker's arrival under a mark, each case's turn.
local function lasting(frame, context)
    local rows = {}
    for _, one in ipairs(T.rows('Caverns', 'justiceChanges')) do
        rows[#rows + 1] = { key = one.at, cells = { when = atoms_said(one.when, context),
            change = change_said({ stat = one.stat, mark = one.mark, value = one.value }, context) } }
    end
    if #rows == 0 then return '' end
    return T.draw(frame, { name = 'justiceChanges', title = false, form = 'table',
        caption = 'What marks and speakers change', class = 'wikitable cj-cases', rows = rows,
        columns = { { id = 'when', head = 'When' }, { id = 'change', head = 'Change' } } })
end

-- Every case the Justice monument can bring, by who brings it, in the game's
-- order: a case box, then GameTable's sections: a picture of each NPC that
-- opens their cases, and each NPC's cases in a section of their own.
function p.justiceCases(frame)
    local groups, order = {}, {}
    for _, case in ipairs(T.rows('Caverns', 'justiceCases')) do
        local key = case.npcIndex
        if groups[key] == nil then
            groups[key] = {}
            order[#order + 1] = key
        end
        table.insert(groups[key], case)
    end
    table.sort(order)
    local context = { npcs = {}, setBy = {}, setWhen = {} }
    for _, npc in ipairs(order) do
        context.npcs[npc] = given(note_for('justicenpc', npc), 'display') or groups[npc][1].npc or ('NPC ' .. npc)
        for _, case in ipairs(groups[npc]) do
            for _, change in ipairs(case.changes or {}) do
                if change.mark then
                    context.setBy[change.mark] = context.setBy[change.mark] or {}
                    table.insert(context.setBy[change.mark], tostring(case.index))
                end
            end
        end
    end
    -- A mark no case sets is set on a speaker's arrival or a verdict on them: said by those tests.
    for _, one in ipairs(T.rows('Caverns', 'justiceChanges')) do
        if one.mark and not context.setBy[one.mark] and not context.setWhen[one.mark] then
            local tests = {}
            for _, atom in ipairs(one.when) do
                if atom.npc or atom.verdict then tests[#tests + 1] = atom end
            end
            if #tests > 0 then context.setWhen[one.mark] = atoms_said(tests, context) end
        end
    end
    local sections, case_keys, npc_keys = {}, {}, {}
    for _, npc in ipairs(order) do
        local cases = groups[npc]
        npc_keys[tostring(npc)] = true
        local name = given(note_for('justicenpc', npc), 'display') or cases[1].npc or ('NPC ' .. npc)
        local anchor = 'Justice_NPC_' .. npc
        local count = #cases .. (#cases == 1 and ' case' or ' cases')
        local harbinger = cases[1].npc == 'The Harbinger'
        -- Cases the NPC brings with the same words are one set: the game holds
        -- each as a case of its own, with its own outcome. A set is drawn
        -- together where its first case falls, its words once, then a line
        -- per case marked OR, with no divider inside the set.
        local sets, setOf = {}, {}
        for _, case in ipairs(cases) do
            local words = mw.text.trim(case.text):gsub('%s+', ' '):lower()
            if setOf[words] == nil then
                setOf[words] = {}
                sets[#sets + 1] = setOf[words]
            end
            table.insert(setOf[words], case)
        end
        local rows = {}
        for _, set in ipairs(sets) do
            for at, case in ipairs(set) do
                case_keys[tostring(case.index)] = true
                local note = note_for('justice', case.index)
                -- An editors' note sits under what the NPC says, so a phone keeps
                -- three columns; what approving needs is the game's, under any
                -- editors' wording of the cell.
                local remark = given(note, 'note')
                local text
                if at == 1 then
                    text = (given(note, 'text') or said(case, harbinger))
                        .. (#set > 1 and ('<div class="cj-set">One of ' .. #set .. ' outcomes</div>') or '')
                else
                    text = '<span class="cj-or">OR</span>'
                end
                -- A case costing coins that checks none can be approved without them.
                local free = case.approveCheck == 'no' and (function ()
                    for _, one in ipairs(case.approve) do
                        if one.currency == 'c' and one.amount < 0 then
                            return '<div class="cj-needs">Can be approved without the ' .. justiceCurrency('c') .. '</div>'
                        end
                    end
                    return ''
                end)() or ''
                local dismissed = changes_on(case, 2, context)
                rows[#rows + 1] = { key = case.index, line = at < #set and 'class="cj-in-set"' or nil, cells = {
                    text = text .. picked(case, context)
                        .. (dismissed ~= '' and ('<div class="cj-rule">On Dismiss:</div>' .. dismissed) or '')
                        .. (remark and ('<div class="cj-note">' .. remark .. '</div>') or ''),
                    approve = (given(note, 'approve') or verdict(case.approve, harbinger)) .. needs(case, harbinger)
                        .. free .. changes_on(case, 0, context),
                    reject = (given(note, 'reject') or verdict(case.reject, false)) .. changes_on(case, 1, context) } }
            end
        end
        local columns = { { id = 'text', head = 'Case', role = 'long' },
            { id = 'approve', head = '[[File:justice_Act0.png|link=|130px|Approve]]' },
            { id = 'reject', head = '[[File:justice_Act1.png|link=|130px|Reject]]' } }
        sections[#sections + 1] = { id = anchor, name = name, image = 'Justice npc' .. npc .. '.png', count = count,
            body = T.draw(frame, { name = 'justiceCases', title = false, form = 'table', caption = false,
                class = 'wikitable cj-cases', rows = rows, columns = columns }) }
    end
    local out = { frame:extensionTag('templatestyles', '', { src = STYLES }),
        frame.args.caption and ("'''" .. frame.args.caption .. "'''") or nil }
    -- The case box in a panel saying what it does: a reader meets it before
    -- the amounts it changes.
    out[#out + 1] = '<div class="cj-calc"><div class="cj-calc-title">Case calculator</div>'
        .. '<div>Type the number of the case you are on. Every amount marked × below, and the coins '
        .. 'and popularity the NPCs ask for, change to what they are at that case.</div>'
        .. T.pageInput({ name = CASE, label = 'Case #', min = 1 })
        .. '<div class="cj-calc-hint">Until a case is typed, the amounts are those of cases 1 to 5. '
        .. 'They grow every 5 cases, and The Harbinger\'s Court Coins also every 13.</div></div>'
    out[#out + 1] = T.sections(frame, { groups = sections, stack = true })
    out[#out + 1] = lasting(frame, context)
    notes_problems(out, { justice = case_keys, justicenpc = npc_keys })
    return frame:preprocess(table.concat(out, '\n'))
end

-- The Gambit cavern's challenges. The game writes none of this table; every
-- row is the editors', from Data:Caverns Notes, in the order they list them.
function p.gambitChallenges(frame)
    local rows, keys = {}, {}
    for _, name in ipairs(notes().order.gambit or {}) do
        keys[name] = true
        local note = note_for('gambit', name)
        rows[#rows + 1] = { key = name, cells = { name = name, description = given(note, 'description') or '',
            challenge = given(note, 'challenge') or '' } }
    end
    local out = { T.draw(frame, { name = 'gambitChallenges', title = 'name', class = classOf(frame),
        caption = frame.args.caption, rows = rows, columns = { { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description' }, { id = 'challenge', head = 'Challenge' } } }) }
    notes_problems(out, { gambit = keys })
    return frame:preprocess(table.concat(out, '\n'))
end

return p