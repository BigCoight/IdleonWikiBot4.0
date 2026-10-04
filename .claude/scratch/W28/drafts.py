"""W28's Part 1 drafts: each page's live text with W28's changes, as exact replacements.

Reads the live copies `fetch_live.py` saved in `live/` (the newest revision of
each), applies each replacement (every one must match exactly once, so a page
that moved stops the build), and writes `drafts/<stem>.<base revid>.lua`.
Nothing is sent to the wiki.

    python .claude/scratch/W28/drafts.py [--kind N]

``--kind N`` builds `kind<N>.py`'s replacements instead of the first kind's.
"""

from __future__ import annotations

import importlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIVE = HERE / "live"
DRAFTS = HERE / "drafts"

# --- Module:GameTable -------------------------------------------------------

GT_LEVEL_OLD = """                for span in cell:gmatch('<span class="gt%-per"[^>]*>') do
                    if not span:find('data-counter=', 1, true) then fill = true end
                end
"""
GT_LEVEL_NEW = """                for span in cell:gmatch('<span class="gt%-per"[^>]*>') do
                    if not span:find('data-counter=', 1, true) then fill = true end
                end
                if cell:find('<span class="gt-calc-cost"', 1, true) then fill = true end
"""

GT_FUNCS_AT = """--- `+{% Build Rate` with 10 per level: `+{10 per level}% Build Rate`, written by
"""
GT_FUNCS = """--- A value for an HTML attribute: quotes, angle brackets and ampersands escaped.
local function attribute(text)
    return mw.text.encode(tostring(text), '<>&"')
end

--- Cost lines a row's level box drives (the GameCalculator gadget): the next
--- level's cost, the cost spent to reach the level and the cost from it to the
--- most levels, each from the row's cost formula on L (the bot's `costFormula`,
--- in the gadget's language). Until a level is typed the block shows `today`,
--- the row's own cost text; without the gadget the lines stay hidden.
---   formula  the cost of the next level at level L (required)
---   max      the most levels: no "To max" line without one
---   format   how a cost is written: 'game' (the ladder), 'full' (commas) or
---            'coins' (the game's coins), as the row's own cost column writes it
---   today    the row's cost text while no level is typed
---   note     a line under the costs ('Before discounts')
function p.costs(spec)
    local function line(label, what)
        return "<span class=\\"gt-calc-line\\" style=\\"display:block\\">'''" .. label .. ":''' " ..
            '<span class="gt-calc-cost" style="display:inline" data-cost-what="' ..
            what .. '" data-cost-formula="' .. attribute(spec.formula) .. '"' ..
            (spec.max and (' data-cost-max="' .. string.format('%d', spec.max) .. '"') or '') ..
            ' data-cost-format="' .. (spec.format or 'game') .. '"></span></span>'
    end
    local lines = { line('Next Level', 'next'), line('Spent', 'spent') }
    if spec.max then lines[#lines + 1] = line('To Max', 'tomax') end
    if spec.note then lines[#lines + 1] = '<small style="display:block">' .. spec.note .. '</small>' end
    -- Not gt-cost or gt-costs: those are the card foot's own classes (Template:GameTable/styles.css).
    return '<span class="gt-calc-block"><span class="gt-calc-today">' .. (spec.today or '') .. '</span>' ..
        '<span class="gt-calc-lines" style="display:none">' .. table.concat(lines) .. '</span></span>'
end

--- A box over a per-level table (the GameCalculator gadget): a number N, and each
--- output at N from its formula on L (the bot's, in the gadget's language), past
--- the listed rows too. Adds the gadget's category, which loads it.
---   name     the table's name: the box is at<name>, its outputs at<name>_<n>
---   label    the box's label ('Showdown')
---   min      the least N (default 1)
---   outputs  a list of { label, formula, format ('game', 'full', 'coins' or
---            'pick'), choices (pick: the texts by index) }
function p.atLevel(spec)
    local box = 'at' .. tostring(spec.name):gsub('[^%w_]', '_')
    -- Each part an inline block, so a narrow screen wraps between parts, never inside one.
    local part = '<span style="display:inline-block;margin:0 1em 0.25em 0">'
    local out = { '<div class="gt-at gtc-container" style="margin:0.5em 0">',
        part .. "<span class=\\"gt-level\\">'''" .. spec.label .. "''' <span class=\\"gtc-field\\" id=\\"gtc-field-" .. box ..
        '" data-calculator-type="number" data-calculator-placeholder="N" data-calculator-min="' ..
        string.format('%d', spec.min or 1) .. '" data-calculator-size="6"' ..
        ' style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4"></span></span></span>' }
    for at, output in ipairs(spec.outputs) do
        local choices = output.choices and (' data-calculator-choices="' .. attribute(mw.text.jsonEncode(output.choices)) .. '"') or ''
        out[#out + 1] = part .. "'''" .. output.label .. ":''' <span class=\\"gtc-field\\" id=\\"gtc-field-" .. box .. '_' .. at ..
            '" data-calculator-type="plain" data-calculator-formula="atlevel(' .. box .. ', ' .. attribute(output.formula) ..
            ')" data-calculator-format="' .. (output.format or 'game') .. '"' .. choices .. '></span></span>'
    end
    out[#out + 1] = '</div>[[Category:Pages using gadget GameCalculator]]'
    return table.concat(out)
end

"""

