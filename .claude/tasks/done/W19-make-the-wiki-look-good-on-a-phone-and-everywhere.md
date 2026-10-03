# Task W19 — Make the wiki look good on a phone, and everywhere

**Model:** Opus · **Size:** XL · **Touches:** `wiki/Module_GameTable.lua`, `Template:GameTable/styles.css`, the modules that draw through them, a proposed rule for `MediaWiki:Mobile.css`, `standards/wiki_editing.md`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, then
W13's decisions 501 and 502 in
[`context/decisions/page_tables_w13.md`](../context/decisions/page_tables_w13.md):
the board standard this task builds on.

## What the maintainer asked, as given

> Some tables are absolutely unreadable on mobile, how can we fix this?
>
> It does effect a lot of tables though, not just w13s
>
> We should try move as much as we can to cards or tables depending on how
> things look, we should have a task dedicated to prettying up, and making the
> wiki better for mobile users specifically but look better overall.
>
> I want the prettify task to include an OPT in way to see the new format, is
> that possible?
>
> I want to see a few ways of rendering the tables
>
> Old tables before the big GameTable merge still use their custom table
> structure, we should migrate all tables to GameTables

## What there is, measured 2026-10-02

- **The wiki** runs MobileFrontend and TemplateStyles. `MediaWiki:Common.css`
  is empty; `MediaWiki:Mobile.css` is 13,096 bytes with rules for
  `.bubble-table` and `.droptable` and none for `.wikitable` in general.
- **The board standard (W13, merged)**: `Module:GameTable`'s `p.cards` draws a
  table laid out as a game's board, with `Template:GameTable/styles.css`. On a
  narrow screen each card is a numbered tile linking to its line in a key
  below; the key is hidden on a wide screen (decision 501). Gaming's Superbits
  and Palette use it. **Research's Grid is a board still drawn as a table.**
- **Bot tables**: 31 or more modules draw through `Module:GameTable` (`p.draw`).
- **Other tables**: [`context/state/wiki-table-catalogue.md`](../context/state/wiki-table-catalogue.md)
  lists 605 hand-written tables on 174 articles; tables drawn by row templates
  and Cargo queries are on many more.
- The example that started this: Gaming's Palette, 8 columns at about 45px
  each on a 375px phone, words broken letter by letter (now a board).

## Every bot table drawn through `Module:GameTable` (added 2026-10-03)

Tables drawn before `Module:GameTable` keep their own structure, so the shared
look, the phone fixes and the opt-in do not reach them. **Every table a bot
module draws moves onto `Module:GameTable`** (`p.draw`, or `p.cards` for a
board), its rows and columns unchanged, its design carried by the new look.

Measured on `main` 2026-10-03 (`wiki/Module_*.lua`; re-measure, and include
modules W16 and W20 add):

- **No `Module:GameTable` at all (16)**: Caverns (15 table builds), Tasks (5),
  Arcade, Enemy and SailingShips (4 each), Forging (3), Bosses, RoyalArmory,
  SushiStation and SkillMastery (2 each), Dungeons, CardTable, ItemTable,
  SetTable, ItemSections, CurrencyIcon (1 each; CurrencyIcon may not be a
  table).
- **Partly migrated**: Alchemy (7 table builds), Sneaking (8), Spelunking (5),
  Breeding (4), Cooking (3), Summoning and WindWalker (2 each): the tables they
  still build by hand.
- **On W16's branch, reaching `main` when W16 merges** (W16's report names
  them): Module:Arcade (2 tables), Module:Colosseum (wave table and chest
  box), Module:CoralReef (1), Module:Obols (slots, combining),
  Module:PostOffice (1), Module:WeeklyBattles (1), Module:Spelunking (5,
  mostly older). W16's new modules (Skilling, Classes, SetBonuses, Mechanics,
  Divinity, Construction's jewel cogs) already use `T.draw`. Migrate these
  after W16 merges.
- Each module migrated is rendered before and after on every page that uses
  it, at 375px and desktop, row for row; published with the maintainer's go.

## Several renderings to choose from

The design stop shows **at least three ways of rendering each kind of layout**,
so the maintainer chooses by looking, not from a description:

- **A table of comparable numbers** (an upgrade table, a cost table): for
  example a plain refined table with sticky headers, a striped compact table,
  and a card per row on a phone.
