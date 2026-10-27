# Editing idleon.wiki

Every rule for changing the wiki: what may be written, how an edit is built and
checked, and how Cargo, Scribunto and MediaWiki behave on this wiki. **Read it
whole before a wiki task.** A wiki task is numbered in series **W** on the board.

## Code that lasts (the maintainer, 2026-10-21)

The bot is maintained code, not a set of one-off fixes. Every change is judged by one question: **does it make the next build's update faster and less manual?**

- **Use the core library; never re-implement it.** Before writing a helper, look for it:
  - subjects and tables: `core/wiki/subject.py` (`Subject`, `Table`), `columns.py`, `data_page(s).py`, `Module:GameTable` (`T.draw`, `T.subject`, `T.sections`, `T.atLevel`);
  - game facts: a shape (`/capture`, `facts/shapes/`), a hand reader only through `core/extract/code_literals.py`; rules through `core/logic/run_rule.py` with bindings, never a regex over code;
  - wiki I/O: `core/wiki/client.py` (`revisions`, `rendered_with`, `edit`, `upload`, `purge`), `sandbox_write.py` (`wiki-sandbox --write`), `maintenance.py` (`wiki-purge`, `wiki-check`), `ledger.py`, `handover.py`, `files.py` (`wiki-files`), `wiki-update --changed-only`, `update-checklist`;
  - formulas and numbers: `cost_formula.py`, `curves.py`, `numbers.py`; pictures: the asset index and `wiki-files`, never a hand list.
  A missing piece of the library is added to the library, with a test, and named in the change note, not copied into one subject.
