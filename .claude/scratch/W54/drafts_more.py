"""The drafts beside Module:Talent's: each page's replacements on its live text (see drafts.py)."""

WORLDS = [
    ("""            local named = (worshipNotes[tostring(at)] or {}).totem
            out[#out + 1] = { kind = 'totem', name = named or ('Totem ' .. at), soul = one.soul }""",
     """            local named = (worshipNotes[tostring(at)] or {}).totem
            local game = one.name ~= nil and one.name ~= '' and one.name or nil
            out[#out + 1] = { kind = 'totem', name = named or game or ('Totem ' .. at), soul = one.soul,
                file = not named and one.file or nil }"""),
    ("""        return name, { img = '[[File:' .. name .. ' Totem.gif]]', name = '[[Worship|' .. name .. ']]',""",
     """        return name, { img = '[[File:' .. (one.file or (name .. ' Totem.gif')) .. ']]', name = '[[Worship|' .. name .. ']]',"""),
    ("""        local key, cells = byRule(area, feature)
""",
     """        local key, cells = byRule(area, feature)
        -- The wiki's picture where the rule names another file or none (the data's file, link, noPicture).
        if feature.file or feature.noPicture then
            cells = cells or {}
            cells.img = feature.noPicture and '' or
                ('[[File:' .. feature.file .. (feature.link and ('|link=' .. feature.link) or '') .. ']]')
        end
"""),
]

SKILLING = [
    ("""local named = (reader().get(name, one.id) or {}).wikiName or one.name""",
     """local named = (reader().get(name, one.id) or {}).wikiName or one.nest or one.name"""),
]

KILLROY = [
    ("""    local drops = rewardLine(offer)
    if drops then small[#small + 1] = drops end""",
     """    local drops = rewardLine(offer)
    if drops then small[#small + 1] = drops end
    if offer.weeklyLimit then small[#small + 1] = 'Sold ' .. T.amount(offer.weeklyLimit) .. ' times a week' end"""),
]

LABORATORY = [
    ("""            without_totals = true,
            under = { { kind = 'plain', noted = { note = 'after' } } },
        },
    },
}""",
     """            without_totals = true,
            under = { { kind = 'plain', noted = { note = 'after' } } },
            -- The bubbles No Bubble Left Behind levels, from the code that picks them.
            draw = function(row, drawn)
                if not row.bubbles_most then return drawn end
                return drawn .. '<br><small>' .. row.bubbles_least .. ' to ' .. row.bubbles_most
                    .. ' bubbles a day: the lowest at level ' .. row.least_level .. ' or more, below level '
                    .. '{{Numdisplay|' .. row.below_level .. '}}, among the first ' .. row.first_bubbles
                    .. ' of each cauldron (' .. row.wide_bubbles .. ' on a {{Chancedisplay|' .. row.wide_chance
                    .. '}} roll with the atom bonus)</small>'
            end,
        },
    },
}"""),
]

