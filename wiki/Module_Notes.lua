-- Reads an editor-kept notes page for a module that draws a table from data.
--
-- A notes page (Data:X Notes) is one template call per note, which is what
-- editors already type:
--
--     {{SkillMasteryNote|Mining|300|note=(''P'')}}
--
-- The page's text is the storage. A module reads it with p.read, which returns
-- every call to the named template on the page, in page order, with its
-- arguments. Nothing is stored anywhere else: no Cargo table, no refill.
--
-- mw.title:getContent() records the notes page as a transclusion of the page
-- being drawn, so saving the notes page refreshes every page that reads it, as
-- editing a template does.
--
-- Rules the reader keeps:
-- * [[...]] and {{...}} inside an argument are kept whole, so the | inside a
--   link or a template does not end the argument.
-- * Named arguments and positional ones are trimmed, as MediaWiki trims named
--   arguments.
-- * Text inside <!-- -->, <pre> or <nowiki> is ignored, so a commented-out
--   line or an example the page shows is not read.
-- * A call that does not close before the next call to the same template is
--   not read, and is reported in `problems` with the line it starts on. The
--   rest of the page is still read.

local p = {}

-- The template's name as a pattern that accepts either case of its first
-- letter and a space or an underscore between words, as MediaWiki does.
local function name_pattern(name)
    local first, rest = name:sub(1, 1), name:sub(2)
    local escaped = rest:gsub('[%^%$%(%)%%%.%[%]%*%+%-%?]', '%%%0'):gsub('[ _]', '[ _]')
    return '{{%s*[' .. first:upper() .. first:lower() .. ']' .. escaped .. '%s*([|}])'
end

-- The arguments of one call's body (the text between the name and the closing
-- }}), split at the | characters that are not inside [[ ]] or {{ }}.
local function split(body)
    local parts, depth_link, depth_tpl, start, i = {}, 0, 0, 1, 1
    local n = #body
    while i <= n do
        local two = body:sub(i, i + 1)
        if two == '{{' then
            depth_tpl = depth_tpl + 1; i = i + 2
        elseif two == '}}' and depth_tpl > 0 then
            depth_tpl = depth_tpl - 1; i = i + 2
        elseif two == '[[' then
            depth_link = depth_link + 1; i = i + 2
        elseif two == ']]' and depth_link > 0 then
            depth_link = depth_link - 1; i = i + 2
        elseif body:sub(i, i) == '|' and depth_link == 0 and depth_tpl == 0 then
            parts[#parts + 1] = body:sub(start, i - 1)
            start = i + 1; i = i + 1
        else
            i = i + 1
        end
    end
    parts[#parts + 1] = body:sub(start)
    return parts
end

-- The end of the call whose body starts at `from`: the index of its closing
-- }}, or nil if it has none.
local function closing(text, from)
    local depth, i, n = 0, from, #text
    while i <= n do
        local two = text:sub(i, i + 1)
        if two == '{{' then
            depth = depth + 1; i = i + 2
        elseif two == '}}' then
            if depth == 0 then return i end
            depth = depth - 1; i = i + 2
        else
            i = i + 1
        end
    end
    return nil
end

local function trim(s)
    return (s:gsub('^%s+', ''):gsub('%s+$', ''))
end

local function line_at(text, index)
    local _, count = text:sub(1, index):gsub('\n', '')
    return count + 1
end

-- Every call to `template` on the page `title`.
--
-- Returns a table:
--   notes     a list, in page order, of { args = {positional and named}, line = n }
--   problems  a list of strings, one per call that could not be read
--   exists    whether the notes page exists
function p.read(title, template)
    local result = { notes = {}, problems = {}, exists = false }
    local page = mw.title.new(title)
    local text = page and page:getContent()
    if not text then return result end
    result.exists = true
    -- Comments, and the examples a notes page shows in <pre> or <nowiki>, are
    -- blanked rather than removed, so line numbers still match.
    local function blank(c) return (c:gsub('[^\n]', ' ')) end
    text = text:gsub('<!%-%-.-%-%->', blank)
    text = text:gsub('<[Pp][Rr][Ee][^>]*>.-</[Pp][Rr][Ee]>', blank)
    text = text:gsub('<[Nn][Oo][Ww][Ii][Kk][Ii]>.-</[Nn][Oo][Ww][Ii][Kk][Ii]>', blank)

    local pattern = name_pattern(template)
    local at = 1
    while true do
        local s, e, after = text:find(pattern, at)
        if not s then break end
        local body_start = (after == '|') and (e + 1) or e
        local stop = closing(text, body_start)
        -- A call closes before the next call to the same template begins;
        -- otherwise one missing }} would swallow every note after it.
        local next_call = text:find(pattern, e + 1)
        if stop and next_call and next_call < stop then stop = nil end
        if after == '}' then
            -- `{{Template}}` with no arguments: nothing to attach.
            at = e + 1
        elseif not stop then
            result.problems[#result.problems + 1] =
                'line ' .. line_at(text, s) .. ': a ' .. template .. ' call has no closing braces'
            at = e + 1
        else
            local args, position = {}, 0
            for _, part in ipairs(split(text:sub(body_start, stop - 1))) do
                local key, value = part:match('^%s*([^=|%[%]{}]-)%s*=(.*)$')
                if key and key ~= '' then
                    args[key] = trim(value)
                else
                    position = position + 1
                    args[position] = trim(part)
                end
            end
            result.notes[#result.notes + 1] = { args = args, line = line_at(text, s) }
            at = stop + 2
        end
    end
    return result
end

return p
