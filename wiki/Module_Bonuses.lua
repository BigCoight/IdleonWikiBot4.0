-- Draws a list of bonuses: by stat, by name, or both.
--
--   {{BonusModifiers|stat=Mining Efficiency, Mining Power}}
--   {{BonusModifiers|title=Percentage AGI|stat=AGI|part=percent}}
--   {{BonusModifiers|title=Laboratory|stat=Drop Rate|system=Laboratory, Lab Chips, Lab Jewels}}
--   {{BonusModifiers|title=Glimbo Bonuses|bonuses=Glimbo Insider Trading Secrets, Glimbo Coupon}}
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
--
-- A name `bonuses=` gives that the data does not hold is drawn as an error row
-- naming it, never dropped: a list that quietly lost a row reads as complete.

local T = require('Module:GameTable')
local Notes = require('Module:Notes')
local PerLevel = require('Module:PerLevel')

local p = {}

local DATA = 'Module:Bonuses/data.json'
local SHARED = 'Data:Bonus Notes'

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
local function sharedNotes()
    if shared then return shared end
    shared = {}
    for _, one in ipairs(Notes.read(SHARED, 'TableNote').notes) do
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

-- The name cell: the wiki's own picture template where the system has one.
local function nameCell(name, bonus)
    local shown = bonus.item or name
    if bonus.icon == 'item' then return '{{ItemDisplay|' .. shown .. '}}' end
    if bonus.picture then return '[[File:' .. bonus.picture .. '|32px|link=]] ' .. shown end
    return shown
end

local function textCell(bonus)
    if not bonus.text or bonus.text == '' then return '&mdash;' end
    local fill = {}
    if bonus.curve then fill['{'] = PerLevel.text(bonus.curve) end
    local text = T.withoutTotals(bonus.text)
    -- `[` is a golden food's amount, which T.text does not take as a mark.
    if bonus.amount then text = text:gsub('%[', function() return T.amount(bonus.amount) end) end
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
    local note = sharedNotes()[name]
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
    for _, one in ipairs(Notes.read(page, 'TableNote').notes) do
        local key = mw.text.trim(one.args[2] or '')
        if mw.text.trim(one.args[1] or '') == title and key ~= '' and not seen[key] then
            seen[key] = true
            out[#out + 1] = { key = key, cells = { name = key, system = '', text = '' } }
        end
    end
    return out
end

--- The list. Arguments: `bonuses` (names, comma-separated), `stat` (stat names,
--- comma-separated), `part` (`flat` or `percent`), `system` and `except` (systems
--- to keep, or to leave out; comma-separated), `title`, `style` (`cards` draws cards), `notes` (a notes
--- page other than the article's own).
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
    local rows = {}
    for _, name in ipairs(names) do rows[#rows + 1] = row(name, data) end
    local title = args.title
    if not title or title == '' then title = args.stat or '' end
    local page = args.notes
    if not page or page == '' then
        page = 'Data:' .. mw.title.getCurrentTitle().rootText .. ' Notes'
    end
    for _, one in ipairs(added(page, title, seen)) do rows[#rows + 1] = one end
    -- A table by default: these lists read better as rows, and a long text
    -- with a per-level formula takes less room in a cell than on a card.
    local style = args.style
    if not style or style == '' then style = 'table' end
    if style == 'cards' then style = 'upgrade' end
    -- A Notes column only where a note on this list says something there.
    local columns = { { id = 'name', head = 'Name' }, { id = 'system', head = 'Category' },
        { id = 'text', head = 'Description' } }
    for _, one in ipairs(Notes.read(page, 'TableNote').notes) do
        if mw.text.trim(one.args[1] or '') == title and (one.args.note or '') ~= '' then
            columns[#columns + 1] = { id = 'note', head = 'Notes' }
            break
        end
    end
    local out = { T.draw(frame, { name = title, caption = title, form = style, notes = T.notes(page),
        class = 'wikitable mw-collapsible',
        columns = columns, rows = rows }) }
    if #also > 0 then
        out[#out + 1] = '<small>Also raised by everything that raises: ' ..
            table.concat(also, ', ') .. '.</small>'
    end
    for _, line in ipairs(errors) do out[#out + 1] = line end
    return table.concat(out, '\n')
end

return p