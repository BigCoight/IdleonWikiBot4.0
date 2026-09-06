-- Puts the wiki's links into text the bot publishes.
--
-- The bot publishes the game's own words. The game writes "unlocked in
-- Sailing!" with no link in it, because the game has never heard of this wiki.
-- This module puts the link in at render time, so the sentence stays the game's
-- and the links stay the wiki's.
--
-- IT IS SAFE TO EDIT. The bot never writes this page. Adding a term here makes
-- it link everywhere the bot's text mentions it -- on spelunking, the tome,
-- quests, anything that pipes its text through {{Autolink}}.
--
-- HOW A TERM IS MATCHED
--   * Longest first, so 'Royal Guardian' wins over 'Royal'.
--   * Whole words only: 'Sigil' does not match inside 'Sigils'.
--   * The FIRST occurrence in a sentence, once. Linking the same word four
--     times in one cell is what the wiki's own style guide tells people not to
--     do by hand.
--   * Never inside an existing [[link]]. Text somebody has already linked is
--     left exactly as they wrote it.
--
-- CANDIDATES NOT ENABLED, and why. These are phrases the bot found in its own
-- text that are also the exact title of an article -- a match of spelling, not
-- of meaning, which is why a person decides:
--   Exotic   -- only ever appears inside 'Exotic Market', which is not an
--               article. Linking half a name is worse than linking none of it.
--   Royal    -- only ever appears inside 'Royal Guardians', which is enabled.
--   Sigil    -- appears in 'Sigil Syrup', which is not the Sigils page.
--   Statue   -- 'Statues' is enabled; the singular appears in other senses.
--   Lore     -- 'Lore Journal', 'Lore Boss'. Not that article.
--   Gallery  -- matched once and reads like a false friend. Check before use.

local p = {}

-- [what appears in the text] = [the page it should point at]
local terms = {
    ['Royal Guardian'] = 'Royal Guardian',
    ['Drop Rate']      = 'Drop Rate',
    ['Spelunking']     = 'Spelunking',
    ['Superbits']      = 'Superbits',
    ['Kattlekruk']     = 'Kattlekruk',
    ['Research']       = 'Research',
    ['Alchemy']        = 'Alchemy',
    ['Cooking']        = 'Cooking',
    ['Farming']        = 'Farming',
    ['Sailing']        = 'Sailing',
    ['Gaming']         = 'Gaming',
    ['Sigils']         = 'Sigils',
    ['Statues']        = 'Statues',
    ['Palette']        = 'Palette',
    ['Gemshop']        = 'Gemshop',
}

-- Longest first. Built once, when the module loads.
local order = {}
for term in pairs(terms) do order[#order + 1] = term end
table.sort(order, function(a, b)
    if #a ~= #b then return #a > #b end
    return a < b
end)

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
-- link, which is the thing 'first occurrence only' exists to stop -- and the
-- hand-written one is the one that should stand.
local function alreadyLinked(chunk, done)
    for _, term in ipairs(order) do
        if not done[term] and chunk:find(term, 1, true) then
            done[term] = true
        end
    end
end

-- The text with links put in. Anything already linked is stepped over whole.
function p.text(frame)
    local said = frame.args[1] or frame.args.text or ''
    local done, out, at = {}, {}, 1
    -- Two passes: what is already linked is claimed first, wherever it sits, so
    -- a hand-written link later in the sentence still wins over an automatic
    -- one earlier.
    local scan = 1
    while true do
        local from, to = said:find('%[%[.-%]%]', scan)
        if not from then break end
        alreadyLinked(said:sub(from, to), done)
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

-- How many terms the map holds, for a page that wants to say.
function p.count()
    return #order
end

return p
