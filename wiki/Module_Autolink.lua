-- Puts the wiki's links into text the bot publishes.
--
-- The bot publishes the game's own words. The game writes "unlocked in
-- Sailing!" with no link in it, because the game has never heard of this wiki.
-- This puts the link in when the page is drawn, so the sentence stays the
-- game's and the links stay the wiki's.
--
-- THE TERMS ARE NOT IN HERE. They are rows of the AutolinkTerms Cargo table,
-- written in plain wikitext on Data:Autolink with {{AutolinkTerm|...}}. Adding
-- a word is adding a line there; nobody has to edit Lua to change what links.
-- This module is mechanism only.
--
-- HOW A TERM IS MATCHED
--   * Longest first, so 'Royal Guardian' wins over 'Royal'.
--   * Whole words only: 'Sigil' does not match inside 'Sigils'.
--   * The FIRST occurrence in a sentence, once. Linking the same word four
--     times in one cell is what the style guide tells people not to do by hand.
--   * Never inside an existing [[link]], and a term somebody has linked by hand
--     counts as already done wherever it sits -- their link is the one that
--     stands.

local p = {}

-- The term list, read once and kept for the rest of the page. A table drawn
-- from this asks per cell, and a page of ten tables is a hundred and more
-- asks for a list that cannot have changed between them.
local terms, order

local function load()
    if terms then return end
    terms, order = {}, {}
    local ok, rows = pcall(mw.ext.cargo.query, 'AutolinkTerms',
        'Term,Target', { where = "Hide='' OR Hide IS NULL", limit = '500' })
    if not ok or not rows then return end
    for _, row in ipairs(rows) do
        local term = row.Term
        if term and term ~= '' then
            local target = row.Target
            if target == nil or target == '' then target = term end
            terms[term] = target
            order[#order + 1] = term
        end
    end
    table.sort(order, function(a, b)
        if #a ~= #b then return #a > #b end
        return a < b
    end)
end

local function isWord(char)
    return char ~= nil and char ~= '' and char:match('[%w]') ~= nil
end

-- One stretch of text with no [[link]] in it.
local function linkPlain(chunk, done)
    local out, at = {}, 1
    while at <= #chunk do
        local hit = false
        for _, term in ipairs(order) do
            if not done[term] and chunk:sub(at, at + #term - 1) == term then
                local before = at == 1 or not isWord(chunk:sub(at - 1, at - 1))
                local after = not isWord(chunk:sub(at + #term, at + #term))
                if before and after then
                    done[term] = true
                    local target = terms[term]
                    if target == term then
                        out[#out + 1] = '[[' .. term .. ']]'
                    else
                        out[#out + 1] = '[[' .. target .. '|' .. term .. ']]'
                    end
                    at = at + #term
                    hit = true
                    break
                end
            end
        end
        if not hit then
            out[#out + 1] = chunk:sub(at, at)
            at = at + 1
        end
    end
    return table.concat(out)
end

-- A term inside a link somebody already wrote counts as done. Without this, a
-- sentence that links Farming by hand and says Farming again gets a second
-- link, which is what 'first occurrence only' exists to stop -- and the
-- hand-written one is the one that should stand.
local function claim(chunk, done)
    for _, term in ipairs(order) do
        if not done[term] and chunk:find(term, 1, true) then
            done[term] = true
        end
    end
end

-- The text with links put in. Anything already linked is stepped over whole.
function p.text(frame)
    load()
    local said = frame.args[1] or frame.args.text or ''
    if #order == 0 then return said end

    local done, out, at = {}, {}, 1
    -- Two passes: what is already linked claims its term first, wherever it
    -- sits, so a hand-written link later in the sentence still beats an
    -- automatic one earlier.
    local scan = 1
    while true do
        local from, to = said:find('%[%[.-%]%]', scan)
        if not from then break end
        claim(said:sub(from, to), done)
        scan = to + 1
    end
    while true do
        local from, to = said:find('%[%[.-%]%]', at)
        if not from then
            out[#out + 1] = linkPlain(said:sub(at), done)
            break
        end
        out[#out + 1] = linkPlain(said:sub(at, from - 1), done)
        out[#out + 1] = said:sub(from, to)
        at = to + 1
    end
    return table.concat(out)
end

-- How many terms are linking, for a page that wants to say.
function p.count()
    load()
    return #order
end

return p