CAVERNS = [
    ("""        local text = given(note, 'display') or one.text
        if given(note, 'note') then text = text .. given(note, 'note') end""",
     """        local text = given(note, 'display') or (one.text .. bellMore(one.action))
        if given(note, 'note') then text = text .. given(note, 'note') end"""),
    ("""-- The Bell's four actions: picture and what each does.""",
     """-- What the game says under a Bell action: a ring's bonuses, each a level, and a clean's chance to
-- unlock a new method for each number already unlocked.
local function bellMore(action)
    if action == 0 then
        local lines = {}
        for _, one in ipairs(T.rows('Caverns', 'bellBonuses')) do lines[#lines + 1] = perLevel(one.text, one.perLevel) end
        return #lines > 0 and ('<br><small>' .. table.concat(lines, '<br>') .. '</small>') or ''
    end
    local odds = T.values('Caverns', 'values').bellOdds
    if action == 2 and odds then
        local chances, methods = {}, 0
        for _ in ipairs(T.rows('Caverns', 'bellMethods')) do methods = methods + 1 end
        for owned = 0, methods - 1 do
            chances[#chances + 1] = '{{Chancedisplay|' .. math.min(odds.base / math.max(1, odds.per * owned + 1), odds.most) .. '}}'
        end
        return '<br><small>With 0, 1, 2 … methods unlocked: ' .. table.concat(chances, ', ') .. '</small>'
    end
    return ''
end

-- The Bell's four actions: picture and what each does."""),
    ("""    for _, one in ipairs(T.values('Caverns', 'values').harp.strings) do
        local names = STRINGS[one.string] or { '?', '?' }""",
     """    local harp = T.values('Caverns', 'values').harp
    local rules, makers = harp.rules, -1
    for _, one in ipairs(harp.strings) do
        local names = STRINGS[one.string] or { '?', '?' }
        -- Each string that creates notes makes 1 / divisor of the one before; the opal string's chance
        -- falls with each opal found.
        local more = ''
        if rules and one.made and tostring(one.strum):find('^Creates') then
            makers = makers + 1
            if makers > 0 then more = ' (1/' .. math.floor(rules.divisor ^ makers) .. " of the first string's notes)" end
        elseif rules and one.made and tostring(one.strum):find('opal') then
            more = ' (× ' .. rules.opalBase .. ' for each opal found)'
        end"""),
    ("""            one.made and said(one.strum) or 'N/A', one.made and said(one.bonus, nil, true) or 'N/A',""",
     """            one.made and (said(one.strum) .. more) or 'N/A', one.made and said(one.bonus, nil, true) or 'N/A',"""),
]

POST_OFFICE = [
    ("""            field = 'no_file',
            empty = '',
            noted = { note = 'picture', table = 'boxes', key = 'name' },""",
     """            field = 'file_name',
            empty = '',"""),
]

NPC_MODULE = [
    ("""local function byName(name)""",
     """-- When the game shows an NPC: from a level, or to some classes; and the level it talks from.
function p.appears(frame)
    local name = mw.text.trim(frame.args[1] or '')
    for _, one in ipairs(data.npcs) do
        if one.name == name and one.appears then
            local shown, lines = one.appears, {}
            if shown.firstCharacterLevel then
                lines[#lines + 1] = "From the first character's class level {{Numdisplay|" .. shown.firstCharacterLevel .. '}}'
            end
            if shown.highestLevel then
                lines[#lines + 1] = 'From a character at class level {{Numdisplay|' .. shown.highestLevel .. '}}'
            end
            if shown.classes then
                local classes = {}
                for _, class in ipairs(shown.classes) do classes[#classes + 1] = '[[' .. class .. ']]' end
                lines[#lines + 1] = 'To a ' .. mw.text.listToText(classes, ', ', ' or ')
            end
            if shown.talkLevel then
                lines[#lines + 1] = 'Talks from class level {{Numdisplay|' .. shown.talkLevel .. '}}'
            end
            return frame:preprocess(table.concat(lines, '<br>'))
        end
    end
    return ''
end

local function byName(name)"""),
]

NPC_BOX = [
    ("""	<data>
		<label>Card</label>""",
     """	<data>
		<label>Shown</label>
		<default>{{#invoke:NPC|appears|{{{Name|{{PAGENAME}}}}}}}</default>
	</data>
	<data>
		<label>Card</label>"""),
    ("""* '''Card''' — cards the game hands over""",
     """* '''Shown''' — when the game shows the NPC (a level, or some classes), read by [[Module:NPC]] from [[Module:NPC/data.json]]. Hidden for every other NPC.
* '''Card''' — cards the game hands over"""),
]

MORE = {"Module:Worlds": WORLDS, "Module:Skilling": SKILLING, "Module:Killroy": KILLROY,
        "Module:Laboratory": LABORATORY, "Module:Caverns": CAVERNS, "Module:PostOffice": POST_OFFICE,
        "Module:NPC": NPC_MODULE, "Template:NPCInfobox/Box": NPC_BOX}
