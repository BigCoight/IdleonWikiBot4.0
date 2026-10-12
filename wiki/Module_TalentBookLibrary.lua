-- Module:TalentBookLibrary: writes the figures of Module:TalentBookLibrary/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the figures,
-- and nothing about how they read. This module is the wiki's, and IdleonWikiBot
-- never rewrites it.
--
-- {{#invoke:TalentBookLibrary|figure|least.total}} writes one figure, named by
-- its path in the data page's `levels` values (least.sources.gem.times,
-- most.winner.most, ...).

local T = require('Module:GameTable')

local p = T.subject('TalentBookLibrary', {})

function p.figure(frame)
    local path = mw.text.trim(frame.args[1] or '')
    local value = T.values('TalentBookLibrary', 'levels')
    for key in mw.text.gsplit(path, '.', true) do
        value = type(value) == 'table' and value[key] or nil
    end
    if type(value) ~= 'number' then
        return '<strong class="error">Module:TalentBookLibrary: no figure "' .. mw.text.nowiki(path) .. '"</strong>'
    end
    return frame:preprocess('{{Numdisplay|' .. value .. '}}')
end

return p
