-- The data lives in the tables of Module:Talent/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- Stores the Talents Cargo table from Module:Talent/data.json.
--
-- The data page is written by IdleonWikiBot from the game's files and must not
-- be edited. This module is presentation and glue, and is safe to edit.
--
--   p.store    one TalentStore per talent. Called by Data:Talents.
--   p.talents  how many talents the data holds.
--   p.note     a talent's note, cap or source. Called by Template:TalentTable/row.
--   p.tab      one talent tab as GameTable cards. Called by Template:TalentTable.
--
-- Tab membership is Module:TalentTab and Data:Talent tabs.

local T = require('Module:GameTable')
local p = T.subject('Talent', {})

local function value(one)
    if one == nil then return '' end
    if one == true then return '1' end
    if one == false then return '0' end
    return tostring(one)
end

-- The game marks a talent's two value slots with `{` and `}`; Template:Talent
-- and the script behind it expect `(Table 1)` and `(Table 2)`. Translated here
-- rather than in the data, which holds what the game holds.
local function slots(text)
    if text == nil then return '' end
    local out = tostring(text):gsub('{', '(Table 1)'):gsub('}', '(Table 2)')
    return out
end

function p.store(frame)
    local out = {}
    for _, t in ipairs(T.rows('Talent', 'talents')) do
        out[#out + 1] = table.concat({
            '{{TalentStore',
            '|id=', value(t.id),
            '|name=', value(t.name),
            '|nameKey=', value(t.nameKey),
            '|description=', slots(t.description),
            '|bonus=', slots(t.bonus),
            '|form1=', value(t.form1),
            '|x1=', value(t.x1),
            '|x2=', value(t.x2),
            '|form2=', value(t.form2),
            '|y1=', value(t.y1),
            '|y2=', value(t.y2),
            '|cooldown=', value(t.cooldown),
            '|actionTime=', value(t.actionTime),
            '|manaCost=', value(t.manaCost),
            '|enhancement=', slots(t.enhancement),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- A talent's note, level cap or source from Data:Talent Notes (the TalentNotes
-- table): the row naming this page first, then the `*` row. Returned through
-- frame:preprocess, so tags in the text (<math>, <ref>) render in this page's
-- own parse; a #cargo_query renders them apart, and they reach the page as
-- `UNIQ--math` markers.
--
--   {{#invoke:Talent|note|Note|<NameKey>}}   Note, Max or Source
local NOTE_FIELDS = { Note = true, Max = true, Source = true }

function p.note(frame)
    local field = mw.text.trim(frame.args[1] or '')
    local key = mw.text.trim(frame.args[2] or '')
    if not NOTE_FIELDS[field] or key == '' or key:find("'", 1, true) then
        return ''
    end
    local pages = "Page='*'"
    local page = mw.title.getCurrentTitle().text
    if not page:find("'", 1, true) then
        pages = "(Page='*' OR Page='" .. page .. "')"
    end
    local rows = mw.ext.cargo.query('TalentNotes', field, {
        where = "NameKey='" .. key .. "' AND " .. pages .. ' AND ' .. field .. " LIKE '_%'",
        orderBy = 'Page DESC',
        limit = 1,
    })
    local one = rows[1] and rows[1][field]
    if one == nil or one == '' then
        return ''
    end
    -- Text that opens with list or table markup starts its own line, as the
    -- query's rendering did; <nowiki/> keeps the line break when a template
    -- trims the argument it arrives in.
    if one:find('^[%*#:;]') or one:sub(1, 2) == '{|' then
        one = '<nowiki/>\n' .. one
    end
    return frame:preprocess(one)
end

function p.talents()
    return #T.rows('Talent', 'talents')
end

-- A tab ------------------------------------------------------------------

-- What p.tab draws with: the subject whose `tabs` table places each talent, and
-- the modules. Named here so a sandbox copy can draw with the sandbox copies of
-- them.
local MODULES = {
    tabs = 'TalentTab',
    table = 'Module:GameTable',
    perLevel = 'Module:PerLevel',
    autolink = 'Module:Autolink',
}

-- One of the game's scalings as a Module:PerLevel curve: what the text's `{`
-- (the first scaling) or `}` (the second) is at each level. `bigBase` is x1
-- plus x2 a level; `add` with no x2 and `addDECAY` are x1 a level (the latter
-- only to level 50,000); `add` with an x2 rises by x2 more each level
-- (`addRising`: x1 × level + x2 × level × (level + 1) ÷ 2); `reduce` is x1
-- falling by x2 a level. Nil for no scaling, and for one Module:PerLevel cannot
-- write.
local function curve(form, x1, x2)
    if form == 'decay' or form == 'decayMulti' or form == 'intervalAdd' then
        return { kind = form, x1 = x1, x2 = x2 }
    elseif form == 'bigBase' then
        return { kind = 'add', per = x2, base = x1 }
    elseif form == 'addDECAY' then
        return { kind = 'addDecay', per = x1 }
    elseif form == 'add' and (x2 or 0) == 0 then
        return { kind = 'add', per = x1 }
    elseif form == 'add' then
        return { kind = 'addRising', x1 = x1, x2 = x2 }
    elseif form == 'reduce' then
        return { kind = 'add', per = -x2, base = x1 }
    end
    return nil
end

-- The game marks the two values with `{` and `}`. `_` in a scaling's slot is
-- the game's zero, drawn as 0, as no scaling is.
local MARKS = {
    ['{'] = { 'form1', 'x1', 'x2' },
    ['}'] = { 'form2', 'y1', 'y2' },
}

-- Whether every mark in a talent's text has a curve Module:PerLevel can write.
local function fillable(one)
    for mark, fields in pairs(MARKS) do
        local form = one[fields[1]]
        if tostring(one.description or ''):find(mark, 1, true) and form ~= '' and form ~= '_' and form ~= nil and
            not curve(form, one[fields[2]], one[fields[3]]) then
            return false
        end
    end
    return true
end

-- The tab's slots in the game's order, between `from` and `to`, whose talent
-- the game has named. The tab is matched by its name, ignoring case.
local function tabSlots(class, from, to)
    local byId = {}
    for _, one in ipairs(T.rows('Talent', 'talents')) do byId[one.id] = one end
    local wanted = mw.ustring.upper(class)
    local out = {}
    for _, slot in ipairs(T.rows(MODULES.tabs, 'tabs')) do
        local one = byId[slot.talentId]
        if (mw.ustring.upper(slot.tab) == wanted or mw.ustring.upper(slot.tabName) == wanted) and
            slot.position >= from and slot.position <= to and one and one.name ~= '' then
            out[#out + 1] = { position = slot.position, talent = one }
        end
    end
    table.sort(out, function(a, b) return a.position < b.position end)
    return out
end

-- Whether a tab is drawn as Template:Talent blocks: a talent on it has a mark
-- Module:PerLevel cannot fill. The special tabs share one page and turn into
-- cards together, so one of them is held while any is.
local function held(class, talents)
    local wanted = mw.ustring.upper(class)
    local special, names = false, {}
    for _, slot in ipairs(T.rows(MODULES.tabs, 'tabs')) do
        if slot.special then
            names[slot.tabName] = true
            if mw.ustring.upper(slot.tab) == wanted or mw.ustring.upper(slot.tabName) == wanted then special = true end
        end
    end
    if special then
        talents = {}
        for name in pairs(names) do
            for _, one in ipairs(tabSlots(name, 1, math.huge)) do talents[#talents + 1] = one end
        end
    end
    for _, one in ipairs(talents) do
        if not fillable(one.talent) then return true end
    end
    return false
end

-- Every note, cap and source of the tab's talents from Data:Talent Notes (the
-- TalentNotes table), by NameKey and field: a row naming this page over the
-- `*` row, field by field, as p.note reads them. One query for the tab.
local function notesFor(talents)
    local keys = {}
    for _, one in ipairs(talents) do
        local key = one.talent.nameKey or ''
        if key ~= '' and not key:find("'", 1, true) then keys[#keys + 1] = "'" .. key .. "'" end
    end
    local found = {}
    if #keys == 0 then return found end
    local pages = "Page='*'"
    local page = mw.title.getCurrentTitle().text
    if not page:find("'", 1, true) then pages = "(Page='*' OR Page='" .. page .. "')" end
    local rows = mw.ext.cargo.query('TalentNotes', 'NameKey,Page,Note,Max,Source', {
        where = 'NameKey IN (' .. table.concat(keys, ',') .. ') AND ' .. pages,
        limit = 5000,
    })
    for _, row in ipairs(rows) do
        local held = found[row.NameKey] or {}
        found[row.NameKey] = held
        for field in pairs(NOTE_FIELDS) do
            local one = row[field]
            if one ~= nil and one ~= '' and (held[field] == nil or row.Page ~= '*') then held[field] = one end
        end
    end
    return found
end

-- A note's text as this page renders it (see p.note).
local function rendered(frame, one)
    if one == nil or one == '' then return '' end
    if one:find('^[%*#:;]') or one:sub(1, 2) == '{|' then one = '<nowiki/>\n' .. one end
    return frame:preprocess(one)
end

-- A number as {{Numdisplay}} draws it.
local function amount(value)
    return '{{Numdisplay|' .. string.format('%.10f', value):gsub('0+$', ''):gsub('%.$', '') .. '}}'
end

-- A cooldown in hours, minutes and seconds, each part named once it is over 0.
local function duration(seconds)
    local parts = {}
    local hours = math.floor(seconds / 3600)
    local minutes = math.floor((seconds - hours * 3600) / 60)
    local rest = seconds - hours * 3600 - minutes * 60
    for _, part in ipairs({ { hours, 'Hour' }, { minutes, 'Minute' }, { rest, 'Second' } }) do
        if part[1] > 0 then parts[#parts + 1] = amount(part[1]) .. ' ' .. part[2] .. (part[1] > 1 and 's' or '') end
    end
    return table.concat(parts, ' ')
end

-- The level a book gives, or its range; nil where the game does not say.
-- What adds to a level without a top, as the game words it (`{` is the
-- player's own amount): the Library's summoning win bonus.
local function grows(more)
    if more == nil or more == '' then return '' end
    return ' ' .. (more:gsub('{', 'x'))
end

local function levels(book)
    if book.high == nil then return nil end
    if book.low == nil or book.low == book.high then return amount(book.high) .. grows(book.more) end
    return amount(book.low) .. '&ndash;' .. amount(book.high) .. grows(book.more)
end

-- How many monsters a Source line names before it counts the rest.
local DROPS_SHOWN = 5

-- The monsters that drop a book, the likeliest first, each once at its best
-- odds; a chance of 0 is no drop and is left out.
local function dropLine(T, drops)
    local best, order = {}, {}
    for _, book in ipairs(drops) do
        if not best[book.name] then order[#order + 1] = book.name end
        if not best[book.name] or book.chance > best[book.name].chance then best[book.name] = book end
    end
    table.sort(order, function(a, b) return best[a].chance > best[b].chance end)
    local named = {}
    for at = 1, math.min(#order, DROPS_SHOWN) do
        named[#named + 1] = order[at] .. ' ' .. T.chance(best[order[at]].chance)
    end
    local more = #order > DROPS_SHOWN and (' and ' .. (#order - DROPS_SHOWN) .. ' more') or ''
    local level = levels(drops[1])
    return 'Dropped by ' .. table.concat(named, ', ') .. more .. (level and (' (Max Level ' .. level .. ')') or '')
end

-- The liquids by the number the Alchemy data writes them with.
local LIQUIDS = { 'Water Droplets', 'Liquid Nitrogen', 'Trench Seawater', 'Toxic Mercury', 'Flux Paste' }

-- A book the game's code hands over, with what the code checks first: the chat
-- phrase that unlocks it, the monsters whose kill drops it (with the merit it
-- needs bought, its chance and what each purchase adds), the island whose shop
-- sells it, or the Liquid Shop's first price.
local function coded(T, book)
    if book.phrase then return 'Type "' .. book.phrase .. '" in chat' end
    if book.monsters then
        local names = {}
        for _, name in ipairs(book.monsters) do names[#names + 1] = name end
        return 'Dropped by ' .. mw.text.listToText(names, ', ', ' or ') .. ' at ' .. T.chance(book.chance)
            .. ' once merit ' .. book.meritRow .. ' of the World ' .. book.meritWorld .. ' merit shop is bought'
            .. ' (+' .. T.amount(book.perPurchase) .. '% per purchase)'
    end
    if book.island then
        return book.island .. ' shop' .. (book.chance and (', ' .. T.chance(book.chance) .. ' a purchase') or '')
    end
    if book.dream then
        return book.name .. ', once Dream Cloud #' .. book.dream .. ' is done: ' .. T.chance(book.chance)
            .. ' a purchase'
    end
    if book.liquid then
        return book.name .. ': ' .. amount(book.cost) .. ' ' .. (LIQUIDS[book.liquid] or ('Liquid ' .. book.liquid))
            .. ' (the first purchase)'
    end
    return book.name
end

-- The stats a talent's bonuses add to: by bonus where both add to some, then
-- those its enhancement reaches, then, for a talent that enhances others, one
-- line per enhancement in the order its level turns them on.
local function feeds(t)
    local by, enhanced, tiers, order = {}, {}, {}, {}
    for _, one in ipairs(t.feeds or {}) do
        if one.tier then
            local key = one.tier.level .. '|' .. one.tier.talent
            if not tiers[key] then
                tiers[key] = { level = one.tier.level, talent = one.tier.talent, stats = {} }
                order[#order + 1] = tiers[key]
            end
            table.insert(tiers[key].stats, one.stat)
        elseif one.enhancement then
            enhanced[#enhanced + 1] = one.stat
        elseif one.bonus then
            by[one.bonus] = by[one.bonus] or {}
            table.insert(by[one.bonus], one.stat)
        end
    end
    local lines = {}
    for bonus = 1, 2 do
        if by[bonus] then
            lines[#lines + 1] = ((by[1] and by[2]) and ('Bonus ' .. bonus .. ' adds to: ') or 'Adds to: ')
                .. mw.text.listToText(by[bonus])
        end
    end
    if #enhanced > 0 then
        lines[#lines + 1] = 'Its enhancement adds to: ' .. mw.text.listToText(enhanced)
    end
    for _, tier in ipairs(order) do
        lines[#lines + 1] = 'Level ' .. amount(tier.level) .. ' (' .. tier.talent .. ') adds to: '
            .. mw.text.listToText(tier.stats)
    end
    return table.concat(lines, '<br>')
end

-- An enhancement's text and, under it, what the game shows in place of a value
-- it fills from the player's own (the data's enhancementNote).
local function withNote(text, t)
    if not t.enhancementNote then return text end
    return (text ~= '' and (text .. '<br>') or '') .. '<small>' .. t.enhancementNote .. '</small>'
end

-- A name the game writes in capitals (a bubble's), as a title.
local function titled(name)
    return (tostring(name):lower():gsub("(%a)([%w']*)", function(first, rest) return first:upper() .. rest end))
end

-- How the talent screen totals bonus 1 in what it counts.
local TOTALS = {
    log10 = function() return 'bonus 1 × log10 of the amount' end,
    steps = function(per) return 'bonus 1 × every ' .. amount(per) .. ' of the amount' end,
    linear = function(per) return 'bonus 1 × the amount' .. ((per and per ~= 1) and (' / ' .. amount(per)) or '') end,
    power = function() return 'bonus 1 to the power of the amount' end,
}

-- What the game's code does with a talent beyond its scaling, one line each: a bound on a bonus, how
-- long its buff lasts, the attacks its cast picks, how the talent screen totals it, the skills it
-- picks from, and the god Polytheism links.
local function rules(T, t)
    local lines = {}
    for _, one in ipairs(t.bounds or {}) do
        -- The bot's own note on a limit says more than the bound: both would say it twice.
        if not (one.most and t.capNote) then
            lines[#lines + 1] = 'Bonus ' .. one.bonus .. (one.most and (' at most ' .. amount(one.most))
                or (' at least ' .. amount(one.least)))
        end
    end
    lines[#lines + 1] = t.capNote
    local buff = t.buff
    if buff and buff.seconds then
        lines[#lines + 1] = 'Lasts ' .. duration(buff.seconds) .. (buff.raisedBy and
            (', longer by {{TalentIcon|' .. buff.raisedBy .. '||y}}\'s bonus ' .. buff.raisedBonus .. ' in percent') or '')
    elseif buff and buff.bonus then
        lines[#lines + 1] = 'Lasts bonus ' .. buff.bonus .. ' seconds'
    end
    if t.casts then
        local picks = {}
        for _, one in ipairs(t.casts) do
            picks[#picks + 1] = '{{TalentIcon|' .. one.talent .. '||y}} ' .. T.chance(one.chance)
        end
        lines[#lines + 1] = 'Casts ' .. table.concat(picks, ', ')
    end
    if t.screenTotal and TOTALS[t.screenTotal.scale] then
        lines[#lines + 1] = 'Total bonus: ' .. TOTALS[t.screenTotal.scale](t.screenTotal.per)
    end
    if t.skills then
        local skills = {}
        for _, one in ipairs(t.skills) do skills[#skills + 1] = one end
        lines[#lines + 1] = 'Skills: ' .. mw.text.listToText(skills)
    end
    if t.godByLevelModulo then
        lines[#lines + 1] = 'Second god: the one at the level modulo ' .. t.godByLevelModulo
    end
    return table.concat(lines, '<br>')
end

-- A highest level the game sets in code rather than by a book: a bubble's level and a meal's bonus,
-- or a base the boosters add to.
local function capCell(t)
    if t.capFrom then
        return 'At least ' .. amount(t.capFrom.least) .. ': the ' .. titled(t.capFrom.bubble) .. " bubble's level + the "
            .. t.capFrom.meal .. " meal's bonus"
    end
    if t.capBase and not t.maxLevel then return amount(t.capBase) end
end

-- The talents that raise a talent's highest level.
local function raisedBy(t)
    if not t.capRaisedBy then return '' end
    local icons = {}
    for _, name in ipairs(t.capRaisedBy) do icons[#icons + 1] = '{{TalentIcon|' .. name .. '||y}}' end
    return '<br><small>Raised by ' .. mw.text.listToText(icons) .. '</small>'
end

-- A talent's books as its card's Source lines, in what the game says of each:
-- a quest and who gives it, the monsters that drop it, the Flurbo Shop with its
-- price, and the route the game's own code hands it over in. A book whose
-- route the game does not name is left to the notes.
local function bookLines(T, books)
    local lines, drops, flurbo = {}, {}, nil
    for _, book in ipairs(books or {}) do
        local level = levels(book)
        local tail = level and (' (Max Level ' .. level .. ')') or ''
        if book.kind == 'Quest' then
            lines[#lines + 1] = 'Quest: ' .. book.name .. (book.giver and (', from ' .. book.giver) or '') .. tail
        elseif book.kind == 'Drop' then
            if book.name and (book.chance or 0) > 0 then drops[#drops + 1] = book end
        elseif book.kind == 'FlurboShop' then
            flurbo = flurbo or { cost = book.cost, levels = {} }
            if level then flurbo.levels[#flurbo.levels + 1] = level end
        elseif book.name then
            lines[#lines + 1] = coded(T, book) .. tail
        end
    end
    if #drops > 0 then lines[#lines + 1] = dropLine(T, drops) end
    if flurbo then
        lines[#lines + 1] = 'Flurbo Shop: ' .. amount(flurbo.cost) .. ' Flurbos' ..
            (#flurbo.levels > 0 and (' (Max Level ' .. table.concat(flurbo.levels, ' or ') .. ')') or '')
    end
    return lines
end

-- A card's Source: the game's books, then the note's Source for what the game
-- does not hold (a typed phrase, a library). Names go through Module:Autolink.
local function sourceCell(frame, T, t, note)
    local lines = bookLines(T, t.books)
    local Autolink = require(MODULES.autolink)
    for at, line in ipairs(lines) do lines[at] = Autolink.text({ args = { line } }) end
    local written = rendered(frame, note.Source)
    if written ~= '' then lines[#lines + 1] = written end
    return table.concat(lines, '<br>')
end

-- The page each talent's card is on, by the talent's name: its first tab in
-- the game's order, the special tabs sharing one page.
local SPECIAL_PAGE = 'Special Talents'
local pages
local function pageOf(name)
    if not pages then
        pages = {}
        for _, slot in ipairs(T.rows(MODULES.tabs, 'tabs')) do
            local key = slot.talentName
            if key and key ~= '' and not pages[key] then
                pages[key] = slot.special and SPECIAL_PAGE or slot.tabName
            end
        end
    end
    return pages[name] or ''
end

-- The talents another talent enhances, in the order its bonus reaches them.
local function enhancedBy(name)
    local found = {}
    for _, one in ipairs(T.rows('Talent', 'talents')) do
        if one.enhancedAt and one.enhancedAt.by == name then found[#found + 1] = one end
    end
    table.sort(found, function(a, b) return a.enhancedAt.bonus < b.enhancedAt.bonus end)
    return found
end

-- The caption of the table of the talents one talent enhances, and its anchor.
local function enhancedCaption(name)
    return name .. ': Enhanced Talents'
end

local function enhancedAnchor(name)
    return 'gt-' .. mw.uri.anchorEncode(enhancedCaption(name))
end

-- One table for each talent of the tab that enhances others: the bonus each
-- enhancement turns on at, the talent and what its enhancement does.
local function enhancements(frame, talents)
    local out = {}
    for _, one in ipairs(talents) do
        local found = enhancedBy(one.talent.name)
        if #found > 0 then
            local rows = {}
            for _, t in ipairs(found) do
                rows[#rows + 1] = { key = t.name, cells = {
                    level = amount(t.enhancedAt.bonus),
                    talent = '{{TalentIcon|' .. t.name .. '|' .. pageOf(t.name) .. '|y}}',
                    enhancement = withNote(t.enhancement, t),
                } }
            end
            out[#out + 1] = T.draw(frame, {
                name = 'enhanced', form = 'table', class = 'wikitable mw-collapsible',
                caption = enhancedCaption(one.talent.name),
                columns = {
                    { id = 'level', head = 'Level' },
                    { id = 'talent', head = 'Talent' },
                    { id = 'enhancement', head = 'Enhancement', role = 'long' },
                },
                rows = rows,
            })
        end
    end
    return table.concat(out, '\n')
end

-- The line on a card whose talent enhances others, pointing at their table.
local function enhancesLine(t)
    local found = enhancedBy(t.name)
    if #found == 0 then return '' end
    return 'Enhances ' .. #found .. ' talents: [[#' .. enhancedAnchor(t.name) .. '|the table below]]'
end

-- The parts that say something, in order.
local function nonEmpty(parts)
    local out = {}
    for _, one in ipairs(parts) do
        if one ~= nil and one ~= '' then out[#out + 1] = one end
    end
    return out
end

-- The icon grid above a tab: five to a row in the tab's order, a row break
-- driven by the slot's position, so a part of a tab lays out as the game's.
-- Each icon is the talent's picture from the data, linking to its card, as
-- Template:TalentIcon draws one by the talent's name.
local function icons(talents)
    local cells = {}
    local page = mw.title.getCurrentTitle().text
    for _, one in ipairs(talents) do
        if one.position % 5 == 1 and one.position > 1 and #cells > 0 then cells[#cells + 1] = '</tr><tr>' end
        local t = one.talent
        cells[#cells + 1] = '<td>[[File:' .. (t.picture or (t.name .. '.png')) .. '|link=' .. page .. '#' ..
            t.name .. '|' .. t.name .. ']]</td>'
    end
    return '<table class="wikitable" style="text-align:center;vertical-align:top;"><tr>' .. table.concat(cells) ..
        '</tr></table>'
end

-- The talents as Template:Talent draws them, one block each in the two-column
-- container: the look of a tab whose text has a mark Module:PerLevel cannot
-- fill.
local function blocks(frame, talents, notes)
    local out = {}
    for _, one in ipairs(talents) do
        local t, note = one.talent, notes[one.talent.nameKey] or {}
        out[#out + 1] = frame:expandTemplate({ title = 'Talent', args = {
            name = t.name, textArr = slots(t.description),
            form1 = value(t.form1), x1 = value(t.x1), x2 = value(t.x2),
            form2 = value(t.form2), y1 = value(t.y1), y2 = value(t.y2),
            cooldown = value(t.cooldown), actiontime = value(t.actionTime), manacost = value(t.manaCost),
            notes = rendered(frame, note.Note), max = rendered(frame, note.Max), source = rendered(frame, note.Source),
        } })
    end
    return '<div class="TalentFlex GenericFlex">' .. table.concat(out) .. '</div>'
end

-- The talents as GameTable cards, five to a row on a wide screen, as the game
-- lays out a tab.
local function cards(frame, talents, notes, caption)
    local T = require(MODULES.table)
    local PerLevel = require(MODULES.perLevel)
    local rows = {}
    for _, one in ipairs(talents) do
        local t, note = one.talent, notes[one.talent.nameKey] or {}
        local fill = {}
        for mark, fields in pairs(MARKS) do
            local found = curve(t[fields[1]], t[fields[2]], t[fields[3]])
            fill[mark] = found and PerLevel.text(found) or '0'
        end
        -- The highest level a book gives; a note's cap only where no book says.
        local max = t.maxLevel or t.capBase or tonumber(note.Max)
        rows[#rows + 1] = {
            key = t.name,
            maxLevel = max,
            attrs = { name = 'id="' .. mw.uri.anchorEncode(t.name) .. '"' },
            cells = {
                image = '[[File:' .. (t.picture or (t.name .. '.png')) .. '|link=]]',
                name = t.name,
                description = T.text(t.description, fill),
                -- The game ships one without words (`>`), which is not text.
                enhancement = withNote(tostring(t.enhancement or ''):find('%a') and (t.enhancement .. (t.enhancedAt and
                    ('<br><small>On once {{TalentIcon|' .. t.enhancedAt.by .. '|' .. pageOf(t.enhancedAt.by)
                    .. '|y}}\'s bonus reaches '
                    .. t.enhancedAt.bonus .. '</small>') or '')) or '', t),
                max = (capCell(t) or (max and (amount(max) .. grows(t.maxMore))) or rendered(frame, note.Max))
                    .. raisedBy(t),
                mana = t.manaCost and amount(t.manaCost) or '',
                action = t.actionTime and (amount(t.actionTime) .. ' Seconds') or '',
                cooldown = t.cooldown and duration(t.cooldown) or '',
                source = sourceCell(frame, T, t, note),
                note = table.concat(nonEmpty({ enhancesLine(t), feeds(t), rules(T, t), rendered(frame, note.Note) }),
                    '<br>'),
            },
        }
    end
    return T.draw(frame, {
        name = 'talents', caption = caption, form = 'upgrade', across = 5,
        columns = {
            { id = 'image', head = 'Image', role = 'image' },
            { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description', role = 'long' },
            { id = 'enhancement', head = 'Enhancement', role = 'long' },
            -- A note is a further text line, shown only on a card that has one.
            { id = 'note', head = 'Note', role = 'long' },
            { id = 'max', head = 'Max Level', chip = 'small' },
            { id = 'mana', head = 'Mana Cost', chip = 'small' },
            { id = 'action', head = 'Action Time', chip = 'small' },
            { id = 'cooldown', head = 'Cooldown', chip = 'small' },
            { id = 'source', head = 'Source', role = 'plain', chip = 'big' },
        },
        rows = rows,
    })
end

-- One talent tab: its heading, its icon grid and its talents.
--
--   {{#invoke:Talent|tab|class=<tab>|from=|to=|title=|noheading=|noicons=|iconsonly=|bare=}}
--
-- class is the tab's name, the page's name by default. from and to keep a run
-- of the tab's positions. title is the heading's text before "Talents".
-- noheading drops the heading, noicons the icon grid; iconsonly draws the grid
-- alone, and bare the talents alone. A slot whose talent the game has not
-- named is left out.
function p.tab(frame)
    local args = frame.args
    local function set(name) return mw.text.trim(args[name] or '') ~= '' end
    local class = mw.text.trim(args.class or '')
    if class == '' then class = mw.title.getCurrentTitle().text end
    local talents = tabSlots(class, tonumber(args.from) or 1, tonumber(args.to) or math.huge)
    if #talents == 0 then return '' end
    if set('iconsonly') then return frame:preprocess(icons(talents)) end
    local title = mw.text.trim(args.title or '')
    if title == '' then title = class end
    local out = {}
    if not set('bare') then
        if not set('noheading') then out[#out + 1] = '<h2>' .. title .. ' Talents</h2>' end
        if not set('noicons') then out[#out + 1] = icons(talents) end
    end
    local notes = notesFor(talents)
    if held(class, talents) then
        out[#out + 1] = blocks(frame, talents, notes)
        return frame:preprocess(table.concat(out, '\n'))
    end
    return frame:preprocess(table.concat(out, '\n')) .. '\n' .. cards(frame, talents, notes, title .. ' Talents')
        .. '\n' .. enhancements(frame, talents)
end

return p