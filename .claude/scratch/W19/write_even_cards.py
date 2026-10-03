"""Every card lists the same fields (an empty one as a dash) and U2 cards
draw their chips above the effect text: two patches on the live text, each
guarded by its revid."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
OLD_LOOP = """    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local cells = cellsOf(row)
            local image, body, fields = '', '', {}
            for _, column in ipairs(spec.columns) do
                local cell = cells[column.id] or ''
                if column.id ~= title and plain(cell) ~= '' or (role[column.id] == 'image' and cell ~= '') then
                    if role[column.id] == 'image' and image == '' then
                        image = cell
                    elseif role[column.id] == 'long' and body == '' then
                        body = cell
                    elseif column.id ~= title then
                        fields[#fields + 1] = { head = column.head or '', cell = cell }
                    end
                end
            end"""
NEW_LOOP = """    -- A column with a value in any row is a field on every card, an empty
    -- cell drawn as a dash, so every card lists the same fields.
    local filled = {}
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local cells = cellsOf(row)
            for _, column in ipairs(spec.columns) do
                if plain(cells[column.id]) ~= '' then filled[column.id] = true end
            end
        end
    end
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local cells = cellsOf(row)
            local image, body, fields = '', '', {}
            for _, column in ipairs(spec.columns) do
                local cell = cells[column.id] or ''
                if column.id == title then
                    -- drawn in the head
                elseif role[column.id] == 'image' then
                    if image == '' and cell ~= '' then image = cell end
                elseif role[column.id] == 'long' and body == '' then
                    if plain(cell) ~= '' then body = cell end
                elseif filled[column.id] then
                    fields[#fields + 1] = { head = column.head or '', cell = plain(cell) ~= '' and cell or '&mdash;' }
                end
            end"""
OLD_CARD = r"""                out[#out + 1] = '<div class="gtl-card">' .. head ..
                    (body ~= '' and ('<div class="gtl-body">\n' .. body .. '\n</div>') or '') ..
                    '<div class="gtl-' .. (kind == 'cards' and 'chips' or 'fields') .. '">' ..
                    table.concat(parts, '') .. '</div></div>'"""
NEW_CARD = r"""                local text = body ~= '' and ('<div class="gtl-body">\n' .. body .. '\n</div>') or ''
                local block = '<div class="gtl-' .. (kind == 'cards' and 'chips' or 'fields') .. '">' ..
                    table.concat(parts, '') .. '</div>'
                -- U2 draws its chips above the effect text, so the chips line up
                -- across a row and the text that varies comes last.
                out[#out + 1] = '<div class="gtl-card">' .. head ..
                    (kind == 'cards' and (block .. text) or (text .. block)) .. '</div>'"""
PATCHES = [
    ("Module:GameTable/sandbox", 99583, "Module_GameTable_sandbox.lua", [(OLD_LOOP, NEW_LOOP), (OLD_CARD, NEW_CARD)],
     "W19: every card lists the same fields; U2 chips above the effect"),
    ("User:BigCoight/sandbox/Table Looks/styles.css", 99582, "table_looks.css", [
        ("\tgap: 6px;\n\tmargin-top: 6px;\n\tfont-size: 0.85em;", "\tgap: 6px;\n\tmargin: 0 0 6px;\n\tfont-size: 0.85em;"),
    ], "W19: chips directly under the name"),
]

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


planned = []
for title, expected, local, edits, summary in PATCHES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} edited since {expected}: {rev(title)}")
    text = w.read(title)
    for old, new in edits:
        assert text.count(old) == 1, (title, old[:60])
        text = text.replace(old, new, 1)
    planned.append((title, expected, local, text, summary))
for title, expected, local, text, summary in planned:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved")
    w.edit(title, text, summary)
    (HERE / local).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
for page in ("Upgrade List", "Numbers Table", "Board"):
    w._call({"action": "purge", "titles": f"User:BigCoight/sandbox/Table Looks/{page}"}, post=True)
