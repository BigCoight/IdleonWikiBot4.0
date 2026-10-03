# W19: the wiki's look on a phone and a desktop

Decisions for W19. The survey behind them is
[`state/look-survey.md`](../state/look-survey.md).

## The maintainer's answers, 2026-10-03

**1. One phone rule for every table, live for everyone.** Every `.wikitable`
on a phone scrolls sideways in its own box, and headers and captions wrap.
It goes in `MediaWiki:Mobile.css` with no opt-in, being CSS only: the same
markup and content, drawn narrower. Measured on the 115 articles that fail
at 375 px, the rule brings articles laid out wider than the phone from 105
to 6, and tables past the column from 419 to 2. The remaining 6 are
captions held on one line, tabber tab strips, and one table without
`.wikitable`; a phone-only `caption { white-space: normal }` covers the
captions. (Superseded on 2026-10-03: an earlier answer put this rule behind
the opt-in.)

**2. The form follows the content.** Boards become boards, upgrade lists
become cards or lists, and tables of numbers stay tables. Few readers
compare one column across rows, so a table is not kept only for comparison.

**3. The looks, chosen 2026-10-03 on the sandbox.**
- **Upgrade lists**: U2 (a card per upgrade, fields as chips above the
  effect text) on a phone, U3 (two-column list) on a desktop.
- **Numbers tables**: T3, a card per row on a phone (label and value lines)
  and T1 (refined table) on a desktop.
- **Cards or a table is decided table by table.** Cards are used where they
  look good; a table that reads better as a table stays one. No kind is
  converted wholesale.
- **Boards**: Research's Grid uses coordinate tiles (B3), because its
  coordinates are the game's own. No other board carries coordinates;
  Gaming's Palette, and any other board, uses numbered tiles (B1, the W13
  standard).
- Cards are one height per row, content at the top, spare height below;
  every card lists the same fields, an empty one as a dash.

**4. Scope.** The bot's tables, through `Module:GameTable`. Research's Grid
becomes a board. The phone rule covers every other table. Hand-written
tables are converted only on pages the maintainer names.

**5. The switches and the trial wait** on seeing the new look on a phone.

**6. Sandbox pages are written only for the chosen styles**, drawn by the
real Lua, each shown before it is written.

**7. The browser pane may be used read-only** to render and measure wiki
pages, at phone and desktop widths. This supersedes the guide's "never open
the wiki in a browser" and W13's decision 500 for rendering checks. Wiki
writes stay `api.php` only.

**8. Screenshots stay out of git.** The renderings page is a private
Artifact: https://claude.ai/artifact/UEkYMPZC6zyASdJ1u7cdHj

**9. Both looks are kept for good.** The old look is never retired; the new
one is a choice a reader makes. Every changed table draws both forms, so its
page carries both forms' weight permanently. This supersedes the brief's
"retiring the old look".

**10. What needs the opt-in (2026-10-03).** CSS-only changes go live for
every reader without a switch: the phone rule (1) and any table polish that
keeps the same markup. Cards, lists and boards draw different markup and
sit behind the opt-in, both forms kept (9). The style for each kind (3)
is still being decided.

**11. Off-centre pictures are open.** `Singulon.png` (32 x 32) has its ring
drawn in rows 10 to 30, so it sits 12.5% low in a box centred on the file.
Options: a CSS shift per affected picture, a trimmed upload, or leaving it.

