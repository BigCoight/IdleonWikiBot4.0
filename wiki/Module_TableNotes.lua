-- Draws the Data notice {{TableNotes}} puts at the top of an article, once per
-- page however many calls the page makes.
--
-- {{TableNotes|Skill Mastery|Sailing|...}} passes one name per notes page: the
-- page's title without "Data:" and " Notes". {{TableNotes|note=NPCNote}} names a
-- template the page itself carries its notes in; `what` says what that
-- template adds (note by default, or source). A table drawn by
-- {{#invoke:<Subject>|<table>}} (or {{#invoke:GameTable|table|<Subject>|<table>}})
-- declares its notes page in its data page, and the notice names it without
-- being told; a bare {{TableNotes}} names those alone.
--
-- A page can make several calls: the article's own, and one inside an infobox
-- template. The first call draws a single notice naming every notes page and
-- note template the page reads, found in the page's own wikitext and in the
-- infobox templates listed in INFOBOXES. A later call draws nothing when what
-- it names is already in a notice; what is not is drawn in a notice of its own.
-- The article's own call goes first on the page: a call that only names a note
-- template (an infobox's) draws its own notice and names nothing for later calls.
--
-- This module is presentation and safe to edit.

local p = {}

-- Templates that draw a notice of their own, and what they name.
local INFOBOXES = {
    NPCInfobox = { note = 'NPCNote', what = 'note' },
}

-- What each notice on this page named. A #invoke runs the module's chunk anew
-- each time and keeps nothing between calls, so the names are kept in a page
-- variable ({{#vardefine}}), which lasts for the page's parse.
local VARIABLE = 'TableNotesNamed'

local function readNamed(frame)
    local named = {}
    local raw = frame:callParserFunction('#var', { VARIABLE })
    for key in tostring(raw):gmatch('[^;]+') do named[key] = true end
    return named, raw ~= ''
end

local function writeNamed(frame, named)
    local keys = {}
    for key in pairs(named) do keys[#keys + 1] = key end
    table.sort(keys)
    frame:callParserFunction('#vardefine', { VARIABLE, table.concat(keys, ';') })
end

local function entries(args)
    local out = {}
    for _, name in ipairs(args) do
        name = mw.text.trim(name)
        if name ~= '' then out[#out + 1] = { kind = 'page', name = name } end
    end
    local note = args.note and mw.text.trim(args.note) or ''
    if note ~= '' then
        local what = args.what and mw.text.trim(args.what) or ''
        out[#out + 1] = { kind = 'note', name = note, what = what ~= '' and what or 'note' }
    end
    return out
end

-- The entries every call in the page's wikitext, and every infobox in it, would
-- draw: the page's own text only, so a call made by a transcluded page is not
-- seen until it is made.
local function expected(frame)
    local out = {}
    local ok, text = pcall(function() return mw.title.getCurrentTitle():getContent() end)
    if not ok or not text then return out end
    -- Examples in <pre> and <nowiki>, and comments, are not calls.
    text = text:gsub('<pre.-</pre>', ''):gsub('<nowiki>.-</nowiki>', ''):gsub('<!%-%-.-%-%->', '')
    -- The calls are written under the template's own name: TableNotes, or its
    -- full title where it is called from another namespace.
    local title = frame:getParent():getTitle()
    local names = { title, (title:gsub('^Template:', '')) }
    for _, name in ipairs(names) do
        local pattern = '{{%s*' .. name:gsub('%W', '%%%0') .. '%s*|([^{}]*)}}'
        for body in text:gmatch(pattern) do
            local args = {}
            for part in mw.text.gsplit(body, '|', true) do
                local key, value = part:match('^%s*(%a+)%s*=(.*)$')
                if key then args[key] = value else args[#args + 1] = part end
            end
            for _, one in ipairs(entries(args)) do out[#out + 1] = one end
        end
    end
    for name, one in pairs(INFOBOXES) do
        if text:find('{{%s*' .. name .. '%s*[|}]') then
            out[#out + 1] = { kind = 'note', name = one.note, what = one.what }
        end
    end
    for _, one in ipairs(p.declared(text)) do out[#out + 1] = one end
    return out
end

--- The notes pages of the declared tables a page's text draws
--- ({{#invoke:<Subject>|<table>}} or {{#invoke:GameTable|table|<Subject>|<table>}}),
--- in the page's order, read from each subject's
--- data page, where they exist: a declared table names its notes page whether
--- or not an editor has made it.
function p.declared(text)
    local out, seen = {}, {}
    text = tostring(text or '')
    -- A table is called through the generic table, or on its subject's own
    -- module ({{#invoke:Breeding|mobs}}); either names its subject and table.
    local calls = {}
    for at, subject, name in text:gmatch('(){{%s*#invoke:%s*([^|}]-)%s*|%s*([^|}]-)%s*[|}]') do
        if subject == 'GameTable' and name == 'table' then
            subject, name = text:match('^{{%s*#invoke:%s*GameTable%s*|%s*table%s*|%s*([^|}]-)%s*|%s*([^|}]-)%s*[|}]', at)
        end
        if subject then calls[#calls + 1] = { subject, name } end
    end
    for _, call in ipairs(calls) do
        local subject, name = call[1], call[2]
        local ok, data = pcall(mw.loadJsonData, 'Module:' .. subject .. '/data.json')
        local declared = ok and data._tables and data._tables[name]
        local page = declared and declared.notes and declared.notes.page
        if page and not seen[page] then
            seen[page] = true
            local title = mw.title.new(page)
            if title and title.exists then
                out[#out + 1] = { kind = 'page', title = page,
                    name = (page:gsub('^Data:', ''):gsub(' [Nn]otes$', '')) }
            end
        end
    end
    return out
end

local function key(one) return one.kind .. ':' .. one.name end

-- The sentence's middle: "notes on A and B, which say how" and "a note with
-- {{T}} on this page", joined.
local function sentence(frame, list)
    local pages, notes = {}, {}
    for _, one in ipairs(list) do
        if one.kind == 'page' then
            pages[#pages + 1] = '[[' .. (one.title or ('Data:' .. one.name .. ' Notes')) .. ']]'
        else
            notes[#notes + 1] = 'a ' .. one.what .. ' with ' .. frame:preprocess('{{tl|' .. one.name .. '}}') ..
                ' on this page'
        end
    end
    local text = ''
    if #pages == 1 then
        text = ' Add notes on ' .. pages[1] .. ', which says how'
    elseif #pages > 1 then
        text = ' Add notes on ' .. table.concat(pages, ', ', 1, #pages - 1) .. ' and ' .. pages[#pages] ..
            '; each says how'
    end
    if #notes > 0 then
        text = text .. (text ~= '' and ', and ' or ' Add ') .. table.concat(notes, ' and ')
    end
    return text .. (text ~= '' and '.' or '')
end

function p.notice(frame)
    local own = entries(frame:getParent().args)
    -- A bare {{TableNotes}} names the notes pages of the declared tables the
    -- page draws.
    if #own == 0 then
        local ok, text = pcall(function() return mw.title.getCurrentTitle():getContent() end)
        own = ok and p.declared(text) or {}
    end
    if #own == 0 then
        return '<span class="error">TableNotes needs the name of a notes page or a note template</span>'
    end
    local named, drawn = readNamed(frame)
    -- Only a call naming notes pages keeps what it named: an infobox's own call
    -- can be expanded twice, the second time into nothing (a Cargo query's
    -- default= is expanded and dropped), and the first would hide the notice.
    local keeps = false
    for _, one in ipairs(own) do
        if one.kind == 'page' then keeps = true end
    end
    local list, seen = {}, {}
    local function add(one)
        if not seen[key(one)] then seen[key(one)] = true list[#list + 1] = one end
    end
    local fresh = false
    for _, one in ipairs(own) do
        if not named[key(one)] then fresh = true end
    end
    if not fresh then return '' end
    if keeps and not drawn then
        for _, one in ipairs(expected(frame)) do add(one) end
    end
    for _, one in ipairs(own) do
        if not named[key(one)] then add(one) end
    end
    -- Pages first, then notes, each in the order met.
    local ordered = {}
    for _, kind in ipairs({ 'page', 'note' }) do
        for _, one in ipairs(list) do
            if one.kind == kind and not named[key(one)] then ordered[#ordered + 1] = one end
        end
    end
    for _, one in ipairs(ordered) do named[key(one)] = true end
    if keeps then writeNamed(frame, named) end
    return frame:preprocess('<div style="display:flex;flex-wrap:wrap;gap:.3rem .6rem;align-items:center;' ..
        'margin:.3rem 0;padding:.35rem .6rem;border:1px solid var(--accent-0);border-left-width:6px;' ..
        'border-radius:3px;background:var(--base-2);font-size:.8rem;line-height:1.4;clear:both">' ..
        '<span style="flex:none;padding:.05rem .4rem;border:1px solid var(--accent-0);border-radius:3px;' ..
        'background:var(--accent-3);font-size:.7rem;font-weight:bold;letter-spacing:.06em">DATA</span>' ..
        '<div style="flex:1 1 11rem;min-width:0">Drawn from game data, so an edit to its tables or infobox ' ..
        'does not stay.&#32;' .. sentence(frame, ordered):gsub('^ ', '') ..
        ' A wrong value: put {{tl|Outdated}} at the top and tell us on Discord. [[Help:Bot Data]]</div></div>')
end

return p
