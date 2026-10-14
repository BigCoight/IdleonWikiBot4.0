"""The module and template drafts: each built on its live text by replacements asserted to occur once.

    python .claude/scratch/W54/drafts.py [--out DIR]

Writes ``<DIR>/<title>.draft`` beside ``<title>.live`` for every page, and prints each diff. Saves nothing.
"""

from __future__ import annotations

import argparse
import difflib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
sys.path.insert(0, str(HERE))

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, (text.count(old), old[:80])
    return text.replace(old, new)


TALENT = [
    # A coded book a dream unlocks, with the chance a purchase lands in its range.
    ("""    if book.liquid then""",
     """    if book.dream then
        return book.name .. ', once Dream Cloud #' .. book.dream .. ' is done: ' .. T.chance(book.chance)
            .. ' a purchase'
    end
    if book.liquid then"""),
    # The rules the game's code applies to a talent, as lines under its text.
    ("""-- The talents that raise a talent's highest level.""",
     """-- A name the game writes in capitals (a bubble's), as a title.
local function titled(name)
    return (tostring(name):lower():gsub("(%a)([%w']*)", function(first, rest) return first:upper() .. rest end))
end

-- How the talent screen totals bonus 1 in what it counts.
local TOTALS = {
    log10 = function() return 'bonus 1 × log10 of the amount' end,
    steps = function(per) return 'bonus 1 × every ' .. amount(per) .. ' of the amount' end,
    linear = function(per) return 'bonus 1 × the amount' .. ((per and per ~= 1) and (' / ' .. amount(per)) or '') end,
    power = function() return 'bonus 1 to the power of the amount' end,
}

-- What the game's code does with a talent beyond its scaling, one line each: a bound on a bonus, how
-- long its buff lasts, the attacks its cast picks, how the talent screen totals it, the skills it
-- picks from, and the god Polytheism links.
local function rules(T, t)
    local lines = {}
    for _, one in ipairs(t.bounds or {}) do
        lines[#lines + 1] = 'Bonus ' .. one.bonus .. (one.most and (' at most ' .. amount(one.most))
            or (' at least ' .. amount(one.least)))
    end
    local buff = t.buff
    if buff and buff.seconds then
        lines[#lines + 1] = 'Lasts ' .. duration(buff.seconds) .. (buff.raisedBy and
            (', longer by {{TalentIcon|' .. buff.raisedBy .. '||y}}\\'s bonus ' .. buff.raisedBonus .. ' in percent') or '')
    elseif buff and buff.bonus then
        lines[#lines + 1] = 'Lasts bonus ' .. buff.bonus .. ' seconds'
    end
    if t.casts then
        local picks = {}
        for _, one in ipairs(t.casts) do
            picks[#picks + 1] = '{{TalentIcon|' .. one.talent .. '||y}} ' .. T.chance(one.chance)
        end
        lines[#lines + 1] = 'Casts ' .. table.concat(picks, ', ')
    end
    if t.screenTotal and TOTALS[t.screenTotal.scale] then
        lines[#lines + 1] = 'Total bonus: ' .. TOTALS[t.screenTotal.scale](t.screenTotal.per)
    end
    if t.skills then
        local skills = {}
        for _, one in ipairs(t.skills) do skills[#skills + 1] = one end
        lines[#lines + 1] = 'Skills: ' .. mw.text.listToText(skills)
    end
    if t.godByLevelModulo then
        lines[#lines + 1] = 'Second god: the one at the level modulo ' .. t.godByLevelModulo
    end
    return table.concat(lines, '<br>')
end

-- A highest level the game sets in code rather than by a book: a bubble's level and a meal's bonus,
-- or a base the boosters add to.
local function capCell(t)
    if t.capFrom then
        return 'At least ' .. amount(t.capFrom.least) .. ': the ' .. titled(t.capFrom.bubble) .. " bubble's level + the "
            .. t.capFrom.meal .. " meal's bonus"
    end
    if t.capBase and not t.maxLevel then return amount(t.capBase) end
end

-- The talents that raise a talent's highest level."""),
    ("""        local max = t.maxLevel or tonumber(note.Max)""",
     """        local max = t.maxLevel or t.capBase or tonumber(note.Max)"""),
    ("""                max = (max and (amount(max) .. grows(t.maxMore)) or rendered(frame, note.Max)) .. raisedBy(t),""",
     """                max = (capCell(t) or (max and (amount(max) .. grows(t.maxMore))) or rendered(frame, note.Max))
                    .. raisedBy(t),"""),
    ("""                note = table.concat({ feeds(t), rendered(frame, note.Note) }, (t.feeds and note.Note) and '<br>' or ''),""",
     """                note = table.concat(nonEmpty({ feeds(t), rules(T, t), rendered(frame, note.Note) }), '<br>'),"""),
    ("""-- The icon grid above a tab""",
     """-- The parts that say something, in order.
local function nonEmpty(parts)
    local out = {}
    for _, one in ipairs(parts) do
        if one ~= nil and one ~= '' then out[#out + 1] = one end
    end
    return out
end

-- The icon grid above a tab"""),
]

from drafts_more import MORE  # noqa: E402

PAGES = {"Module:Talent": TALENT, **MORE}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=pathlib.Path, default=HERE / "drafts")
    parser.add_argument("--only", nargs="*")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True)
    wiki = Wiki(DEFAULT_API)
    for title, changes in PAGES.items():
        if args.only and title not in args.only:
            continue
        live = wiki.read(title) or ""
        draft = live
        for old, new in changes:
            draft = sub(draft, old, new)
        stem = title.replace(":", "_").replace("/", "_")
        (args.out / f"{stem}.live").write_text(live, encoding="utf-8")
        (args.out / f"{stem}.draft").write_text(draft, encoding="utf-8")
        diff = list(difflib.unified_diff(live.splitlines(), draft.splitlines(), lineterm="", n=0))
        print(f"== {title}: {sum(1 for one in diff if one[:1] in '+-' and one[:3] not in ('+++', '---'))} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