**12. The Calculator gadget needs each field once per page (2026-10-03).**
The gadget (mediawiki.org's Global-Calculator, loaded by
`MediaWiki:Gadget-Calculator.js`) finds fields by `id`. Drawing a table twice
on one page, as decision 9's both-forms plan does, repeats every
`calculator-field-*` id: on the sandbox each of Arcane Cultist's ids appeared
8 times, and the Wand Drops calculator showed "?". **The new look is built in the browser** (the
maintainer, 2026-10-03): the page keeps today's table; for a reader who has
switched to the new look, the gadget rearranges that table's own cells into
cards or a list. `Module:GameTable` marks each column's role (title, picture,
effect text, number) for it. Every field exists once, page weight does not
grow, and a reader without JavaScript keeps today's table. This supersedes
decision 9's "every changed table draws both forms"; both looks are still
kept for good. Rejected: renaming ids in a second copy (the formulas, in the
editors' notes, would need rewriting) and the calculator in one form only.

**13. A calculator task of its own.** Calculators scoped to their row and
drawn from the bot's data: proposed to the architect in
[`state/calculator-task-proposal.md`](../state/calculator-task-proposal.md).

**14. Fields with no data are not drawn as chips (2026-10-03).** A U2 chip or
U3 list field whose value is empty or only a dash is left out ("Max level —"
no longer shows). T3 and T4 label-and-value lines keep their dash, so cards
list the same lines.

**15. The narrow layout starts at 850 px**, the wiki's own breakpoint, for the
looks and for the phone rule (was 720 px).

**16. No opt-in: the new look replaces the old (the maintainer, 2026-10-03).**
The bot's tables change for every reader; there is no Beta gadget, no
"Try the new look" switch and no `?newlook=1`. This supersedes the brief's
"The new look is opt-in first" and its acceptance line on the opt-in, and
decisions 9 (both looks kept), 10 (what needs the opt-in) and 12's
browser-built look. The architect updates the brief.

**17. Cards by default; `style` keeps a table.** A table drawn by
`Module:GameTable` takes the card looks; a `style` parameter is set only on
the tables that look bad as cards, and keeps them a table (T1 on every
width, with the phone rule). Chosen table by table with the maintainer.

**18. One copy of every cell.** With no switch, each table is drawn once; a
look that differs by width (U2 on a phone, U3 on a desktop; T3) is one
markup restyled by CSS, never two copies, so every calculator field exists
once (decision 12's rule).

**19. The default form, and `style` over it (2026-10-03).** Without `style`,
a table with a text column (a bonus, effect or description) takes upgrade
cards (U2 on a phone, U3 on a desktop); a table of names and numbers only
takes number cards (T3). `style` overrides the rule with `table` (T1 on
every width), `upgrade` or `numbers`. It is set in the subject module's
`T.draw` spec as the table's default, and an article's `#invoke` call can
override it with `|style=`.

**20. The Research Grid is a compact board (2026-10-03).** Coordinate tiles
and a key at every width, the key in two columns on a wider screen: ten
columns of full text left about 92 px a card on a desktop and broke words.
`p.cards` takes `compact = true` for such a board; Gaming's Superbits and
Palette keep full-text cards on a desktop. Tile labels stay on one line.

**21. Published 2026-10-03.** Module:GameTable, Template:GameTable/styles.css,
Module:Research (99684-99686, then 99692-99694 for the compact board) and
`form = 'table'` in Alchemy, Breeding, JellyOperator and Spelunking
(99687-99690). The phone rule for `MediaWiki:Mobile.css` is with the
maintainer.

**22. Every bot table through Module:GameTable.** A bot module draws each
table with `T.draw` (or `p.cards` for a board), rows and columns unchanged.
Exceptions: Summoning's `raw=1` listing of template calls (a check, not a
reader's table), and the editors' own modules (BubbleQuickLook, Emperor
Bonuses Table, HoleVillagers, Summoning Endless Table). Modules of running
tasks (W16: Anvil, Colosseum, Obols, PostOffice; W20: LimitedSpecials) move
with their owners.

**23. Spec options added during the migration.** `attrs` (the table tag's
own attributes, such as an id), `title` (the column naming a row; `false`
for none), a row's `attrs` per cell and `line` for its `|-` line, and
`T.templateCells(frame, title, args)`, which reads the cells of an editors'
row template, wikitext or HTML (option A: the template stays the source of
what it computes).

**24. Cards keep a table's behaviour.** A folding table's cards fold
(`mw-collapsible-content` on the list); a picture takes the table's fixed
box (32, 48, 64 or 80 px) so names align; a card's text and its further
lines share one block; a picture-only column counts as filled.

**25. A group's heading row is `|- class="gt-group"`.** On number cards it
spans the grid; on upgrade cards it is a heading across the cards.

**26. A table inside a card is a table.** A nested table (CoralReef's level
lists) takes `form = 'table'`: no cards inside a card.

**27. Publishing.** One batch per go, each page guarded by its revision and
base text, merged onto the live text where another task moved it, then
purged and scanned. Batches 1-4: 99818-99827, 99828/99829, 99834/99835,
99854-99858, 99859-99861, 100098-100103.

**28. A template in a TableNote keeps its own pipes** (`|`, never `{{!}}`);
Template:TableNote says so (100124).
