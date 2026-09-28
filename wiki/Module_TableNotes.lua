-- Names the notes pages {{TableNotes}} points to, however many an article has.
--
-- {{TableNotes|Skill Mastery|Sailing|...}} passes one name per notes page: the
-- page's title without "Data:" and " Notes". p.pages writes them as links,
-- joined as a sentence ("A, B and C"), and the words that follow the list.
--
-- This module is presentation and safe to edit.

local p = {}

function p.pages(frame)
    local links = {}
    for _, name in ipairs(frame:getParent().args) do
        name = mw.text.trim(name)
        if name ~= '' then links[#links + 1] = '[[Data:' .. name .. ' Notes]]' end
    end
    if #links == 0 then
        return '<span class="error">TableNotes needs the name of a notes page</span>'
    end
    if #links == 1 then return links[1] .. ', which says' end
    return table.concat(links, ', ', 1, #links - 1) .. ' and ' .. links[#links] .. '; each says'
end

return p
