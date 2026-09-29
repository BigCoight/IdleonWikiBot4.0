# Task W5 — Write the wiki's help pages for the bot's tables and notes

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** new `Help:` pages on the wiki, `Help:Editing`, `wiki/`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What and why

Editors meet the bot's pages with no guide. Nothing on the wiki says which pages
the bot rewrites, where a note goes, how to correct a source, or why an edit
does not show until a page is saved again. Every answer exists only in the
templates' own documentation and in this project's guide, which editors do not
read. The maintainer asked for pages on the wiki for how to edit and how to add
notes.

## What exists, measured 2026-09-27

| Page | Size | Last edited | Covers |
| --- | --- | --- | --- |
| `Help:Editing` | 7,938 bytes | 2026-04-05 | How to edit, style standards, a to-do list, the wiki's changelog |
| `Help:Modules` | 5,352 bytes | 2024-03-15 | Writing a Lua module |
| `Help:Templates` | 1,524 bytes | 2024-06-12 | Annotation, maintenance and utility templates |
| `IdleOn:Style guide` | 599 bytes | 2025-02-05 | Article titles, point of view |
| `IdleOn:Templates` | 1,272 bytes | 2025-02-05 | Maintenance, misc and documentation templates |

None mentions the bot, Cargo or a note template.

## What the pages cover

For an editor, not for this project. Each rule is stated with a working
example:

1. **What the bot writes, and what is yours.** `Module:X/data.json` is
   rewritten every run: an edit there is lost. `Module:X`, `Data:X` and the
   `Template:XTable` pages are shared. Articles are the editors'.
2. **Adding a note**, per kind:
   - on the entity's own page: `{{NPCNote}}`, `{{QuestNote}}`;
   - collected on one `Data:` page: companions, talents, the gem shop, the Tome
     and Spelunking.
   - What each note stores, and where it shows.
3. **Correcting a source.** `{{ItemWrittenSourceStore}}`: a new source, or an
   override of the chance, quantity or label of one the bot reads.
4. **Placing a generated table.** The tables and their parameters:
   `{{ItemTable}}` (sort, merge, hidecolumn, collapsed), `{{NPCQuestTable}}`
   (including `where=`), `{{NPCDialogueTable}}`, `{{CardTable}}`,
   `{{SetTable}}`, `{{RoyalArmoryTable}}`, `{{SushiTable}}`,
   `{{SushiUpgradeTable}}`, and the rest found in `wiki/`.
5. **Numbers.** `{{Numdisplay}}` for amounts, `{{Chancedisplay}}` for
   probabilities, and an exact price written in full.
6. **Why a change does not show yet.** A note is stored when its page is saved.
   A purge redraws a page but does not re-store it. Where to find the stored
   rows (`Special:CargoTables`).
7. **A value the bot got wrong** is fixed in the bot, not on the page. Say how an
   editor reports one.

Every parameter documented is read from the **live** template, not from the
local copy; other editors change them.

## Open questions

1. **Titles and layout.** A hub `Help:Bot Data` with subpages (`/Notes`,
   `/Sources`, `/Tables`), linked from a new section of `Help:Editing`? Or one
   page?
2. **`Help:Editing` is an editors' page.** Add a link section to it as a one-off
   edit, or leave it for an editor?
3. **Reporting a wrong value:** where does an editor report it — a talk page, the
   Discord, a maintenance category a template adds?

## Acceptance

- The pages exist under the agreed titles, in Title Case, and are linked from
  where an editor starts.
- Every template parameter a page documents matches the live template's source,
  checked by script rather than by eye.
- Every example on the pages renders through `action=parse` with no
  `class="error"`, no `<BAD NUMBER>` and no `1 in INF`. **No example stores a
  row**: an example that calls a store template is shown as code, not called.
- Written as instructions, not narrative: what to do, and what happens.
