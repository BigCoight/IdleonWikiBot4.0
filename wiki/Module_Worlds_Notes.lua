-- The wiki's notes for Module:Worlds, parsed: Data:Worlds Notes (each area row's
-- own words) and Data:Worship Notes (the totems' names). Module:Worlds loads this
-- with mw.loadData, which runs it once per page and keeps what it returns, so a
-- page drawing every area reads each notes page once.

local Notes = require('Module:Notes')

return {
    worlds = Notes.read('Data:Worlds Notes', 'TableNote'),
    worship = Notes.read('Data:Worship Notes', 'TableNote'),
}
