# The wiki's help pages for the bot's tables and notes

Read for task W5. Numbers are global across this directory; this file starts at
470 to stay clear of the numbers open on other branches. Measured on the live
wiki, 2026-09-29.

---

## Layout and reach

**470. A hub with three subpages.** `Help:Bot Data` carries what the bot writes
and what is the editors', why an edit does not show yet, and how to report a
wrong value. `Help:Bot Data/Notes`, `Help:Bot Data/Sources` and
`Help:Bot Data/Tables` carry the rest; the Numbers section sits inside `/Tables`.
- All four titles were free; the `Help:` namespace held 3 pages and has
  subpages enabled.
- The templates' own documentation already totals 23,451 bytes for the 13 note
  templates and about 55 KB for 26 table templates; one page would be several
  times the size of the wiki's other Help pages (5–8 KB).

**471. `Help:Editing` gets one added paragraph, as a one-off edit.** It goes
under `== Important note ==`, guarded on the revision read at write time (92924,
last editor an editor's account, not the bot). `Help:Editing` is the page the
sidebar's "Want to edit?" and the welcome messages open (11 backlinks); without
the link the four new pages are orphans. Nothing else on that page changes.

**472. A wrong value is reported by `{{Outdated|reason}}` at the top of the
article, and named on Discord.**
- `Template:Outdated` is live, files the page under `Category:Outdated pages`
  (4 pages on 2026-09-29), and is listed on `IdleOn:Templates` as a top-of-page
  template.
- Rejected: a talk page (`Talk`, `Help talk`, `Data talk` and `Module talk` hold
  2 pages between them) and `{{Dubious}}` (listed on `Help:Templates`, absent
  from the wiki).
- Wrong wording is fixed on the wiki with `display=` or `note=`; a wrong number
  is fixed in the bot.

**473. Table templates get one compact row each, all of them.** Columns: what it
draws, parameter names (required marked), where it goes, link to its own
documentation. Prose only for the eight the brief names (`ItemTable`,
`NPCQuestTable`, `NPCDialogueTable`, `CardTable`, `SetTable`,
`RoyalArmoryTable`, `SushiTable`, `SushiUpgradeTable`). Each parameter name is
compared with the live template's source by script. A full copy of each
template's documentation would drift from it.

**474. `Data:NPCNotes` is not linked.** It renders two Cargo errors on the live
wiki (`QuestNotes.Daily` is not a declared column, and its `join on` is
malformed). The pages say an NPC's note goes on the NPC's own page. A link is
added when the page is repaired.

## What the notes are

**475. Notes are of three kinds, and only two are stored.**
- On the entity's own page, stored in Cargo: `NPCNote`, `QuestNote`.
- On one `Data:` page, stored in Cargo: `CompanionNote`, `GemShopNote`,
  `TalentNote`, `TomeNote`, `SpelunkingNote`.
- On one `Data:` page, stored nowhere: `TableNote`, `SailingNote`,
  `SkillMasteryNote`, `TasksNote`, `CavernsNote`. `Module:Notes` reads the
  notes page's text, so saving the page redraws every table that reads it.

"A note is stored when its page is saved" is therefore true of the first two
kinds only.

## Where the pages are kept

**476. `wiki/` may hold `Help:` pages.** `handover.NAMESPACES` gains `Help:`.
The four new pages are kept there and named in `_pages.json`; `Help:Editing` is
not, and is edited once, on the live text, like an article. A `Help:` page
carries no marker, so `wiki-pages --overwrite` could rewrite one: the guard is
the same as for a template, that a page editors have changed is never
overwritten.

**477. A parameter table is checked against the live template both ways.**
`.claude/scratch/w5_check_help.py` reads each documented parameter from the
pages and compares it with the names the live template's source reads
(`{{{name`) and the names its own documentation lists. A documented name the
source lacks fails, and so does a name the source reads that the pages leave
out, except the aliases `name`, `color`, `number` and the unnamed `2` of
`NPCQuestTable`. 40 templates were compared with no difference on 2026-09-29.

**478. Numbers are explained for hand-written tables only.** The generated
tables already use `{{Numdisplay}}` and `{{Chancedisplay}}`. The page says a
number in a note is plain text, and gives no rule for it, because nothing in
the guide states one.