# --- Module:UpgradeVault ----------------------------------------------------

UV_ROW_OLD = """        rows[#rows + 1] = { key = one.name, line = one.mastery and HIGHLIGHT[one.mastery] or nil, cells = {
            upgrade = '[[File:Upgrade_Vault_' .. name .. '.png|link=]]<br><h6>' .. name,
            bonus = bonus(one),
            cost = cost(one),
"""
UV_ROW_NEW = """        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel,
            line = one.mastery and HIGHLIGHT[one.mastery] or nil, cells = {
            upgrade = '[[File:Upgrade_Vault_' .. name .. '.png|link=]]<br><h6>' .. name,
            bonus = bonus(one),
            -- Typed a level, the cost shows as the game prices it there: the
            -- bot's formula, in coins, before the player's discounts.
            cost = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel, format = 'coins',
                today = cost(one), note = 'Before discounts.' }) or cost(one),
"""

# --- Module:Arcade ----------------------------------------------------------

AR_ALL_OLD = """    local drawn = {}
    for _, row in ipairs(rows) do
"""
AR_ALL_NEW = """    -- The bot's own row for each bonus, by its order: the curve its level box
    -- fills the bonus from, and the formula its costs are priced by.
    local byOrder = {}
    for _, one in ipairs(data.bonuses or {}) do byOrder[one.order] = one end
    local PerLevel = require('Module:PerLevel')

    local drawn = {}
    for _, row in ipairs(rows) do
"""
AR_CELLS_OLD = """            drawn[#drawn + 1] = { key = tostring(row.Ordering), cells = {
                bonus = '{{Icons|Gold Ball Shop ' .. tostring(row.Ordering) .. '|text=' .. tostring(row.Bonus or '') .. '}}',
                most = most, cost = commas(row.CostToMax),
                buying = buying[tonumber(row.Ordering)] and 'Purchasable' or '',
            } }
"""
AR_CELLS_NEW = """            local one = byOrder[tonumber(row.Ordering)] or {}
            -- The game's sentence with its mark filled by the curve: +{1 per level} Base Damage.
            local effect = one.curve and tostring(one.effect or ''):gsub('{', function()
                return PerLevel.text(one.curve)
            end, 1) or ''
            -- Typed a level, the costs show under the bonus, so a narrow screen reads
            -- the box, the bonus and its costs without scrolling the table sideways.
            if one.costFormula then
                effect = effect .. T.costs({ formula = one.costFormula, max = one.maxLevel, format = 'full',
                    note = 'Before the Gold Ball Stamp.' })
            end
            drawn[#drawn + 1] = { key = tostring(row.Ordering), maxLevel = one.maxLevel, cells = {
                bonus = '{{Icons|Gold Ball Shop ' .. tostring(row.Ordering) .. '|text=' .. tostring(row.Bonus or '') .. '}}',
                effect = effect,
                most = most, cost = commas(row.CostToMax),
                buying = buying[tonumber(row.Ordering)] and 'Purchasable' or '',
            } }
"""
AR_COLS_OLD = """            { id = 'bonus', head = ' Bonus ' }, { id = 'most', head = ' Max Bonus ' },
            { id = 'cost', head = ' Cost to Max ' }, { id = 'buying', head = ' ' } } })
"""
AR_COLS_NEW = """            { id = 'bonus', head = ' Bonus ' }, { id = 'effect', head = ' Effect ' }, { id = 'most', head = ' Max Bonus ' },
            { id = 'cost', head = ' Cost to Max ' }, { id = 'buying', head = ' ' } } })
"""

