# Task W57 — Bonus stats split by branch and item, and issue #5's notes page names and Mutation default

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `StatBonusRepo`, `core/bonuses/`, `stat_formulas` and facts, `Module:Bonuses/data.json` and its notes pages, `Module:Gaming`, every `Data:… notes` page title and its readers

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **This task builds its own repositories and code facts** (the maintainer, 2026-10-14). **Lean**: fewest calls, batched scripts, short reports. A new fact is a shape first (`/capture`).

## Source

**W55's follow-ups** (bonus list hand rows and stacking, merged 2026-10-14; its change note `.claude/changes/W55-skilling-hand-rows.md`):

1. **A Talent Max Level stat**: the 14 talents raising a talent's max level (Str Summore, Agi Again, Wis Wumbo, …) left Talent Points and have no list.
2. **A notes page of its own for the 31 kept mechanic rows** now on `Data:Skilling Bonus Notes`.
3. **Per-branch stats**: `ExpMulti`'s Alchemy EXP branch (the Class EXP list carries Alchemy-only bonuses today), and `ForgeStats`' branches (forge speed, extra bar).
4. **An all-skill AFK stat.**
5. **Equipment and obol totals split by item**, not one row each.

**GitHub issue #5** (`BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 4)"), added 2026-10-14:

6. Every `Data:<Subject> notes` page with `notes` lowercase moved to `Notes`, nothing breaking (readers, Cargo, links; redirects left).
7. Gaming, the Mutation upgrade card: the Chance to Evolve chip shows the level-0 chance by default, not nothing.

8. **Hand-listed bonuses get their stacking** (the maintainer, 2026-10-15): a list's `bonuses=` names a bonus its stat's formula does not read, so it draws no Stacks chip. Broken Time is read by `Town Skill Production`, but `Anvil Production Speed` and `Bubble Cauldron Speed` neither list it nor `include` that stat, though `Template:Skillingbonus/Smithing` (Anvil Production) and `/Alchemy` (Bubble Cauldrons) name it. Trace whether those speeds read the town-skill term; where they do, the stat `includes` it and the chip follows. Then list every `bonuses=` name on the Skillingbonus subpages that draws no chip, and resolve each the same way.

## How it runs

1. **Read-only, a stop**: each item's code lines (the stat's formula branch, the store the max-level talents write), the pages and readers item 6 moves, with counts.
2. **Repositories and facts**, with tests.
3. **Publish** with the maintainer's go per batch: data, modules, then the page moves; each list keeping or gaining rows.

## Acceptance

Each item as stated, from the game's code; issue #5's two boxes ticked on merge; no page or list losing a row; no broken link after the moves. **CHECK, DON'T RECALL.**