- **A board or card grid** (W13's `p.cards`): for example the current board,
  image-led cards, and compact tiles with a key.
- **A list of upgrades or bonuses**: for example a table, a card per upgrade,
  and a two-column definition list.

Each is drawn from real data on the sandbox (one page per option, under
`User:<account>/sandbox/`), screenshotted at 375px and desktop in the browser
pane, and laid side by side in the report with what each costs (page weight,
work to apply). The chosen style for each kind becomes the new look.

## The new look is opt-in first

The wiki runs **Gadgets**: `MediaWiki:Gadgets-definition` has a Beta section
(enhanced-search, sortable-table, tooltip) and a default hidden
`theme-selector` that runs for every reader. The new look ships behind a
switch until the maintainer makes it the default:

- **Logged-in editors**: a Beta gadget, "New table and card look", off by
  default, in Preferences → Gadgets.
- **Every reader, logged out included** (most phone readers): a "Try the new
  look" switch in the data notice (`{{TableNotes}}`), remembered in the browser
  by a small default gadget, and `?newlook=1` in the address.
- **How it switches**: the modules draw both forms during the trial (cards are
  different markup, not only different CSS), each in its own wrapper, and the
  opt-in class shows one. TemplateStyles scopes selectors inside
  `.mw-parser-output`, so the switch sets its class there, not on `body`. Page
  weight grows until the old look is retired; measure it on the largest pages.
- **`MediaWiki:` pages are not the bot's to edit**: the gadget definition line,
  its JS and CSS are written, tested on the sandbox, and handed to the
  maintainer, as the `MediaWiki:Mobile.css` rule is.
- **Retiring the old look** is the maintainer's call, after the trial; then
  the old form and the switch are removed.

## How it runs

1. **Read-only: the survey and the design.** Every article with a table or a
   card-like layout, rendered at 375px and at desktop width in the browser pane
   (`resize_window` presets `mobile` and `desktop`): what fails on a phone and
   what looks poor on either, grouped by cause. For each group, the form it
   should take, **cards (boards, card grids, upgrade lists) or a table (rows of
   comparable numbers)**, shown on real pages before and after. **This is a
   stop**, with the questions.
2. **The fixes, each with the maintainer's go:**
   - **One site-wide rule for every `.wikitable` on a phone**: the table scrolls
     sideways in its own box rather than squeezing, and cells do not break
     words. It belongs in `MediaWiki:Mobile.css`, which the bot does not edit:
     written, tested on the sandbox through a TemplateStyles copy, and handed
     to the maintainer.
   - **`Module:GameTable`**: a scroll wrapper on every table it draws, a shared
     look (spacing, headers, numbers aligned) in `Template:GameTable/styles.css`,
     and `p.cards` used wherever the survey finds a board or card grid.
     Research's Grid moves to a board.
   - **Hand-written layouts** the survey names, converted to cards or a
     cleaner table as one-off edits.
3. **The rule for later work**, in the guide: cards or table by content, and
   every new or changed table rendered at 375px and desktop before publishing.

## Open questions

1. **Site-wide or per table**: the `MediaWiki:Mobile.css` rule covers every
   table at once, hand-written ones included. Or only the bot's tables and the
   worst hand-written ones?
2. **Wide tables on a phone**: scroll sideways, or reflow into a card per row?
3. **How far "looking better" goes**: the bot's tables and the survey's worst
   pages, or a pass over every page the bot draws?
4. **The opt-in**: both switches (gadget and reader toggle), or the gadget
   only? And the measure that ends the trial?

## Coordination

W16 is running and draws through `Module:GameTable`. A change to the live
module reaches every page that uses it at once: it is additive, rendered on a
page from each module before and after, and published with the maintainer's
go. Merge `main` before touching the module.

## Acceptance

- The survey: every failing or poor layout, by cause, before and after.
- The bot's tables and boards render at 375px with no squeezed columns and no
  word broken mid-word, and look as good or better on a desktop.
- Research's Grid is a board.
- The `MediaWiki:Mobile.css` rule, tested, handed over with what it fixes.
- The guide carries the cards-or-table rule and the two-width check.
- Every table a bot module draws goes through `Module:GameTable`; a count of
  hand-built tables in `wiki/Module_*.lua` reaches zero, with any exception
  named.
- The new look is opt-in: off by default, switched on by the gadget and by the
  reader toggle, both tested logged out and logged in, at 375px and desktop.