# --- Module:Bosses ----------------------------------------------------------

BO_OLD = """    return T.draw(frame, { name = 'showdowns', class = 'wikitable mw-collapsible mw-collapsed',
        caption = string.format('The first %s showdowns', #showdowns.rows), rows = rows, columns = {
            { id = 'showdown', head = 'Showdown' }, { id = 'health', head = 'Health' }, { id = 'reward', head = 'Reward' } } })
"""
BO_NEW = """    -- Any showdown from the bot's formulas, past the listed rows too.
    local box = ''
    if showdowns.healthFormula and showdowns.rewardFormula and showdowns.rewards then
        local rewards = {}
        for _, one in ipairs(showdowns.rewards) do rewards[#rewards + 1] = one or '' end
        box = T.atLevel({ name = 'showdowns', label = 'Showdown', outputs = {
            { label = 'Health', formula = showdowns.healthFormula },
            { label = 'Reward', formula = showdowns.rewardFormula, format = 'pick', choices = rewards } } })
    end
    -- #rows is 0 on mw.loadJsonData's read-only table: the rows drawn are counted.
    return box .. T.draw(frame, { name = 'showdowns', class = 'wikitable mw-collapsible mw-collapsed',
        caption = string.format('The first %d showdowns', #rows), rows = rows, columns = {
            { id = 'showdown', head = 'Showdown' }, { id = 'health', head = 'Health' }, { id = 'reward', head = 'Reward' } } })
"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:GameTable": [(GT_LEVEL_OLD, GT_LEVEL_NEW), (GT_FUNCS_AT, GT_FUNCS + GT_FUNCS_AT)],
    "Module:UpgradeVault": [(UV_ROW_OLD, UV_ROW_NEW)],
    "Module:Arcade": [(AR_ALL_OLD, AR_ALL_NEW), (AR_CELLS_OLD, AR_CELLS_NEW), (AR_COLS_OLD, AR_COLS_NEW)],
    "Module:Bosses": [(BO_OLD, BO_NEW)],
}


def newest(title: str) -> tuple[int, Path]:
    """The newest live copy of ``title`` in live/, and its revid."""
    stem = title.replace(":", "_").replace("/", "_").replace(" ", "_")
    found = [(int(m.group(1)), path) for path in LIVE.glob(f"{stem}.*.txt")
             if (m := re.fullmatch(re.escape(stem) + r"\.(\d+)\.txt", path.name))]
    if not found:
        raise SystemExit(f"no live copy of {title}: run fetch_live.py")
    return max(found)


def kind() -> dict[str, list[tuple[str, str]]]:
    """The replacements of the kind named on the command line (the first by default)."""
    if "--kind" in sys.argv:
        sys.path.insert(0, str(HERE))
        kind = importlib.import_module("kind" + sys.argv[sys.argv.index("--kind") + 1])
        return dict(kind.DRAFTS_BY_TITLE)
    return DRAFTS_BY_TITLE


def main() -> None:
    DRAFTS.mkdir(exist_ok=True)
    for title, replacements in kind().items():
        revid, path = newest(title)
        text = path.read_text(encoding="utf-8")
        for old, new in replacements:
            if text.count(old) != 1:
                sys.exit(f"{title} {revid} does not hold this exactly once:\n{old}")
            text = text.replace(old, new, 1)
        stem = title.replace(":", "_").replace("/", "_").replace(" ", "_")
        out = DRAFTS / f"{stem}.{revid}.lua"
        out.write_text(text, encoding="utf-8", newline="\n")
        print(out.name, len(text))


if __name__ == "__main__":
    main()
