-- Draws a list of bonuses: by stat, by name, or both.
--
--   {{BonusModifiers|stat=Mining Efficiency, Mining Power}}
--   {{BonusModifiers|title=Percentage AGI|stat=AGI|part=percent}}
--   {{BonusModifiers|title=Laboratory|stat=Drop Rate|system=Laboratory, Lab Chips, Lab Jewels}}
--   {{BonusModifiers|title=Glimbo Bonuses|bonuses=Glimbo Insider Trading Secrets, Glimbo Coupon}}
--
-- p.bonus draws one bonus's text with a level box, for the bonus's own page
-- (a shrine's infobox):
--   {{#invoke:Bonuses|bonus|name=Woodular Shrine}}
--
-- THE ROWS ARE THE GAME'S. Module:Bonuses/data.json holds every bonus the
-- game's stat formulas read, under the name a list calls it by: the system it
-- belongs to, the page that system is on, the game's own text and, where the
-- game has one, the curve its number grows by. A stat's list is every bonus its
-- formula reads. IdleonWikiBot rewrites the data every update; nothing typed
-- there survives.
--
-- WHAT THE GAME DOES NOT SAY is a TableNote. On Data:Bonus Notes, under the
-- table `all`, it applies to the bonus in every list:
--       {{TableNote|all|Big Pick|name={{TalentIcon|Big Pick|Warrior|y}}}}
-- On the page's notes page (Data:<page> Notes, or the page `notes=` names),
-- keyed by the list's title, it applies to that list and stands over `all`:
--   * a note on a row the list has changes that row's cells:
--       {{TableNote|Mining Power & Efficiency|Viking Cap|text=10% Mining Efficiency (Warriors only)}}
--   * a note naming a bonus the list does not have adds it, at the end:
--       {{TableNote|Mining Power & Efficiency|Big Pick|name={{TalentIcon|Big Pick|Warrior|y}}|system=[[Warrior#Big Pick|Warrior Talent]]|text=A single hit with multiplied Mining Efficiency (Active)}}
--   The cells are name, system and text, and note: a remark in a Notes column,
--   which the list draws only where one of its rows has one.
--   picture=<file> draws that file beside the row's name, for a bonus whose
--   picture no rule finds; a list's own note stands over one under `all`:
--       {{TableNote|all|Anotha One|picture=Schematic102.png}}
--
-- A name `bonuses=` gives that the data does not hold is drawn as an error row
-- naming it, never dropped: a list that quietly lost a row reads as complete.

local T = require('Module:GameTable')
local Notes = require('Module:Notes')
local PerLevel = require('Module:PerLevel')

local p = {}

local DATA = 'Module:Bonuses/data.json'
local SHARED = 'Data:Bonus Notes'
-- A notes page may have a second one for the rows that are no bonus to the stat
-- (a slot, an automation, an active skill, an unlock), keyed like the first:
-- the rows are drawn after the list, in a section of their own.
local MECHANICS = 'Mechanics, not bonuses to this stat'
local MECHANICS_PAGE = { ['Data:Skilling Bonus Notes'] = 'Data:Skilling Mechanics Notes' }

local function split(list)
    local out = {}
    for one in mw.text.gsplit(list or '', ',', true) do
        one = mw.text.trim(one)
        if one ~= '' then out[#out + 1] = one end
    end
    return out
end

-- The notes Data:Bonus Notes writes for every list (table `all`), by bonus.
local shared
-- The pictures the list being drawn sets on its own notes page, by bonus.
local listPictures = {}
-- How each bonus of the list being drawn stacks in its stat, by bonus: the
-- stat's `stacks`, one code per bonus in the order of its `bonuses`.
local listStacks = {}
-- A hand-listed bonus the list's stat does not hold itself but one of the stats it includes does:
-- that stat's code for it and the stat's name, by bonus. It is drawn as a chip saying where it adds.
local listVia = {}

-- What each stacking code says, for its tooltip. A number after `%` or `x` is
-- the group the bonus is summed in; a leading `/` is a factor that divides.
local STACKS = {
    ['+'] = 'Adds to the stat',
    ['%'] = 'Multiplies the stat by its own percentage',
    ['x'] = 'Multiplies the stat',
    cap = 'Caps the stat',
    floor = 'Sets a minimum for the stat',
    pow = 'Raises the stat to a power',
    gate = 'Turns part of the stat on or off',
    ['?'] = "Not read from the game's formula yet",
}

-- A group's chip colour, by its letter: the same colour marks the bonuses
-- added together before they multiply.
-- A group's colour is a class, gt-chip-1 to gt-chip-6 (Template:GameTable/styles.css):
-- written on every row, an inline style made a skill page's lists a third longer.
local GROUP_COLOURS = 6
local function groupClass(letter)
    return 'gt-chip gt-chip-' .. ((letter:byte() - 64 - 1) % GROUP_COLOURS + 1)
end

-- A group's mark: % or × and its letter in this list (%A, ×B).
local function groupMark(kind, letter)
    return (kind == '%' and '%' or '×') .. letter
end

-- A group's mark as a coloured chip, without a tooltip (the line above a list).
local function groupChip(kind, letter)
    return '<span class="' .. groupClass(letter) .. '">' .. groupMark(kind, letter) .. '</span>'
end

-- One code as a chip with its tooltip. `letters` holds each group's letter in
-- this list (`%2` = A).
local function chip(code, letters)
    local divides = code:sub(1, 1) == '/'
    local bare = divides and code:sub(2) or code
    local kind = bare:match('^([%%x])%d+$')
    if kind then
        local letter = letters[bare] or '?'
        local mark = groupMark(kind, letter)
        local said = 'Added together with the other ' .. mark .. ' bonuses, then ' ..
            (divides and 'divides' or 'multiplies') .. ' the stat' .. (kind == '%' and ' as one percentage' or '')
        return '<abbr title="' .. said .. '" class="gt-help ' .. groupClass(letter) .. '">' ..
            (divides and '÷' or '') .. mark .. '</abbr>'
    end
    local said = (STACKS[bare] or bare) .. (divides and ', but divides instead' or '')
    local shown = (divides and '÷' or '') .. (bare == 'x' and '×' or bare)
    return '<abbr title="' .. said .. '" class="gt-help">' .. shown .. '</abbr>'
end
-- A notes page read once per page render: Module:Notes parses the page on
-- every call, and a skill's tabs draw dozens of lists from one page.
local readNotes
do
    local held = {}
    readNotes = function(title, template)
        local key = title .. '|' .. template
        if held[key] == nil then held[key] = Notes.read(title, template) end
        return held[key]
    end
end

local function sharedNotes()
    if shared then return shared end
    shared = {}
    for _, one in ipairs(readNotes(SHARED, 'TableNote').notes) do
        if mw.text.trim(one.args[1] or '') == 'all' then
            shared[mw.text.trim(one.args[2] or '')] = one.args
        end
    end
    return shared
end

local function link(page, words)
    if not page or page == '' then return words end
    return '[[' .. page .. '|' .. words .. ']]'
end

-- A vial as the game draws one: the bottle, the vial's item 22 of the bottle's
-- 120 pixels lower and centred in its round body, and the glass over both,
-- scaled to a list's 32px picture.
local VIAL = { width = 32, height = 37, item = 22, drop = 7, inset = 3 }

local function vialPicture(item)
    local layer = '<span style="position:absolute;left:%dpx;top:%dpx">[[File:%s|%dpx|link=]]</span>'
    return string.format('<span style="position:relative;display:inline-block;width:%dpx;height:%dpx;' ..
        'vertical-align:middle">', VIAL.width, VIAL.height) ..
        string.format(layer, 0, 0, mw.loadJsonData(DATA).vial.bottle, VIAL.width) ..
        string.format(layer, VIAL.inset, VIAL.drop, item .. '.png', VIAL.item) ..
        string.format(layer, 0, 0, mw.loadJsonData(DATA).vial.overlay, VIAL.width) .. '</span>'
end

-- The name cell: the wiki's own picture where the system has one. An item is
-- drawn as {{ItemDisplay}} draws it, picture and link, without its hover card:
-- a list of a hundred items spent most of its page's time building cards.
local function nameCell(name, bonus)
    local shown = bonus.item or name
    if bonus.icon == 'item' then return '[[File:' .. shown .. '.png|36px|link=' .. shown .. ']] [[' .. shown .. ']]' end
    if bonus.vial then return vialPicture(bonus.vial) .. ' ' .. shown end
    if bonus.picture then return '[[File:' .. bonus.picture .. '|32px|link=]] ' .. shown end
    return shown
end

-- Hover text of the wiki's words.
local WIKI_WORDING = "Wiki's words, not the game's"

local function textCell(bonus)
    if not bonus.text or bonus.text == '' then return '&mdash;' end
    local fill = {}
    -- The game fills `{` with the bonus and `}` with one plus it over 100.
    if bonus.curve then
        fill['{'] = PerLevel.text(bonus.curve)
        fill['}'] = PerLevel.text(bonus.curve, 'multi')
    end
    -- A row that grows by tier reads every tier's amount, as Module:Alchemy writes a sigil's.
    if bonus.tiers then
        local each = {}
        for at, one in ipairs(bonus.tiers) do each[at] = T.amount(one) end
        fill['{'] = '(' .. table.concat(each, '/') .. ')'
    end
    -- What `{` reads where it is not a fill (a gemstone's `+`).
    if bonus.brace then fill['{'] = bonus.brace end
    -- A row with a second curve of its own fills `}` from it (a talent's second scaling).
    if bonus.secondCurve then fill['}'] = PerLevel.text(bonus.secondCurve) end
    -- A fixed amount: `{` is the number, `}` one plus it over 100 (or the number
    -- as it is, where the system writes it so).
    if bonus.fixed and not bonus.curve then
        fill['{'] = T.amount(bonus.fixed)
        fill['}'] = T.amount(bonus.fixedRaw and bonus.fixed or (1 + bonus.fixed / 100))
    end
    -- `$` is what the system's screen computes from the level, where it does.
    if bonus.dollarCurve then fill['$'] = PerLevel.text(bonus.dollarCurve) end
    -- A curve for each mark, where the row has one of its own for each (a Lamp wish).
    for mark, curve in pairs(bonus.marks or {}) do fill[mark] = PerLevel.text(curve) end
    local text = T.withoutTotals(bonus.text)
    -- `[` is a golden food's amount, which T.text does not take as a mark.
    if bonus.amount then text = text:gsub('%[', function() return T.amount(bonus.amount) end) end
    -- The wiki's own words (`wording`).
    if bonus.wording == 'bot' then
        return '<abbr class="gt-help" title="' .. WIKI_WORDING .. '">' .. "''" .. T.text(text, fill) .. "''</abbr>"
    end
    return T.text(text, fill)
end

local function row(name, data)
    local bonus = data.bonuses[name]
    if not bonus then
        return { key = name, cells = { name = name, system = '',
            text = '<span class="error">No bonus called ' .. mw.text.nowiki(name) ..
                ' in ' .. DATA .. '</span>' } }
    end
    local cells = {
        name = nameCell(name, bonus),
        system = link(bonus.page, bonus.system),
        text = textCell(bonus),
    }
    if listStacks[name] then
        local chips = {}
        for code in listStacks[name]:gmatch('%S+') do chips[#chips + 1] = chip(code, listStacks['\0letters'] or {}) end
        cells.stack = table.concat(chips, ' ') ..
            (bonus.growth and ('<br><small>' .. bonus.growth .. '</small>') or '')
    end
    if not listStacks[name] and listVia[name] then
        -- Its groups are the other stat's, not this list's: a group code is written without its letter.
        local chips = {}
        for code in listVia[name].code:gmatch('%S+') do
            local bare = code:gsub('^/', '')
            local kind = bare:match('^([%%x])%d+$')
            local shown = (code:sub(1, 1) == '/' and '÷' or '') .. (kind and (kind == '%' and '%' or '×') or (bare == 'x' and '×' or bare))
            local said = 'In ' .. listVia[name].stat .. ': ' .. (STACKS[kind or bare] or bare)
            chips[#chips + 1] = '<abbr title="' .. said .. '" style="cursor:help;white-space:nowrap">' .. shown .. '</abbr>'
        end
        cells.stack = table.concat(chips, ' ') .. '<br><small>in ' .. listVia[name].stat .. '</small>'
    end
    local note = sharedNotes()[name]
    local picture = listPictures[name] or (note and note.picture)
    if picture and mw.text.trim(picture) ~= '' then
        cells.name = '[[File:' .. mw.text.trim(picture) .. '|32px|link=]] ' .. (bonus.item or name)
    end
    if note then
        for _, column in ipairs({ 'name', 'system', 'text' }) do
            if note[column] and note[column] ~= '' then cells[column] = note[column] end
        end
    end
    return { key = name, cells = cells }
end

-- The rows the notes page adds: a TableNote for this list naming a bonus the
-- list does not have. Its cells come from the note itself.
local function added(page, title, seen)
    local out = {}
    for _, one in ipairs(readNotes(page, 'TableNote').notes) do
        local key = mw.text.trim(one.args[2] or '')
        if mw.text.trim(one.args[1] or '') == title and key ~= '' and not seen[key] then
            seen[key] = true
            local picture = mw.text.trim(one.args.picture or '')
            out[#out + 1] = { key = key, cells = { name = picture ~= '' and
                ('[[File:' .. picture .. '|32px|link=]] ' .. key) or key, system = '', text = '' } }
        end
    end
    -- The second page's rows say all they say themselves: name, category and text.
    local second = MECHANICS_PAGE[page]
    if second then
        for _, one in ipairs(readNotes(second, 'TableNote').notes) do
            local key = mw.text.trim(one.args[2] or '')
            if mw.text.trim(one.args[1] or '') == title and key ~= '' and not seen[key] then
                seen[key] = true
                out[#out + 1] = { key = key, family = MECHANICS, cells = { name = one.args.name or key,
                    system = one.args.system or '', text = one.args.text or '' } }
            end
        end
    end
    return out
end

--- Names joined as a sentence says them: "a", "a and b", "a, b and c".
local function spoken(list)
    if #list <= 1 then return list[1] or '' end
    return table.concat(list, ', ', 1, #list - 1) .. ' and ' .. list[#list]
end

-- The families a list is grouped in, in this order, with the picture on each
-- family's heading row.
local FAMILIES = { 'Equipment', 'Cards', 'Talents', 'World 1', 'World 2', 'World 3', 'World 4', 'World 5',
    'World 6', 'World 7', 'Account' }
local NOTED = 'Not yet read from the game'
local ICONS = { Equipment = 'Copper Helmet', Cards = 'Newbie Card Pack', Talents = 'Beginner Talent Book',
    Account = 'Account Wide icon', [NOTED] = 'WikiIcon', [MECHANICS] = 'WikiIcon' }
-- The world icons are the game's pixels enlarged by whole pixels: drawn at their own size, they stay sharp.
local NATIVE = {}
for n = 1, 7 do
    ICONS['World ' .. n] = 'World ' .. n .. ' Text Icon'
    NATIVE['World ' .. n] = true
end

--- The columns with fixed widths: a family opening or closing leaves the table
--- as wide as it was.
local function fixedWidths(columns)
    local widths = { name = '28%', system = '16%', stack = '10%', note = '20%' }
    local out = {}
    for i, column in ipairs(columns) do
        local width = widths[column.id]
        out[i] = { id = column.id, head = width and ('style="width:' .. width .. '" | ' .. column.head)
            or column.head }
    end
    return out
end

--- A bonus's row, saying which monsters it counts against where the formula
--- reads it for some only.
local function aimedRow(name, data, aimed, aim)
    local one = row(name, data)
    if aimed and aimed[name] then
        one.cells.text = (one.cells.text or '') .. " ''(" .. (aim or 'only against') .. ' ' .. aimed[name] .. ")''"
    end
    return one
end

--- Rows in sections, each section closed under a heading row that opens it. A
--- row is `mw-collapsible mw-collapsed` with an id of its own, and the heading
--- carries an `mw-customtoggle-` class for each of its rows, so one click opens
--- or closes that section alone. The rows stay rows of the table (their
--- attributes on `line`), so the table applies the notes and gives a row with a
--- per-level amount its level box. `sections` are { label, icon, rows }.
local function sectionRows(sections, title, width)
    local slug = mw.uri.anchorEncode(title):gsub('[^%w_%-]', '')
    local out = {}
    for at, section in ipairs(sections) do
        local toggles = {}
        for n, one in ipairs(section.rows) do
            local id = slug .. '-' .. at .. '-' .. n
            toggles[#toggles + 1] = 'mw-customtoggle-' .. id
            one.line = ' class="mw-collapsible mw-collapsed" id="mw-customcollapsible-' .. id .. '"'
        end
        local icon = section.icon and
            ('[[File:' .. section.icon .. '.png|' .. (NATIVE[section.label] and '' or '24px|') .. 'link=]] ') or ''
        out[#out + 1] = { raw = '|- class="' .. table.concat(toggles, ' ') .. '" style="cursor:pointer"\n' ..
            '| colspan="' .. width .. '" style="background-color:var(--base-1);font-weight:bold;' ..
            'text-align:left;padding:4px 10px" | ' .. icon .. section.label ..
            ' <small style="font-weight:normal">(' .. #section.rows .. ') &#9662;</small>' }
        for _, one in ipairs(section.rows) do out[#out + 1] = one end
    end
    return out
end

--- The rows in families, in the families' order; rows the notes add come last,
--- as their own family.
local function familyRows(names, data, extra, title, width, aimed, aim)
    local rank = {}
    for i, one in ipairs(FAMILIES) do rank[one] = i end
    local order, byFamily = {}, {}
    for _, name in ipairs(names) do
        local family = (data.bonuses[name] or {}).family or 'Other'
        if not byFamily[family] then byFamily[family] = {}; order[#order + 1] = family end
        table.insert(byFamily[family], aimedRow(name, data, aimed, aim))
    end
    table.sort(order, function(a, b) return (rank[a] or 99) < (rank[b] or 99) end)
    for _, one in ipairs(extra) do
        local family = one.family or NOTED
        if not byFamily[family] then byFamily[family] = {}; order[#order + 1] = family end
        table.insert(byFamily[family], one)
    end
    local sections = {}
    for _, family in ipairs(order) do
        sections[#sections + 1] = { label = family, icon = ICONS[family], rows = byFamily[family] }
    end
    return sectionRows(sections, title, width)
end

--- The list. Arguments: `bonuses` (names, comma-separated), `stat` (stat names,
--- comma-separated), `part` (`flat` or `percent`), `system` and `except` (systems
--- to keep, or to leave out; comma-separated), `title`, `style` (`cards` draws cards; a table in closed
--- families otherwise), `notes` (a notes page other than the article's own). A place where the
--- formula counts other bonuses (a dungeon, a cavern, a world) is a list of its own below.
function p.list(frame)
    local args = frame:getParent().args
    if not args.bonuses and not args.stat then args = frame.args end
    local data = mw.loadJsonData(DATA)
    local names, seen, also = {}, {}, {}
    local function add(name)
        if not seen[name] then
            seen[name] = true
            names[#names + 1] = name
        end
    end
    local errors = {}
    -- `part`: `flat` or `percent`, the half of a stat its formula adds or
    -- multiplies by a percentage. `system`: only the bonuses of these systems
    -- (comma-separated, as the Category cell writes them).
    local part = args.part
    if part == '' then part = nil end
    local systems, except
    if args.system and args.system ~= '' then
        systems = {}
        for _, one in ipairs(split(args.system)) do systems[one] = true end
    end
    if args.except and args.except ~= '' then
        except = {}
        for _, one in ipairs(split(args.except)) do except[one] = true end
    end
    local function wanted(name, listed)
        local bonus = data.bonuses[name]
        if systems and (not bonus or not systems[bonus.system]) then return false end
        if except and bonus and except[bonus.system] then return false end
        if not part then return true end
        local isPercent = false
        for _, one in ipairs(listed.percent or {}) do
            if one == name then isPercent = true break end
        end
        return (part == 'percent') == isPercent
    end
    for _, stat in ipairs(split(args.stat)) do
        local listed = data.stats[stat]
        if listed then
            for _, name in ipairs(listed.bonuses) do
                if wanted(name, listed) then add(name) end
            end
            for _, other in ipairs(listed.includes) do also[#also + 1] = other end
        else
            errors[#errors + 1] = '<span class="error">No stat called ' .. mw.text.nowiki(stat) ..
                ' in ' .. DATA .. '</span>'
        end
    end
    for _, name in ipairs(split(args.bonuses)) do add(name) end
    local title = args.title
    if not title or title == '' then title = args.stat or '' end
    local page = args.notes
    if not page or page == '' then
        page = 'Data:' .. mw.title.getCurrentTitle().rootText .. ' Notes'
    end
    local reader = T.notes(page)
    -- How the stat's bonuses stack, and the size of each group.
    listStacks = {}
    local sizes = {}
    for _, stat in ipairs(split(args.stat)) do
        local listed = data.stats[stat]
        if listed and listed.stacks then
            for at, name in ipairs(listed.bonuses) do
                local code = listed.stacks[at]
                if code and not listStacks[name] then
                    listStacks[name] = code
                    for one in code:gmatch('%S+') do
                        local group = one:gsub('^/', ''):match('^[%%x]%d+$')
                        if group then sizes[group] = (sizes[group] or 0) + 1 end
                    end
                end
            end
        end
    end
    if next(listStacks) then
        -- Each group's letter in this list, in the formula's order: %2 = A.
        local order = {}
        for group in pairs(sizes) do order[#order + 1] = group end
        table.sort(order, function(x, y)
            if x:sub(1, 1) ~= y:sub(1, 1) then return x:sub(1, 1) < y:sub(1, 1) end
            return tonumber(x:sub(2)) < tonumber(y:sub(2))
        end)
        local letters = {}
        for at, group in ipairs(order) do letters[group] = string.char(64 + at) end
        listStacks['\0sizes'], listStacks['\0order'], listStacks['\0letters'] = sizes, order, letters
    end
    -- A bonus held by a stat this one includes (Broken Time in Town Skill Production, which multiplies
    -- the anvil's speed) keeps that stat's code, with the stat named.
    listVia = {}
    for _, stat in ipairs(split(args.stat)) do
        -- Breadth first through the stats it includes, the nearest holder naming a bonus.
        local queue, seen = { stat }, { [stat] = true }
        local at = 1
        while queue[at] do
            for _, other in ipairs((data.stats[queue[at]] or {}).includes or {}) do
                if not seen[other] then
                    seen[other] = true
                    queue[#queue + 1] = other
                    local held = data.stats[other]
                    if held and held.stacks then
                        for place, name in ipairs(held.bonuses) do
                            if held.stacks[place] and not listStacks[name] and not listVia[name] then
                                listVia[name] = { code = held.stacks[place], stat = other }
                            end
                        end
                    end
                end
            end
            at = at + 1
        end
    end
    -- A typed-in bonus still without a code is one the game adds in other stats than the list's
    -- (Equinox Ring's % All Stats is a term of STR, AGI, WIS and LUK, not of the % All Stats total):
    -- it keeps the code those stats give it, with them named. Stats giving it different codes are
    -- named by the code most of them give.
    local typed = {}
    for _, name in ipairs(split(args.bonuses)) do
        if not listStacks[name] and not listVia[name] then typed[name] = {} end
    end
    if next(typed) then
        for stat, held in pairs(data.stats) do
            if held.stacks then
                for place, name in ipairs(held.bonuses) do
                    if typed[name] and held.stacks[place] then
                        local byCode = typed[name][held.stacks[place]] or {}
                        byCode[#byCode + 1] = stat
                        typed[name][held.stacks[place]] = byCode
                    end
                end
            end
        end
        for name, codes in pairs(typed) do
            local best, holders = nil, nil
            for code, stats in pairs(codes) do
                if not holders or #stats > #holders or (#stats == #holders and code < best) then
                    best, holders = code, stats
                end
            end
            if holders then
                table.sort(holders)
                listVia[name] = { code = best, stat = mw.text.listToText(holders, ', ', ' and ') }
            end
        end
    end
    listPictures = {}
    for _, one in ipairs(readNotes(page, 'TableNote').notes) do
        if mw.text.trim(one.args[1] or '') == title and mw.text.trim(one.args.picture or '') ~= '' then
            listPictures[mw.text.trim(one.args[2] or '')] = one.args.picture
        end
    end
    -- One list: cards where `style=cards`, otherwise a table in families. A
    -- Notes column only where a note on that list says something there.
    -- The bonuses some of these stats read for a hit on some monsters only, and
    -- the monsters a whole list (a view) counts against.
    local aimed, only, aim = {}, nil, nil
    for _, stat in ipairs(split(args.stat)) do
        for name, words in pairs((data.stats[stat] or {}).targets or {}) do aimed[name] = words end
        only = only or (data.stats[stat] or {}).only
        aim = aim or (data.stats[stat] or {}).aim
    end
    local function draw(name, listed, shown, sections)
        local columns = { { id = 'name', head = 'Name' }, { id = 'system', head = 'Category' },
            { id = 'text', head = 'Description' } }
        if next(listStacks) or next(listVia) then columns[#columns + 1] = { id = 'stack', head = 'Stacks' } end
        for _, one in ipairs(readNotes(page, 'TableNote').notes) do
            if mw.text.trim(one.args[1] or '') == name and (one.args.note or '') ~= '' then
                columns[#columns + 1] = { id = 'note', head = 'Notes' }
                break
            end
        end
        if args.style == 'cards' then
            local rows = {}
            for _, one in ipairs(listed) do rows[#rows + 1] = aimedRow(one, data, aimed, aim) end
            for _, one in ipairs(added(page, name, shown)) do rows[#rows + 1] = one end
            return T.draw(frame, { name = name, caption = name, form = 'upgrade', notes = reader,
                class = 'wikitable mw-collapsible', columns = columns, rows = rows })
        end
        local rows
        if sections then
            rows = sectionRows(sections, name, #columns)
        else
            rows = familyRows(listed, data, added(page, name, shown), name, #columns, aimed, aim)
        end
        return T.draw(frame, { name = name, caption = name, form = 'table', class = 'wikitable mw-collapsible',
            style = 'width:100%;table-layout:fixed', columns = fixedWidths(columns), notes = reader,
            rows = rows })
    end
    -- The places the formula counts other bonuses in (a dungeon, a cavern, a
    -- world), each drawn as its own list below the main one.
    local places, placeOrder = {}, {}
    for _, stat in ipairs(split(args.stat)) do
        for _, place in ipairs((data.stats[stat] or {}).places or {}) do
            local held = places[place.id]
            if not held then
                held = { label = place.label, stat = stat, replaces = place.replaces, fixed = place.fixed,
                    kind = place.kind, icon = place.icon, names = {}, seen = {}, includes = {} }
                places[place.id] = held
                placeOrder[#placeOrder + 1] = place.id
            end
            for _, name in ipairs(place.bonuses) do
                if wanted(name, place) and not held.seen[name] then
                    held.seen[name] = true
                    held.names[#held.names + 1] = name
                end
            end
            for _, other in ipairs(place.includes or {}) do held.includes[#held.includes + 1] = other end
        end
    end
    local outside = {}
    for _, id in ipairs(placeOrder) do
        if places[id].replaces then outside[#outside + 1] = places[id].label end
    end
    local out, heads = {}, {}
    -- A list with no rows is not drawn: a heading over nothing reads as a
    -- table that failed. What raises it through other stats is still said.
    -- `added` marks what it finds as seen, so it is asked on a copy.
    local probe = {}
    for key, value in pairs(seen) do probe[key] = value end
    local drawn = #names > 0 or #added(page, title, probe) > 0
    if only then heads[#heads + 1] = 'These count only against ' .. only .. '.' end
    if #outside > 0 then
        heads[#heads + 1] = 'These count everywhere except ' .. spoken(outside) .. '; what counts there is below.'
    end
    if drawn and next(listStacks) then
        -- How the list's bonuses combine, in words: the added ones, each group
        -- added up, then each bonus that multiplies on its own.
        local count, divides = {}, 0
        for name, code in pairs(listStacks) do
            if name:sub(1, 1) ~= '\0' then
                for one in code:gmatch('%S+') do
                    if one:sub(1, 1) == '/' then divides = divides + 1 end
                    local bare = one:gsub('^/', '')
                    if not bare:match('^[%%x]%d+$') then count[bare] = (count[bare] or 0) + 1 end
                end
            end
        end
        local parts = {}
        if count['+'] then parts[#parts + 1] = '(all + added up)' end
        for _, group in ipairs(listStacks['\0order'] or {}) do
            local kind = group:sub(1, 1)
            parts[#parts + 1] = '(all ' .. groupChip(kind, listStacks['\0letters'][group]) .. ' added up)'
        end
        if count['%'] then parts[#parts + 1] = 'each %' end
        if count['x'] then parts[#parts + 1] = 'each ×' end
        local extra = {}
        for _, one in ipairs({ 'cap', 'floor', 'pow', 'gate' }) do if count[one] then extra[#extra + 1] = one end end
        if #parts > 0 then
            heads[#heads + 1] = 'How these combine: ' .. table.concat(parts, ' × ') .. '.' ..
                (#extra > 0 and (' Then ' .. table.concat(extra, ', ') .. ' as their tips say.') or '') ..
                (divides > 0 and ' A ÷ bonus divides instead of multiplying.' or '')
        end
    end
    if drawn and #heads > 0 then out[#out + 1] = "<p><small>''" .. table.concat(heads, ' ') .. "''</small></p>" end
    if drawn then out[#out + 1] = draw(title, names, seen) end
    if #also > 0 then
        out[#out + 1] = '<p><small>' .. (drawn and 'Also raised' or (mw.text.nowiki(title) .. ' is raised')) ..
            ' by everything that raises: ' .. table.concat(also, ', ') .. '.</small></p>'
    end
    -- A place that replaces the stat is a list of its own, opened by what it
    -- says; the places that add share one list, a section each.
    local adding, worlds = {}, true
    for _, id in ipairs(placeOrder) do
        local place = places[id]
        if not place.replaces then
            if #place.names > 0 then adding[#adding + 1] = place end
            if place.kind ~= 'maps' then worlds = false end
        else
            local name = title .. ' in ' .. place.label
            local said
            if place.fixed then
                said = 'In ' .. place.label .. ', ' .. place.stat .. ' is ' .. T.amount(place.fixed) ..
                    '; the bonuses above do not apply there.'
            elseif #place.names > 0 or #place.includes > 0 then
                said = 'In ' .. place.label .. ', ' .. place.stat ..
                    ' comes only from these; the bonuses above do not apply there.'
            else
                said = 'In ' .. place.label .. ', ' .. place.stat ..
                    ' is set by the game alone; the bonuses above do not apply there.'
            end
            out[#out + 1] = "\n<p>''" .. said .. "''</p>"
            if #place.names > 0 or #added(page, name, place.seen) > 0 then
                out[#out + 1] = draw(name, place.names, place.seen)
            end
            if #place.includes > 0 then
                out[#out + 1] = '<p><small>Also raised by everything that raises: ' ..
                    table.concat(place.includes, ', ') .. '.</small></p>'
            end
        end
    end
    if #adding > 0 then
        local name = title .. (worlds and ' by world' or ' only in some places')
        local sections, lines = {}, {}
        for _, place in ipairs(adding) do
            local rows = {}
            for _, one in ipairs(place.names) do rows[#rows + 1] = aimedRow(one, data, aimed, aim) end
            sections[#sections + 1] = { label = place.label, icon = place.icon, rows = rows }
            if #place.includes > 0 then
                lines[#lines + 1] = 'In ' .. place.label .. ', also raised by everything that raises: ' ..
                    table.concat(place.includes, ', ') .. '.'
            end
        end
        out[#out + 1] = draw(name, {}, {}, sections)
        for _, line in ipairs(lines) do out[#out + 1] = '<small>' .. line .. '</small>' end
    end
    for _, line in ipairs(errors) do out[#out + 1] = line end
    -- One block per list: its notes, its table and what else raises it; a faint rule
    -- between neighbouring blocks (Template:GameTable/styles.css, .gt-bonus-list).
    return '<div class="gt-bonus-list">\n' .. table.concat(out, '\n') .. '\n</div>'
end

--- One bonus's text, filled as a list fills it, with a level box that computes
--- it: name= the bonus as the data names it, max= the box's most level.
function p.bonus(frame)
    local name = mw.text.trim(frame.args.name or '')
    local bonus = mw.loadJsonData(DATA).bonuses[name]
    if not bonus then
        return '<span class="error">No bonus called ' .. mw.text.nowiki(name) .. ' in ' .. DATA .. '</span>'
    end
    local text = textCell(bonus):gsub('<br>', ' ')
    if not bonus.curve then return text end
    return T.levelGroup({ name = name, maxLevel = tonumber(frame.args.max), body = text })
end


--- A skill page's Bonuses tabs in one call, for Template:Skillingbonus. The
--- lists each tab shows are the {{BonusModifiers}} calls written on the
--- Skillingbonus subpages (/<Skill>, /General, /<Stat>, and any subpage they
--- include), read here and drawn in Lua: drawn through nested templates, each
--- list's output was counted once for every level it sat in, and a skill page
--- passed MediaWiki's 2 MB include limit.
local SUBPAGES = 'Template:Skillingbonus/'
local STATS = { agility = 'Agility', strength = 'Strength', wisdom = 'Wisdom', luck = 'Luck' }

-- A subpage's text as transcluding it would give: what <onlyinclude> holds if
-- any, without <noinclude>, and with the subpages it calls written in.
local function subpage(name, depth)
    local page = mw.title.new(SUBPAGES .. name)
    local text = page and page:getContent() or ''
    local only = {}
    for part in text:gmatch('<onlyinclude>(.-)</onlyinclude>') do only[#only + 1] = part end
    if #only > 0 then text = table.concat(only) end
    text = text:gsub('<noinclude>.-</noinclude>', ''):gsub('</?includeonly>', '')
    if (depth or 0) < 3 then
        text = text:gsub('{{%s*Skillingbonus/([^|{}]-)%s*}}', function(inner)
            return subpage(mw.text.trim(inner), (depth or 0) + 1)
        end)
    end
    return text
end

-- Each {{BonusModifiers|...}} call in `text`, swapped for a marker; its
-- arguments go into `calls`.
local function marked(text, calls)
    local out, at = {}, 1
    while true do
        local s, e = text:find('{{%s*BonusModifiers%s*|', at)
        if not s then break end
        local depth, i, stop = 1, e + 1, nil
        while i <= #text do
            local two = text:sub(i, i + 1)
            if two == '{{' then depth = depth + 1; i = i + 2
            elseif two == '}}' then
                depth = depth - 1
                if depth == 0 then stop = i break end
                i = i + 2
            else i = i + 1 end
        end
        if not stop then break end
        local args, body, part, level, link = {}, text:sub(e + 1, stop - 1), {}, 0, 0
        local function flush()
            local piece = table.concat(part)
            local key, value = piece:match('^%s*([%w_]+)%s*=(.*)$')
            if key then args[key] = mw.text.trim(value) end
            part = {}
        end
        local j = 1
        while j <= #body do
            local two = body:sub(j, j + 1)
            if two == '{{' then level = level + 1; part[#part + 1] = two; j = j + 2
            elseif two == '}}' then level = level - 1; part[#part + 1] = two; j = j + 2
            elseif two == '[[' then link = link + 1; part[#part + 1] = two; j = j + 2
            elseif two == ']]' then link = link - 1; part[#part + 1] = two; j = j + 2
            elseif body:sub(j, j) == '|' and level == 0 and link == 0 then flush(); j = j + 1
            else part[#part + 1] = body:sub(j, j); j = j + 1 end
        end
        flush()
        calls[#calls + 1] = args
        out[#out + 1] = text:sub(at, s - 1) .. '@@BONUSLIST' .. #calls .. '@@'
        at = stop + 2
    end
    out[#out + 1] = text:sub(at)
    return table.concat(out)
end

-- One tab's lists: the subpage's conditions (`{{#if:{{{noafk|}}}||...}}`)
-- evaluated on the markers alone, then each kept marker drawn as its list.
-- `only`, when given, keeps the lists whose titles it holds and drops the rest.
local function lists(frame, text, flags, only)
    local calls = {}
    text = frame:newChild({ title = frame:getTitle(), args = flags }):preprocess(marked(text, calls))
    return (text:gsub('@@BONUSLIST(%d+)@@', function(n)
        local a = calls[tonumber(n)]
        if only and not only[a.title or ''] then return '' end
        if only then only[a.title] = 'drawn' end
        -- p.list reads its parent's arguments: a stand-in frame gives it this
        -- call's, and passes everything else to the real frame.
        local stand = setmetatable({ args = a, getParent = function() return { args = a } end }, {
            __index = function(_, key)
                local value = frame[key]
                if type(value) == 'function' then
                    return function(_, ...) return value(frame, ...) end
                end
                return value
            end })
        return p.list(stand)
    end))
end

--- Template:Skillingbonus: `1` the skill (default the page), `stat` the stat
--- whose page lists the bonuses to it (a line linking there, under the tabs),
--- `excludeall` the skill's own lists alone, `exponly` and `noeff`, `noafk`,
--- `nospd`, `noprow`, `nomini` the General tab's lists left out.
--- `only`: the titles of the skill subpage's lists to draw (separated by `;`),
--- alone and without tabs, for a section that shows one of a page's lists:
---   {{#invoke:Bonuses|skilling|The Caverns|only=Daily Lamp Wishes}}
--- A stat's own page draws its lists with `{{#invoke:Bonuses|skilling|Wisdom|excludeall=t}}`.
function p.skilling(frame)
    local args = frame.args
    local page = mw.title.getCurrentTitle().text
    local skill = mw.text.trim(args[1] or '') ~= '' and mw.text.trim(args[1]) or page
    if mw.text.trim(args.only or '') ~= '' then
        local only = {}
        for title in mw.text.gsplit(args.only, ';', true) do
            title = mw.text.trim(title)
            if title ~= '' then only[title] = true end
        end
        local drawn = lists(frame, subpage(skill), {}, only)
        local missing = {}
        for title, state in pairs(only) do
            if state ~= 'drawn' then missing[#missing + 1] = mw.text.nowiki(title) end
        end
        if #missing > 0 then
            table.sort(missing)
            drawn = drawn .. '<span class="error">No list titled ' .. table.concat(missing, ', ') ..
                ' on ' .. SUBPAGES .. mw.text.nowiki(skill) .. '</span>'
        end
        return drawn
    end
    local specific = lists(frame, subpage(skill), {})
    if mw.text.trim(args.excludeall or '') ~= '' then return specific end
    local flags = {}
    for _, key in ipairs({ 'noeff', 'noafk', 'nospd', 'noprow', 'nomini' }) do
        flags[key] = mw.text.trim(args.exponly or '') ~= '' and 't' or (args[key] or '')
    end
    -- A tab whose lists all drew nothing is left out.
    local tabs = {}
    local function tab(name, text)
        if mw.text.trim(text) ~= '' then tabs[#tabs + 1] = { name = name, body = text } end
    end
    tab(skill .. ' Specific', specific)
    tab('General Skill Boosts', lists(frame, subpage('General'), flags))
    -- A stat's lists are long and the same on every skill page: drawn once, on the stat's page.
    local stat = STATS[mw.ustring.lower(mw.text.trim(args.stat or ''))]
    local seeStat = stat and ("\n''The bonuses to " .. stat .. ' are listed on [[' .. stat .. '#Bonuses|' ..
        stat .. "]].''") or ''
    if #tabs == 0 then return mw.text.trim(seeStat) end
    return T.tabs(frame, { tabs = tabs }) .. seeStat
end

return p