- **Read it from the game.** Anything the build holds (a value, a name, a picture, a list, a count) is read, never typed; an override is the last resort, with the check it rests on (the guide's override rule).
- **No one-off scripts for lasting work.** A scratch script may explore; anything the next update needs is a command, a subject, a fact or a check in the package, tested, documented in `docs/`.
- **Every change leaves the next update easier**: a new kind of break gets a check on `update-checklist`; a new manual step gets a command; a value that drifted gets read from the game.
- **Tests check what holds on every build, never one build's values.** A test asserts invariants (it reads, it is not empty, costs rise with level, ids exist, two sources agree) on every archived build, or exact values in a small fixture kept with the test. No test names a build number; editing expected values to follow a patch is not a fix.
- **A code rewrite is a new shape in front of the old (`Variants`), never a replacement**, so a fact keeps reading every archived build.
- **Value tests read a cut, invariants read `newest`.** Exact values live in small cuts kept with the tests (`tests/fixtures/builds`, `tests/fixtures/exported`; re-cut with `pytest <module> -n0 --cut-fixtures`); an invariant reads the newest extracted build. No test reads a build folder by number.
- **A merge needs no extract or facts run for the tests.** A change to `facts/`, `models/`, `core/extract` or `core/logic` needs `facts-history` (about an hour) before `test_fact_invariants` passes.
- **No new typed game value.** A module-level number, range or number list fails `test_constants_guard` unless it is declared (`overrides/constants`): a game claim in its place's file with its check, a section column, a bot parameter or wiki choice with why. Pending, the undeclared numbers and the inline values per layer only shrink. A repository reads a ragged section's entry by name (`section_index`, `overrides/names/section_indexes/`), never by a typed position.
- **Updates reuse what did not change.** `export` builds in a process pool and reuses a repository whose inputs are unchanged (`--workers`, `--no-cache`); `update` rebuilds the previous build beside the new one. A cache never changes output: it is byte-identical to a serial run.
- **Small, reviewable diffs**: the change note says what moved into the library and what the next update no longer has to do by hand. The wiki agent reads the diff at merge and sends back one-off code, duplicated helpers and hand-kept game data.

## Permission

- **Nothing is written without the maintainer's go, per change.** Show the plan
  first: every page, what changes on it, and the diff. A go covers the pages it
  names and nothing after them.
- **The brief is the whole task.** A request that goes beyond it is restated
  to the maintainer with what it would build, and once confirmed becomes a
  new task on the board; it is not built in the same session. No background
  agent or workflow writes code, files or wiki pages without the
  maintainer's explicit go.
- **Nothing on the wiki names Claude, a task or a decision** (the maintainer,
  2026-10-04). No "Claude", no `.claude/` path, no task number (`W28`,
  `Task 8`), no decision number, in page text, notes, module and gadget
  comments, or edit summaries. A summary says what changed in the wiki's terms
  ("Wind Walker: compass costs drawn from the game"); a comment states the rule
  itself, not where it was decided. The same holds for change fragments and
  release notes. A game's own "W8" (World 8) is the game's text and stays.
- **Only through `api.php`** (`https://idleon.wiki/api.php`). Never open the wiki
  in a browser, to read or to write.
- **The credentials file is the maintainer's.** It sits beside the checkout
  (`upload.credentials_home()`). Never open, print, quote, copy or move it; log in
  with `upload.credentials(None, None)` and `Wiki.log_in`, which read it without
  showing it.
- **What the bot may write:**
  1. `Module:X/data.json` — the bot's rows, rewritten every run.
  2. `Module:X`, `Data:X`, `Template:XStore`, `Template:XTable` — presentation
     pages, created by the bot and then shared with editors.
  3. **Articles — one-off edits only**, to replace a hand-written table or
     block with a call to a generated template, or a migration the maintainer
     has approved page set by page set. The article stays the editors'.
- **Never `--adopt` an article.** It stamps the bot's marker, and a marked page
  is rewritten forever.
- **New page titles are Title Case**: `Data:Gem Shop Notes`. An acronym keeps
  the wiki's spelling: `Data:NPCNotes`. Ask before moving an older sentence-case
  page; a move breaks every link and query until they follow.
- **Check a title is free before proposing it.** Count its transclusions
  (`list=embeddedin`). `Template:QuestTable` was taken, so the new one is
  `NPCQuestTable`.
- **What the game has not opened is left out.** A world the Royal Armory cannot
  sell is not reached, so its outposts and the marbles that drop there are not
  drawn. A game picture byte-identical to the game's not-yet slot marks its
  item as unfinished.
- The bot publishes **what the game says**; everything else is the wiki's and
  stays on the wiki. A sentinel (`9999`, `DONTFILL`, `Unknown`) is not a value.
  Extractable is not publishable: an embargoed image stays embargoed.

## Go easy on the wiki's server

The wiki runs on one small server, and the bot can cap its CPU (2026-10-22).

- **Writes and renders are paced** by the client itself (`core/wiki/pacing.py`), across every process on this machine: a save, upload, purge or Cargo rebuild waits 3 s after the last one, and an `action=parse` 0.5 s. A server error (5xx) is retried with backoff where a repeat is safe. Never work around it with threads or a second client; change a gap only for one run with `IDLEON_WIKI_WRITE_GAP` / `IDLEON_WIKI_RENDER_GAP`.
- **A save that changes nothing is not sent** (`Wiki.edit` compares the live text first; JSON by value). A null edit to re-store Cargo rows is `null_edit`, which forces it.
- **A draft module runs through the Scribunto console.** TemplateSandbox swaps templates but not a `Module:` page on this wiki, so a draft module is run with `scribunto-console`, then saved once.
- **`--cut-fixtures` rewrites a build's shared `_customblocks.json.gz`** in `tests/fixtures/builds/` with only the facts its modules read: to add one fact, add its record and leave the rest.
- **Design on sandbox copies, never on a widely used page** (the maintainer, 2026-10-22). A page hundreds of pages use (`Module:GameTable`, `Template:GameTable/styles.css`, `Template:Infobox/styles.css`, `Module:Bonuses`, an infobox or section template) is never edited to try a look: each save queues a re-render of every page using it (seven saves of one stylesheet queued about 20,000 renders on 2026-10-21 and pinned the server). Iterate on a sandbox copy (`Module:X/sandbox`, `Template:X/sandbox/styles.css`) drawn by sandbox pages, show the maintainer, and save the live page once, when the design is agreed. A brief that changes such a page says so, and its worker lists every save to it in the change note.
- **Edit a widely used page once, last.** A module, template or stylesheet many pages use (`Module:Bonuses`, `Module:GameTable`, `Template:GameTable/styles.css`) sets off re-rendering of thousands of pages per save: gather every change to it and save it once, at the end of the run.
- **Render only to check a render.** To check text, compare the wikitext (`prop=revisions`, about 25× cheaper than a parse). Render-checks sample the pages a change reaches; a scan of hundreds of renders is asked for first.
- **Purge only what a change reaches**, in batches the client paces; never mass-purge to "refresh" the wiki.

## Other editors fix the bot's pages

Editors change modules, templates, `Data:` pages and even `data.json` pages
directly, some with their own copy of the bot. **The local file under `wiki/` is
not the page.**

- **Build every edit on the live text.** Read the page, apply the change as a
  scripted replacement that asserts each target occurs exactly once, and save
  that. Never upload the local file over an existing page.
- **Guard the revision.** Take the revid when reading; re-read it immediately
  before saving and refuse if it moved.
- **Look at the last editor.** If it is not the bot's account, show the
  maintainer what they changed before touching the page, and bring it into the
  local file.
- **After saving, write the saved text back to the local file** (`wiki/_pages.json`
  maps each title to its file), so the next edit starts from the truth.
- `wiki-pages --overwrite` uploads local files. Use it only for a page nobody
  else has edited, and never hide its diff.

The pattern, for any page:

```python
w = Wiki(DEFAULT_API)
def revid(title):
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]
base = revid(title)                       # also shows the last editor
live = w.read(title)
assert live.count(old) == 1
new = live.replace(old, replacement, 1)
# dry run stops here and prints the diff
w.log_in(*upload.credentials(None, None))
if revid(title)["revid"] != base["revid"]:
    raise SystemExit(f"{title} moved")
w.edit(title, new, summary)
```

## `data.json` pages

- **Regenerate with `wiki-data --only <subject>`**, dry first. Check
  `_generated.from` on the live page: a subject may still be on an older build,
  and republishing it from a newer one publishes that build's rows too. Moving a
  subject to a new build is its own decision.
- **The wiki re-lays out JSON on save** — tabs for indentation, `-1.0` becomes
  `-1`. Compare parsed values, never text. To change a few rows on a page you are
  not regenerating, patch the live text in place and assert that the patched
  text parses to exactly the intended rows.
- **Guard what changes.** Before saving, diff the live rows against the new ones
  and refuse if anything differs beyond the fields the change is meant to touch.
- A `data.json` page stores nothing. Its `Data:` page stores it: **null-edit the
  `Data:` page** afterwards (`Data:NPCs`, `Data:ItemSource 1` … `4`, and so on).

## A module and its JSON first; Cargo when another page queries

A table of data is drawn from data, and **the default is a module reading
JSON**: `Module:X` loads `Module:X/data.json` with `mw.loadJsonData` and draws
the table from one `{{#invoke:X|...}}`. It needs no store, no refill and no
Recreate data, and one `#invoke` drawing many rows stays under the include-size
cap.

- **Game data is read from the bot's repositories, never from raw sections**
  (`version.section(...)`, or a repository's `.section(...)`). A page that
  needs data no repository holds goes to the Master Architect, and the
  repository comes first. Recorded as "Repositories first" in
  `context/decisions/foundations.md`.
- **Wiki data never goes in the repository layer** (the maintainer,
  2026-10-03; bot Task 16 enforces it). No link, template, `[[`/`{{` or
  wiki page name in a repository or model, and no `core.wiki` import under
  `repos/` or `models/`; a test fails on either. A link a page needs (the
  keychains' `[[Keychains#Misc 2 Rolling|Misc 2 Table]]`) is added by the wiki
  subject that writes the page.
- **An article's `#invoke` carries display options, never rows** (a caption,
  a style). A row's facts come from data; its picture from the subject's file
  mapping; the wiki's own words from the notes page. A call with a value per
  row (`page:<Name>=`, `image:<Name>=`) is a hand-written table.
- **Every subject table reads `Data:<Subject> Notes` by default** (words spaced),
  and a `{{TableNote}}` can replace any cell, add a tooltip (`<column>_tip=`),
  add a note (`note=`, under the first cell where there is no Notes column),
  hide a row (`hide=yes`), style a row (`row=`) or add one (`before <row>`). A
  new subject needs no notes setup; a module never reinvents these.
- **A note lives only on its notes page, never in an article's call** (the
  maintainer, 2026-10-08: "notes should ALWAYS be on a separate note page
  only"). An `{{#invoke:...}}` or table template takes no note text: no
  `note=`, no `{{Tooltip}}` in a `headN=`, no explanatory cell text. A note
  found in a call moves to the subject's notes page, and the module stops
  taking it.
- **A table stands with its notes page emptied of game facts.** A note holds
  only what the game does not: a link, a remark, a name the game lacks. A game
  fact found on a notes page moves to the data.
- **One subject class generates one `data.json` page**, in
  `idleonwikibot/subjects/`, named after its subject: its tables, each with
  its rows, key, filters and fields, found by discovery like repositories. A
  subject too large for one file becomes a package that still builds one page
  (`subjects/caverns/`). `data_pages.BUILDERS` lists only the Cargo item, NPC
  and enemy pages. A new page never goes into a shared file; `new-subject`
  starts one, with its test and data page, and `docs/adding-a-wiki-table.md`
  is the guide.
- **A data page holds data only** (`_tables`: rows and values). How a table
  looks is `Module:<Subject>`: `wiki-module` writes its first version
  (`T.subject(<Subject>, <layouts>)`) and `/doc`, then the module is the
  wiki's and the bot never rewrites it. A module reads its data with
  `T.rows(<Subject>, <table>)` and `T.values(...)`, never a raw key; articles
  call `{{#invoke:<Subject>|<table>|...}}`. `Module:GameTable` is the library
  (`Module:GameTable/doc`; examples on `Help:Bot Data/Modules`). An old key
  stays on a data page only while another module reads it by name.
- **Before `wiki-update` from `main`, run a full `extract --version 1.22`**:
  a stale `_grants.json` drops data (16 talents' books on 2026-10-07).
  `wiki-update` renders the pages that read a data page with the new data
  before sending it, and stops on a page that would show a new problem.
- **Add Cargo only where it earns its cost:** rows another page queries (an
  item's sources and uses), rows stored from many pages (a note on each
  entity's page), or a filter across subjects. Name the reader that needs it.
- `mw.loadJsonData` returns a read-only proxy: `#rows` is 0. Iterate with
  `ipairs` or `pairs`.
- A page loads a JSON page once, however many times it invokes the module.
- **A JSON page is capped at 2,097,152 bytes**, the wiki's maximum page size.
  The largest today is `Module:ItemSource/data.json` at 1,401,346. A subject
  that outgrows it is split across pages.

## Cargo

**Storing**

- A row is stored when the page calling the store is **saved**. A null edit
  (`Wiki.null_edit`) re-stores and makes no revision. **A purge does not
  re-store.**
- A page's own queries do not see the rows it stored until it is parsed again:
  save, then purge.
- Changing a `#cargo_declare` needs **Recreate data**, which empties the table.
  The maintainer runs it. Then null-edit every page that calls the store
  (`wiki-purge --embedding Template:ItemWrittenSourceStore --null-edit --missing-rows WrittenSourceData`; for the item search image `--embedding Template:ItemInfobox --namespace 0 --null-edit`).
- **A module page is re-parsed by Cargo.** A `{{XStore}}` written in a Lua
  comment is taken as a call and stores a blank row. In module comments, name a
  store template without braces.
- **A table is rebuilt in place, never through a staging table.** `cargorecreatetables` is sent with its `template` only: `createReplacement` in any form (`0` included, which Cargo reads as yes) builds a `__NEXT` replacement that waits for a manual switch; the client refuses the parameter. On `Special:RecreateCargoData`, leave "create a replacement table" unticked.
- Build a new table **beside** the old one, never in its place. Before an old
  table empties, find every reader: search for `tables=X`, `tables = 'X'` and
  `cargo.query('X'`, then count the transclusions of each hit. Point them at the
  new table before or with the change.

**Querying**

- `join on` is a LEFT JOIN.
- Querying a column the table does not declare is an error, and in Lua it stops
  the module.
- `format=template` hands stored values to the row template **as plain text**:
  a template stored inside a value is not expanded. Expand it in the row with
  `{{#invoke:Wikitext|expand|{{{Field|}}}}}`.
- **A `#cargo_query` result is a strip marker.** It cannot be compared
  (`#ifeq`, `#ifexpr`, `#switch`), put in a link or a `[[File:]]`, or read by a
  portable infobox's `source=`. For a count, use
  `{{#invoke:CargoCount|count|table=X|where=...}}`, which returns a number.
- **A Cargo-stored note cannot hold a tag (`<math>`, `{{#tag:math}}`,
  `<ref>`).** The template argument is expanded before `#cargo_store` sees
  it, so the row holds a `UNIQ--math` marker, not the formula, and the save
  stores the row twice (measured on `Data:Talent notes`, Blood Marrow,
  101408). Write a formula as text with `<sup>`. A note read from page text
  by `Module:Notes` (`Data:Caverns Notes`) renders `<math>`. Separately,
  `#cargo_query` renders a tag in its own pass in every format, so text
  holding one reaches the page as a marker; `Module:Talent`'s `note` reads
  through `mw.ext.cargo.query` and `frame:preprocess` instead.
- Guards on every lookup: `more results text=` (otherwise a **More...** link
  is appended), `default=`, and `AND Field LIKE '_%'` where an empty field is
  not a match.
- **Apostrophes.** Stored text holds `&#039;`. A `where` on a name uses a key
  column published without apostrophes (`NpcKey`, `NameKey`), and a template
  strips both `'` and `&#39;` from what it is passed. In Lua, match stored text
  with `name:gsub("'", "&#039;")`.
- `LIKE`'s `_` matches any one character. A condition passed through a template
  parameter cannot hold `|` or `}}`; write `'%ItemDisplay_Gem}%'`.
- `HOLDS` works on list columns only.
- **The API's `cargoquery` refuses a field alias starting with `_`**
  (`_pageName=page` is fine, `x=_pageName` is not). Use it to check a query
  before a module runs it.

## Scribunto and templates

- **Post-expand include size is capped at 2,097,152 bytes.** A page making
  hundreds of template calls hits it and stops rendering the rest; it lands in
  `Category:Pages where template include size is exceeded`. Draw repeated rows
  from one module call. A module that stores rows calls
  `frame:expandTemplate` per row rather than preprocessing one big string.
- **`{{!}}` is a literal pipe, never a nested call's separator.** Inside a
  template or `#invoke` argument, a nested call keeps its own `|`:
  `head3=Req{{Tooltip|text|*}}`. Written `{{Tooltip{{!}}text{{!}}*}}`, the
  whole string is read as a template name, no call forms, and its text and
  `|*}}` print on the page. Scan a render for leaked `{{`, `}}` or `|*}}`, not
  only for `class="error"`.
- `frame:expandTemplate` passes arguments verbatim; nothing in them is expanded.
- `frame:callParserFunction('#seo', {'', image = ...})` needs the empty unnamed
  argument.
- `#ifexist` is expensive: 100 a page, counting every call.
- **Parser functions trim whitespace** at the ends of a branch. A space that must
  survive is `&#32;`.
- **A `{{#if}}` cannot hold wikitable markup** (`{|`, `|-`, `||`). Tables inside
  a condition, and rows from a Cargo query, are HTML: `<table>`, `<tr><td>`.
  Cargo joins `format=template` rows with nothing between them, and a `|-` counts
  only at the start of a line.
- **Categories are added to articles only**:
  `{{#ifeq:{{NAMESPACE}}||[[Category:X]]}}`, so a sandbox is not categorised.
- The search thumbnail (PageImages, WikiSEO) is recorded when a page is saved.
  After changing what sets it, null-edit the pages.
- PortableInfobox hides a missing image, but the page still records a broken
  file link.
- The game's `@` is a line break: `<br>`, with a run of them collapsed to one and
  any at either end dropped.
- The wiki refuses to save a module with a Lua syntax error. Build Lua and
  wikitext in script files, not in shell heredocs, where escaping breaks both.

## Numbers: `{{Numdisplay}}` and `{{Chancedisplay}}`

**Every number a generated table shows goes through one of the wiki's two
number templates.** They write numbers the way the game does
(`Module:NumberFormater`: three significant figures, the K/M/B/T/Q/QQ ladder,
the full figure in a tooltip), and every hand-written table on the wiki uses
them.

- **`{{Numdisplay|n}}`** — costs, bonuses, levels, quantities, requirements:
  every value that is an amount. `3e35` → `3 E35`, `9999` → `10 K`, `999` →
  `999`. `Lots` and `∞` pass through.
- **`{{Chancedisplay|p}}`** — every probability, as a number from 0 to 1. It
  draws `1 in N` with the percentage on hover: `0.00025` → `1 in 4 K`.
  `raretip=1` adds the rare-table marker.
- **Which one is a property of the field, never of the value.** A `0.5` that
  means half a level sent to `Chancedisplay` publishes as `1 in 2`. A field that
  says *chance* may not be a probability: `SailingArtifactRepo`'s `Base find chance`
  runs to 1,500,000,000. Decide per field, from what the game does with it. The
  changelog's choices are in `overrides/wiki/number_templates.toml`
  (`core/wiki/numbers.py` applies them).
- **`Numdisplay` takes positional numbers only.** `2e-09` or `-2e33` gives
  `<BAD NUMBER>` and files the page under `Category:Error Template
  NumberFormater`. Lua's `string.format('%.10g', v)` writes small values in that
  notation: write them out in full before they reach `Numdisplay`. A value read
  from a Cargo query arrives as the string it was stored as and is passed on as
  written; the risk is a number the module computes.
- **A chance of 0 is not drawn.** `{{Chancedisplay|0}}` writes `1 in INF`. A
  source with no chance shows a dash or is left out.
- **An exact figure stays exact.** `Numdisplay` rounds, so `261,725` and
  `261,410` are both `262 K`. A price the reader pays or a count that is compared
  exactly is written in full with separators (`Module:Arcade`'s `commas`), and
  the field is recorded as `plain`.
- **From Lua**, a module that returns `{{Numdisplay|..}}` as text must
  `frame:preprocess` its output (as `Module:CardTable` and `Module:ItemSources`
  do). Otherwise call `require('Module:NumberFormater')` directly.
- A row template wraps its cell: `{{#if:{{{Chance|}}}|{{Chancedisplay|{{{Chance}}}}}|&mdash;}}`.
- **Bits have one list too: `Module:BitDisplay/bits.json`**, the game's bit
  colours and base values, read by `Module:BitDisplay`, `Template:Bitsdisplay`
  and the calculator gadget. A bit price is drawn through them, never typed.
- **Coins have one list: `Module:CoinDisplay/coins.json`**, the coin names
  Copper first, each a hundred of the one before. `Module:CoinDisplay` reads it
  with `mw.loadJsonData`; the calculator gadget and `Common.js`'s
  `coindisplay` read it through `api.php` (`index.php?action=raw` serves a
  Cloudflare challenge to scripts). No module, gadget or script holds a coin
  list of its own; a coin price in Lua goes through `{{Coindisplay}}`. A new
  coin is one line at the end of that page.

## Boards: `Module:GameTable`'s `p.cards`

**A table whose layout is a game's board is drawn with `p.cards`**: Gaming's
Superbits and Palette, and any grid where a square's position is part of what
it means. A board keeps its shape on every screen.

- **On a wide screen**, each card sits in its place on the board and holds its
  full text.
- **On a narrow screen (850 px wide or less, W19 decision 15)**, each card is a tile with a number
  in the game's order. It links to its line in a key drawn below the board,
  and that line's number links back. The key is hidden on a wide screen.
- **Neither reflow nor sideways scrolling**: two cards to a row loses the
  position, and a board that scrolls sideways shows a third of itself at a time.
- **The call:** `T.cards(frame, { id = ..., columns = ..., cards = { { row, column, half, style, body }, ... } })`.
  - `id` is unique on the page, and each key line's anchor is `id-<number>`.
  - Each card spans two half-columns, so `half = true` sets a card half a card
    to the right, for a row the game offsets.
  - `style` is the card's own CSS, such as its colour, and the key line
    repeats it.
  - The cards are listed in the game's order, which numbers them.
- **The CSS is `Template:GameTable/styles.css`** (TemplateStyles). Its closing
  braces show in the render's `<style>` tag, so a render scan reports one `}}`
  there. That one is not a leak.

## Every bot table: `Module:GameTable`'s `T.draw` (W19)

Decisions 17–28 in `context/decisions/look_w19.md`.

- **A bot module draws every table with `T.draw`** (or `p.cards` for a board),
  never by hand. Exceptions are named in decision 22: Summoning's `raw=1`
  listing, and the editors' own modules (BubbleQuickLook, Emperor Bonuses
  Table, HoleVillagers, Summoning Endless Table).
- **Cards by default; `style` keeps a table.** A table with a text column (a
  bonus, effect or description) takes upgrade cards, and so does one whose
  rows lead with a name and carry two fields more (W26); one whose rows lead
  with a number or a step (Level 3, Tier 2) takes number cards, or stays a
  table at three columns or fewer. `form = 'table'`, `'upgrade'` or `'numbers'` in the
  `T.draw` spec overrides it (the spec's key is `form`, not `style`), and an
  article's `#invoke` may override that with `|style=`. Set it only on a table
  that reads badly as cards, chosen with
  the maintainer. A table nested in a card is `form = 'table'`.
- **One copy of every cell.** A look that differs by width is one markup
  restyled by CSS, never two copies: the Calculator gadget finds its fields by
  page-wide `id`, and a repeated id breaks it.
- **Check at two widths before publishing**: 375 px (the browser pane's
  `mobile` preset) and desktop. The narrow layout starts at 850 px. No word
  breaks mid-word, no column squeezes.
- **A template in a `TableNote` keeps its own pipes** (`|`, never `{{!}}`).

## Calculators and template quirks (W25)

- **Calculators are the wiki's own gadget** (W25): a field is found within its
  own row or card, not by page-wide id, and a row with `{N per level}` gets a
  level box from `Module:PerLevel`. No calculator carries a hand-written
  formula. In the gadget's formula language `ifnan(x, then, else)` is a test;
  a default is `coalesce(x, 0)`.
- **The gadget has one source, main's copy**:
  `.claude/context/state/mediawiki/Gadget-GameCalculator.js`. A change is made
  there on the live text, and **the bot publishes it** to
  `MediaWiki:Gadget-GameCalculator.js` with the maintainer's go (the bot
  account holds `editsitejs` since 2026-10-06); a worker hands its change over
  as a commit to that file, never as a build of its own.
- **`#replace` stops at 1,000 characters**; use `Module:String`'s replace.
- **A template's named arguments are trimmed**: write a leading space as
  `&nbsp;`.
- **TemplateSandbox renders a draft without saving**: `action=parse` or
  `expandtemplates` with `templatesandboxtitle` and `templatesandboxtext`; one
  page at a time, and no module may be saved in user space.
- `index.php?action=raw` answers 403; read pages through `api.php`.
- **The site's `.tooltip > span` rules hide and move a tooltip's `span`
  children**: put no `span` inside a tooltip's text.
- **A Cargo-drawn table gets its calculator from a module function** its row
  template calls with the row's key (`{{#invoke:Gemshop|costs|NameKey|Cost}}`);
  the Cargo table and its declaration stay as they are.
- **A card board draws each body twice** (the board and the phone key); the
  key's copy of a level group is renamed `keylvl…`, so no field id repeats.
- **A calculator field inside a GameTable card names its row in its id**
  (`trap3tier`), so each card's slider moves only its own card: a card cannot
  take a container class of its own.
- **A level box** is widened in a narrow card with `levelGroup`'s `digits`
  (the Palette uses 5) and says what it counts with its `placeholder`
  (`Qty` for a quantity, `Lv` by default).
- **A calculator scope holds up to 2,000 fields** (mediawiki.org's script
  allows 200). The gadget's classes are `gt-calc-*`; `gt-cost` and
  `gt-costs` belong to the card foot.
- **A one-level purchase keeps its listed price** and gets no cost lines; a max
  past 998 gets no To Max line, because its sum overflows.
- **A template argument holding a span with `=`** is passed as `1=`.
- **TemplateStyles refuses `var()` in `content` and in `box-shadow`** (the save
  fails, naming the line); write the value out (`0 0 8px rgba(0, 0, 0, 0.15)`
  for the skin's shadow). Text cannot come from CSS: a heading of your own is
  markup the template writes. The theme colours (`--base-2`, `--accent-1`,
  `--note`, ...) work in plain colour properties.
- **`{{#switch:}}` trims its result**: a class built from one keeps its
  separating space outside the switch (`toc-box {{#switch:...}}`).
- **A box whose head is its toggle** (`mw-collapsible-toggle` on the head) sets
  `float: none` on it: MediaWiki floats a toggle right.
- **A portable infobox drops a category placed inside it**: the module adds
  the gadget's category outside the infobox.
- **Sandbox copies**: an expanded `<infobox>` reads no parameters, so a
  sandbox page keeps the infobox template's calls; `expandtemplates` leaves a
  module call inside `<tabber>` unexpanded, so each such call is expanded on
  its own.
- **A rules fact needs a unique name** (`tome_rules` was taken by the Tome
  bonuses; the points rule is `tome_points_rules`).
- **In the browser pane, ResourceLoader stalls while the pane is hidden**: set
  a viewport before measuring there.

## Cards read well (W26)

The style list for every bot card. Decisions in `context/decisions/cards_w26.md`.
Each comment the maintainer makes on the review sheet becomes a rule here,
applied to every table of its kind.

- **A quantity comes before its item**: `1x Crimson String`, `1.25 Kx Platinum
  Bar`, through `{{Numdisplay}}`. A price in a resource is a quantity too:
  `4.64 Kx Dead DNA`, never `Dead DNA: 4.64 K`. A picture alone before an
  amount (a coin and its price) is the game's own form and stays.
- **A card reads name, small fields, text, big fields.** A small field (a
  number, a level, a short word) is a chip under the name. A big field sits
  at the card's foot under a rule, label beside value, pushed to the bottom
  so a row's costs line up: its head says cost, price, currency, item,
  liquid, material, ingredient, recipe or requirement, or its value holds a
  list, an item or a picture with a name. A further text line ("Recipe From")
  follows the text. A column's `chip = 'big'` or `'small'` decides where the
  rule reads it wrongly.
- **Foot fields read at the card's own size**: values at the card text's size,
  labels at 85% like a chip's. A picture shows at the size its module asks (a
  vial at 52 px, its size in the game), capped at 80 px; a chip's picture stays
  one line tall.
- **Cards sit in a grid at every width**: `repeat(auto-fill, minmax(280px,
  1fr))`, 4 to a row at 1920 px, 3 at 1440 px, 1 on a phone. **Cards sit
  beside a page's infobox**: the card block is `display: flow-root` and the
  list never clears floats; the [Collapse] toggle is pinned to the block's top
  right corner, since floated it would narrow the whole grid. A list beside
  an infobox keeps the narrower width for its whole length.
- **Every drop table is cards** (`Module:Enemy`'s `form = 'upgrade'`). A
  name's length is measured without an editor's bracketed note.
- **Every card carries the Main Page's frame**, through the skin's variables:
  `var(--accent-1)` border, `var(--base-2)` background, 3 px corners. The
  picture sits in its box with nothing behind it (a square behind it read
  badly where the picture overflowed), and a card has **no hover effect**:
  nothing on it is clickable.
  **No per-card shadow**: a blurred shadow on every card is repainted while a
  long page scrolls (laggy on Fisticuffs). **No see-through paint on repeated
  parts**: translucent chips and labels at `opacity` made desktop scrolling slow
  (Fisticuffs' median frame 16.7-25 ms, 4.2 ms solid); chips are
  `var(--base-1)` with a `var(--contrast-3)` border and 12 px corners, labels
  opaque.
- **Every colour comes from the skin's theme variables**, so the cards follow
  light, dark and any theme that sets them; no fixed colour is written.
  **TemplateStyles on this wiki takes `var()` only where a colour goes**
  (`background`, `background-color`, `color`, and the colour inside `border`,
  `border-top` or `outline`), with a literal colour as the only fallback. It
  refuses `var()` in `border-color`, `box-shadow` and every size
  (`border-radius`, `padding`, `font-size`, `gap`), a nested `var()`, and a
  variable the stylesheet defines itself. A theme that reshapes cards does so
  from the skin's own stylesheet, targeting the `gt-` classes.
- **A card's name is the row's name, never its picture.** A picture drawn by a
  template (`{{Icons}}`) measures as text: give its column `role = 'image'`.
- **A value never runs past its card**: a chip wraps and keeps its line breaks.
- **Every table and board has a title.** One drawn without a caption takes
  its title from `Module:GameTable/titles.json`, keyed `<module>|<table name>`
  (a board's id; `*` matches any run of text). A new table adds its key there,
  worded like the article's heading over it; a table with no name passes a
  default caption in its own module. An article's `|caption=` stands over both.
- **On a phone a table's caption wraps** and stays in view while the table
  scrolls, so its [Collapse] is on screen.
- **The check and the sheet stay.** `wiki-check cards` renders
  every article drawing through `Module:GameTable` and reports a quantity
  after its item, a leaked placeholder, an empty field, a narrow table at full
  width, a nameless card and an untitled table; it reports nothing on a
  finished change. `User:BigCoight/sandbox/Card Review` draws three sample
  cards from every table still under review through `Module:GameTable/review`
  (`gt_rows=`); agreed cards leave it.

## Files

- **An upload is a wiki write**: planned and shown first, sent only with the
  maintainer's go. The bot's account holds `upload` and `reupload`; the wiki
  takes `png`, `gif`, `jpg`, `jpeg`, `webp` and `svg`, up to 104,857,600 bytes.
- **One picture index per build.** `wiki-pictures --version N` writes `exported/<v>/pictures.json` from the game's sprites, the wiki's files (by SHA-1, then by name) and `overrides/wiki/row_pictures.toml`; the changelog, the bonus lists and every subject read a row's picture there, never a picture rule of their own. Run it after `images` and after any picture upload: `wiki-changes` and `wiki-data` stop on a build without one. A row the game draws nothing for records why (`none`); `update-checklist` part 6c lists rows with neither, and `wiki-files --pictures` uploads what the index finds missing.
- **No duplicate.** Ask for the file's SHA-1 first
  (`list=allimages&aisha1=`). An identical file under another name is used, not
  uploaded again.
- **No overwrite without a go per file.** A new version of an existing file
  keeps the old one in its history, and a file another editor uploaded is shown
  to the maintainer before it is replaced.
- **Embargoes.** Extractable is not publishable: nothing listed on
  `IdleOn:Embargoes` or its subpages is uploaded.

## Deleting

- **The bot deletes only subpages of its own account's `User:<account>/sandbox/`**,
  a limit the client enforces. Nothing else is deleted by the bot; anything
  else is the maintainer's to delete.
- A sandbox page another account has edited, or one linked or transcluded from
  outside the sandbox, is refused and listed.
- The maintainer names each page to delete. A deletion is reversible:
  `Special:Undelete` restores the page and its history.

## Checking before and after

- **Tests: the files your change touches, never the whole suite** (the
  maintainer's rule). `pytest -q <files>` for the modules and subjects you
  changed and any test that imports them; `ruff` and `mypy` on the files you
  changed. The whole suite runs only when the maintainer asks.

- **Render before handing over.** `action=parse` with `text=` renders against
  the live wiki and saves nothing. Reproduce the caller exactly: fill a
  template's parameters as the real call would, and join rows as Cargo does.
- **A module stores Cargo rows with** `frame:callParserFunction('#cargo_store', { '_table=<Table>', Field = ... })`: the table is the first, unnamed argument.
- **A data page that renames a bonus waits for the articles naming it**: `wiki-update`'s render check refuses the data while an article's `bonuses=` names the old name. Edit the article first (one error row shows until the data follows), then send the data.
- **`#cargo_query` expands its `default=` before the query runs, and a page's first `#seo` wins**: a template that sets `#seo` never sits in a Cargo default.
- **A page drawing many quest or item tables stays under the 2 MB include cap only without `ItemDisplay` hover cards** (one `NPCQuestTable` reaches 212 KB).
- **A draft script never holds Lua in a Python triple-quoted string containing `'''`**: it turned `"'''" .. one.name .. "'''"` into literal code on the page. A render check scans for the module's own source text (`.. one.`, `local `), not only `class="error"`.
- **The bot account recreates a Cargo table itself**: API `action=cargorecreatetables` with `template=<the store template>`, then a null edit of the storing page refills it.
- **A card table whose notes page uses `note=` needs a Notes column** (`{ kind = 'note', id = 'note', role = 'long' }`) until GameTable places a card's note under its text; without one the note fills the first cell, which on a card is its picture.
- **When the game's text and the game's effect disagree, the page shows the effect and says why.** Both come from the code (a description reading "% All Stats" while the code adds it to fewer stats; a "{x" multiplier the code applies as a percentage). Show the value the code applies, keep the game's wording visible, and add a short labelled note: what the text says, what the code does, the rule that does it. It is the game's mismatch, not an editor's: the note is generated with the data, never hand-written on a notes page, and the case is added to issue #2 for Lava with the maintainer's go.
- **An override's claim about the game is tested against the game on every build.** "This row is filler", "there are seven chapters", "this index is unused" each states the check it rests on (an empty row, a placeholder name, a count), and the code refuses or reports when the build contradicts it. On 1.23 the Spelunking chapter override still called chapter 7 the game's padding after the game filled it, so Chapter 7 never reached the wiki.
- **The changelog compares a curve, growth, range or formula whole** (`Meta.whole` and its sentence), aligns a position-keyed table's rows by content, and keys a removed row of such a table `old N`.
- **A refused read is never silent.** Every catch of `RuleRefused` reports through `Repository.refused`, re-raises, or opens with `# Probe:` (a test fails otherwise). A save read nothing binds takes a new account's value (`core/logic/new_account.py`) and is recorded; a readout of the player's own figures is declared with `player_state` and carries a generated note. A field that loses its value on a send is a FLAG, and the changelog holds any repository with a reported refusal.
- **Before sending a data page, diff every table, row and key against the live page**, and stop on any change you did not intend. A page built where a fact failed (`extract` says `failed`) sends nulls over live values: build where the facts read, or wait for the branch that fixed them.
- **A coin price passed to `{{Coindisplay}}` from Lua is written with `%.15g`**, not `%.17g`: 17 figures turn 1e35 into 9.9999999999999997e+34, which the coins split into 99s.
- **`wiki/` holds handed-over pages only** (templates, modules, notes and data pages with a `_pages.json` entry): never an article's copy or a generated `data.json`; drafts go to `.claude/context/drafts-<task>/`. `handover.save_local(title, text)` is the one way to write a page there and refuses an article or a `Module:*/data.json` at that moment; `wiki-check folder` lists any file that would stop a send.
- **A bonus term no table names is named in `overrides/names/named_bonuses.toml`**, never by a hand row on a notes page; a test checks every amount its text states against the game's rule.
- **`wiki-data --only` and `wiki-update --only` build only the pages whose title holds the text.** A subject that cannot be built is refused and named, and every other page still builds and goes; the run exits 1. A subject reads a fact it cannot build without through `needs(value, "the <name> code fact")` (`core/wiki/subject.py`), never `assert`; a missing one refuses its own page as `fact missing`. A page that read a code fact the build lacks is held (`State.FACT_MISSING`), naming the fact; `--accept-missing-facts` is the maintainer's word to send it anyway.
- **A send checks only the pages a change reaches.** The readers rendered before the go are the pages a changed row names, the articles whose text quotes a changed row's name or id or names a changed table: no sample of untouched pages (one changed item checked 81 of Item data's 3,241 readers). `--scan-all` is the full sweep. Every changed page's diff is printed table by table before the go, and a `FLAG` marks a change nothing the page reads explains, or a table that loses half its rows.
- **Patch day is one command: `update`.** It runs every step of a build (server snapshot, extract, facts, export, logic, archive, images, changelog, update report, wiki data, wiki changelog, checklist) and refreshes `exported/latest/` only from a clean newest build; it writes nothing to the wiki. `update --wiki-reads` adds the picture index, which reads the wiki. A crash resumes: run it again. After a merge of `main`, `update --version N` re-runs only the steps whose code changed. Read the last `.claude/context/updates/N.md` first, and confirm the Steam install is on the new build before it runs.
- **Update day starts with `update-checklist --version N`** (read-only): what the build gained that nothing reads, the models reading fewer columns than a table holds, the facts that broke and the pages reading each, repositories short of rows, the pages that would change, renamed rows and their page moves, pictures the wiki lacks, notes that match no row, the patch notes beside the changelog. The order: capture; regenerate facts on `main`; checklist; fix models and facts; pictures in one `wiki-files` batch; data pages in batches with the maintainer's go (`wiki-update --changed-only`); articles; the changelog (`wiki-changes <old> <new> --rebuild`, then `wiki-upload --tree changes` with a go: `Changelog/<new>/<repository>`); a review in `.claude/context/updates/N.md` that the next update reads first.
- **`wiki-update --changed-only` builds only the pages that read something that changed** (traced while pages build, `_reads.json` beside the build's pages); a page whose own code, the shared page-writing code or the overrides differ from the recorded ones, or that was never confirmed equal to the live page, is built too.
- **A cell's text never starts with a space.** A card draws a long cell on a
  line of its own, and a line starting with a space is preformatted (`<pre>`,
  monospace in a box); a bare `+` after a table's `|` is a caption. Start such
  text with `<nowiki/>`. After a publish, scan the render for `<pre` as well as
  for errors, and check the change itself renders, not only that nothing broke.
- **Scan the render for `class="error"` and `scribunto-error`.** A Lua error is
  not the only kind: `#ifexpr` reports `Expression error` the same way.
- **Load a draft module without saving it:** `action=scribunto-console` with
  `title`, `content` (the draft), `question` and a CSRF token (needs a login;
  saves nothing).
- **Test in the maintainer's sandbox**: a subpage of the logged-in account's
  `User:.../sandbox/<Subject>`. Pages there get no categories, because of the
  namespace guard above.
- **After publishing:** purge every page that transcludes the changed template
  or module (`wiki-purge --embedding "Template:X" --upload`). Then parse a
  sample and report measured counts: rows drawn, errors found, links resolved.

## Where the work is

- **Finding data**: the app (`python -m idleonwikibot app`) has `/find` (a
  value, wherever the export holds it), `/catalogue` (every repository and
  its source), and `/not-yet-read/tables` and `/not-yet-read/code` (what no
  repository reads yet). Use them before reading the bundle by hand.
- **A new code fact is a shape first**: `/capture?find=<a string>` in the app
  draws the code, and saving a shape writes the declaration and its test; a
  hand reader only where no shape fits (`docs/adding-a-data-type.md`,
  "Shapes"), and it builds its record through the shared helpers in
  `core/extract/code_literals.py`. Hand readers break across builds far more
  often than shapes, and show nothing on `/facts/code`. `/facts` shows a fact
  over every archived build. The shapes and `facts/` are moving (Collect,
  PerBranch, Join, Run): merge `main` before touching a fact.

- **A worker merges `main` into its own branch** whenever `main` moves, and
  before adding code on top of it. It never merges its branch into `main`;
  the architect does.
- **Wiki work branches from `main`.** The wiki branch `item-templates-of-our-own`
  was merged into `main` at `32063b3`. `wiki/` holds the local copies of the
  bot's pages, and `wiki/_pages.json` maps titles to files.
  `idleonwikibot/core/wiki/client.py` is the API client: `read`, `read_many`,
  `edit`, `null_edit`, `log_in`.
- Commands: `wiki-data` (the `data.json` pages), `wiki-pages` (create
  presentation pages, once), `wiki-edit-once` (one article, one edit, no marker),
  `wiki-item-migrate`, `wiki-upload`, `wiki-changes`. Every one prints its plan
  and sends nothing without `--upload`.
- Maintenance commands: `wiki-sandbox --write` (local files into the account's
  sandbox, `--upload` to save), `wiki-purge` (purge or `--null-edit` the pages
  that transclude a template), `wiki-check cards|help` (read-only),
  `wiki-help-index`. Each prints its plan and sends nothing without `--upload`.
- An article migration carries its notes word for word: notes carried word for word, store calls counted before and after, text
  between rows refused, idempotence checked, and the page re-read at write time.
- **Use the default archive root.** A relative `--archive-root` loses the
  version labels.
- The game's code is `N.js`: `idleonwikibot.core.extract.source.load_bundle()`
  returns it, and `archive/bundles/` holds every build's. **Display order is
  often an order list, not table order**: the Royal Armory draws `ArmoryUpg`
  through `CustomLists.Research[43]`. Find the index expression the screen uses
  before trusting a table's order.
- Commit only when the maintainer asks. Never push, and never edit
  `RELEASES.md`.

## Open on the wiki

- Nine store modules (`ItemData`, `ItemSourceData`, `Companions`, `ArcadeShop`,
  `AutolinkTerms`, `SpelunkingRocks`, `SpelunkingTunnels`, `Talents`,
  `TalentTabs`, `Tome`) still name `{{XStore}}` in a comment and store a blank
  row when re-parsed. The fix is comment-only, built on live, and waits on the
  maintainer.
- `Module:ItemSource/data.json` and `Module:ItemUses/data.json` are 1.21 on the
  wiki; the other subjects are 1.22.
- The old NPC tables: `NPCs` holds 4 rows, from pages whose NPC the game does
  not hold (Architect Toucan, Killroy, Mobile Phone, Portale Peacock). `Quests`
  is empty and nothing reads it.
