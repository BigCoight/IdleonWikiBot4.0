local p = {}

-- How many rows of a Cargo table match, as a plain number.
--
-- A `#cargo_query` shows its result but hands another parser function a
-- placeholder, so `{{#ifexpr:}}` cannot test it. This returns the number itself.
--
--   {{#ifexpr:{{#invoke:CargoCount|count|table=QuestData|where=NpcKey='Bellows'}} > 0|...}}

function p.count(frame)
    local args = frame.args
    local rows = mw.ext.cargo.query(args.table or '', 'COUNT(*)=n',
        { where = args.where or '', limit = 1 })
    return tostring((rows[1] and tonumber(rows[1].n)) or 0)
end

return p
