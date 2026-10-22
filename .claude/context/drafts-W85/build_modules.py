"""Module drafts for the Arcade buckets, Arcade sources and world locks, built on the live text."""


def patch(name, pairs):
    live = open(f"live-{name}.txt", encoding="utf-8").read()
    text = live
    for old, new in pairs:
        assert text.count(old) == 1, (name, old[:70])
        text = text.replace(old, new, 1)
    open(f"draft-{name}.txt", "w", encoding="utf-8").write(text)
    print(name, len(live), "->", len(text))


patch("Module_Worlds", [
(r"""function p.area(frame)
    local asked = mw.text.trim(frame.args.Area or '')
    local found = Area.find(asked)
    local area = found and found.name or asked
    local notes, worshipNotes = loaded()
    return frame:preprocess(table.concat(rows(area, notes, worshipNotes), '\n'))
end""",
r"""-- The characters each area's entrance waits for: a locked map's first exit
-- (Module:PortalRequirements' `characters`) leads to its `characters_to`, or to
-- its one exit. An exit back to the map itself leads nowhere and is no lock.
local locked
local function locks()
    if locked then return locked end
    locked = {}
    for _, one in ipairs(T.rows('PortalRequirements', 'world')) do
        local count = tonumber(one.characters)
        local leads = {}
        for _, lead in ipairs(one.leads or {}) do leads[#leads + 1] = lead end
        local to = one.characters_to or (#leads == 1 and leads[1]) or nil
        if count and count > 1 and to and to ~= one.area then locked[to] = count end
    end
    return locked
end

function p.area(frame)
    local asked = mw.text.trim(frame.args.Area or '')
    local found = Area.find(asked)
    local area = found and found.name or asked
    local notes, worshipNotes = loaded()
    local out = rows(area, notes, worshipNotes)
    local count = locks()[area]
    if count then
        out[#out + 1] = "|-\n|colspan='3'|Portal Requirement must be met on the previous map with {{Numdisplay|" ..
            count .. "}} characters to enter this map"
    end
    return frame:preprocess(table.concat(out, '\n'))
end"""),
])

patch("Module_Arcade", [
(r"""            local picture = '[[File:Arcade Reward ' .. reward.picture .. '.png]]'
""",
r"""            local picture = '[[File:Arcade Reward ' .. reward.picture .. '.png]]'
            -- Where the bucket's panel says another chance than its code draws, or omits the reward.
            local said = reward.panelNote and ('<br><small>' .. reward.panelNote .. '</small>') or ''
"""),
(r"""                        amount = T.amount(one.count), reward = picture .. '{{ItemDisplay|' .. one.item .. '}}',
                        chance = T.chance(reward.chance * one.share),""",
r"""                        amount = T.amount(one.count), reward = picture .. '{{ItemDisplay|' .. one.item .. '}}',
                        chance = T.chance(reward.chance * one.share) .. said,"""),
(r"""                    amount = amount(reward.amount), reward = picture .. ' ' .. name, chance = T.chance(reward.chance),""",
r"""                    amount = amount(reward.amount), reward = picture .. ' ' .. name, chance = T.chance(reward.chance) .. said,"""),
(r"""        tabs[#tabs + 1] = (named.name or ('Bucket ' .. (bucket.tier + 1))) .. '=\n[[File:Arcade Bucket ' ..""",
r"""        tabs[#tabs + 1] = (named.name or bucket.name or ('Bucket ' .. (bucket.tier + 1))) .. '=\n[[File:Arcade Bucket ' .."""),
])

patch("Module_ItemSources", [
(r"""local LINKED = { Drop = true, TaskUnlock = true, EventBox = true, ItemUse = true,
    RandomEvent = true, CardPack = true, ObolCombining = true }
""",
r"""local LINKED = { Drop = true, TaskUnlock = true, EventBox = true, ItemUse = true,
    RandomEvent = true, CardPack = true, ObolCombining = true }

-- Kinds whose `SourceName` only says which part of the kind's page: an Arcade
-- prize's bucket. The kind's page stays the link: `[[Arcade]] (Dementia)`.
local QUALIFIED = { Arcade = true }
"""),
(r"""    if LINKED[one.Kind] and name ~= '' then
        return '[[' .. name .. ']]'
    end""",
r"""    if LINKED[one.Kind] and name ~= '' then
        return '[[' .. name .. ']]'
    end
    if QUALIFIED[one.Kind] and name ~= '' and KIND_PAGE[one.Kind] then
        return '[[' .. KIND_PAGE[one.Kind] .. ']] (' .. name .. ')'
    end"""),
])

patch("Module_Bonuses", [
(r"""for n = 1, 7 do ICONS['World ' .. n] = 'Quest Icon World' .. n end""",
r"""-- The world icons are the game's pixels enlarged by whole pixels: drawn at their own size, they stay sharp.
local NATIVE = {}
for n = 1, 7 do
    ICONS['World ' .. n] = 'World ' .. n .. ' Text Icon'
    NATIVE['World ' .. n] = true
end"""),
(r"""        local icon = section.icon and ('[[File:' .. section.icon .. '.png|24px|link=]] ') or ''""",
r"""        local icon = section.icon and
            ('[[File:' .. section.icon .. '.png|' .. (NATIVE[section.label] and '' or '24px|') .. 'link=]] ') or ''"""),
])

patch("Module_Divinity", [
(r"""-- An article draws a table with {{#invoke:Divinity|<table>}}. The tables: styles, offerings, links, blessings, divines (each god's links and blessing in one card).""",
r"""-- An article draws a table with {{#invoke:Divinity|<table>}}. The tables: styles, offerings, links, blessings, divines (each god's links and blessing in one card).
-- {{#invoke:Divinity|godRanks}} draws the bonuses God Rank scales as a list."""),
(r"""return T.subject('Divinity', layout)""",
r"""local p = T.subject('Divinity', layout)

-- Every bonus the game scales by God Rank, one line each: where it comes from,
-- then what each rank adds. A source the data names nowhere is Divinity's own.
function p.godRanks(frame)
    local out = {}
    for _, one in ipairs(T.rows('Divinity', 'godRanks')) do
        local per = (one.past or 0) > 0 and (' per God Rank above ' .. one.past) or ' per God Rank'
        local says
        if one.gods then
            local gods = {}
            for _, god in ipairs(one.gods) do gods[#gods + 1] = '[[' .. god .. ']]' end
            says = '{1 + {{Numdisplay|' .. one.perRank .. '}}' .. per .. '}x higher Blessing bonus for ' ..
                table.concat(gods, ', ')
        elseif one.form == 'power' then
            says = '{1 + its bonus}x ' .. one.stat .. per .. ', multiplied together'
        elseif one.perRank then
            says = '+{{Numdisplay|' .. one.perRank .. '}}% ' .. one.stat .. per
        else
            says = '+% ' .. one.stat .. per
        end
        local from = 'Innate'
        if one.name then
            from = one.system ~= one.name and ('[[' .. one.page .. '|' .. one.system .. ']]: ' .. one.name)
                or ('[[' .. one.page .. '|' .. one.name .. ']]')
        end
        out[#out + 1] = '* ' .. from .. ' &ndash; ' .. says ..
            (one.note and ('<br><small>' .. one.note .. '</small>') or '')
    end
    return frame:preprocess(table.concat(out, '\n'))
end

return p"""),
])
