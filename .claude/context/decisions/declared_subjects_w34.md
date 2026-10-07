# W34: subjects declared in Python, drawn by one generic table

The read-only survey before any code is `.claude/scratch/W34/survey.md`
(measured 2026-10-06, 1.22 and the live wiki). Answers below, given by the
maintainer on 2026-10-06 in a question round; each shows the reasoning it was
chosen on.

## Measured

- 81 live modules require `Module:GameTable` (78 call `T.draw`); 256 `T.draw`
  calls; 5 `T.cards` boards; 585 article `#invoke`s of those modules.
- 95 calls need only the agreed column kinds. The other 161 need one or more
  of: a value worked out in Python (50), group heading rows (34), a list in a
  cell (29), a text filled from other fields (29), a quantity with its item
  (26), another template in a cell (18), Lua only (14), entries side by side
  (12), a note used as data (12), a picture with its name (10), a text with
  its cost lines (8), rows from the article's arguments (4).
- 68 `Data:` notes pages, 1,891 `TableNote` calls, none setting a heading or
  an order; 8 note templates store to Cargo.
- Divinity's styles and offerings, declared and drawn by a draft `p.table`
  through TemplateSandbox, render byte-identical to the live module.

## Decisions

1. **A value the Lua works out today is said in the declaration**: fixed words
   and decimals as options on the kinds (`col.amount(..., decimals=3,
   after="x")`), anything else as `value=`, a Python function of the row whose
   result is published in the row. The rule then lives in Python, where it is
   tested.
2. **A cell holding two things is an option on its kind**: `quantity=` on
   an item, `fill=` and `costs=` on a text, `name=` and `link=` on a picture.
   Every case the survey found is one of those four shapes. No general
   `parts` column.
3. **A list in a cell is a kind**: `col.list(head, field, <kind>, sep=)`
   draws any kind over a list field.
4. **Another wiki template in a cell is one kind**: `col.template(head,
   "ClassIcon", "{class}", size=38)`, its arguments filled from fields. No
   kind per template.
5. **Group heading rows and entries side by side are table options**:
   `group=` (the field a heading follows, with the heading's text and heads)
   and `per_row=`.
6. **Declared rows sit beside their declaration**, in `_tables.<table>.rows`.
   They never clash with a key an unconverted module reads, so no live page
   draws wrong during a conversion; a subject's old keys are removed once
   nothing reads them.
7. **Editors do not change headings or column order from a notes page.** An
   article picks columns and their order with `columns=`; a heading changes in
   the subject file, the one place that says what a column is called. This
   settles the brief's open item 6.
8. **The 8 Cargo-stored note templates are declared as notes sources as they
   stand**: template, Cargo table and key. Editors' syntax and the Cargo
   readers stay; moving them onto `TableNote` would be a migration of its own
   (NPCNote is on 73 pages, QuestNote on 48).
9. **16 modules keep the Lua no declaration can say**, each named in its
   module with why: Cargo and page machinery (Arcade, Bestiary, Bonuses,
   Bosses, CardTable, Enemy, ItemTable, ItemUsedIn, QuestItems, SetTable,
   Skilling, Spelunking), rows from the article's arguments (Alchemy
   shopCosts, Caverns grid and drawn), editors' row templates (Farming
   marketCalc, Summoning battles). Their other tables are declared.
10. **The step-2 examples are Divinity, Research and Zenith Market**:
    Divinity as agreed; Research for the board (four tables in the agreed
    kinds and the grid); Zenith Market for a per-level table.
11. **`wiki-preview` publishes the subject's real data page first**, then
    writes a sandbox page holding the bare calls. With decision 6 the real
    data page keeps every key the live module reads, so publishing it first
    changes no live render. (Overrules the recommendation of draft data in
    user space.)
12. **A subject with no generic table is still a `Subject`**, discovered like
    the rest and publishing through its own `publish()`: Area, Companion,
    Glyphs, Item, ItemExtras, ItemRecipe, ItemSource, ItemUses, NPC,
    NPCDialogue, Quest, Talent, TalentTab, Trapping, Worlds.
13. **The subjects move to `idleonwikibot/subjects/` in step 3**, as one
    rename with the conversion, after the three examples are agreed.
14. **The picture check runs in the commands, not in pytest**: `new-subject`,
    `wiki-preview` and `wiki-data` ask `api.php` for every declared picture
    and stop listing the missing ones for upload. The generated test stays
    offline and checks every declared column has a value on the current build.
15. **The column kinds' Lua lives in `Module:GameTable`** beside `T.draw` and
    `p.table`: a contributor adding a kind edits one module.
16. **Picture file names are worked out in Python** and published in each row,
    so the bot can check each file exists before publishing, and a rule may be
    any Python function.
17. **Game text is split as today**: Python replaces the underscores; Lua's
    `T.text` draws `@` breaks, marks and glyphs.
18. **`Module:Autolink` is opt-in per column** (`autolink=True`), so a
    converted page renders as it did; turning it on is a listed render change.
19. **A notes page defaults to `Data:<Subject> Notes`**; an existing page
    with another spelling keeps its title, named in the declaration. No page
    moves.
20. **A declared table states its caption in Python**; its
    `Module:GameTable/titles.json` entry is removed when it converts. An
    article's `caption=` still stands over it.
21. **`col.number` writes plain digits**; `commas=True` writes an exact price
    in full with separators, as the guide's Numbers section asks.
22. **Captions and column ids of a converted table are the live ones**
    ("Styles", "Sacrifice Costs"; `id="level"`), so the render and every
    notes line naming a column keep working.

## Batch 2 (asked 2026-10-06)

23. **Batch 2's twelve byte-identical subjects go straight to live** as batch
    1 did (Bubba, Orion, Poppy, Minehead, Clamworks, Salt Lick, Tesseract,
    Upgrade Vault, Big Fish, Legend Talents, Grimoire, Gallery), and every
    converted table's `titles.json` entry is removed, batch 1's included.
    Accepted differences: Minehead's `image=` note for opponent 22 is no
    longer read (a rule names the same file); a Legend Talents description
    note on a raised talent replaces the Research Grid line too; Clamworks'
    unused `upto=` argument goes.
24. **A note read as data inside a cell is looked for in the game's code
    first**; what the code holds becomes a repository field or code fact,
    and only what it does not becomes a note-argument part (a part drawing a
    named argument of the row's note), so the page renders as today.
25. **Output that is not a table row keeps its Lua**: Weekly Battles' boss
    tabber and UI rows, Guilds' bonus boxes, Coral Reef's nested level lists,
    and the Cargo stores of Sushi Station and Royal Armory (those two modules
    are left as they are). Each kept function says why in its module.
26. **Prose around a table is an intro or footer line**: table options
    `intro=` and `footer=` (text, or a subject method of the rows) drawn as
    wikitext and preprocessed; the words and numbers are written in Python.
27. **Batch 2's second part goes straight to live** (Minigames, Weekly
    Battles, Button, Guilds, Coral Reef, The Rift), with Minehead's finish.
    Modules with kept Lua are cut to their kept functions, each saying why;
    the others become pointers.
28. **A picture may be drawn only where its file exists** (`if_exists=True`,
    checked at render as The Rift's bonuses did), for a picture the wiki has
    not got and the game's files cannot supply; the commands report such a
    file without stopping.
29. **Of the notes read as data, only Coral Kid's King Doot line is in the
    game's code**; it stays a note argument for the wiki-wide notes task to
    move. The others (Button's bonus names and corrected task text, the coral
    names, The Rift's link targets and line, Weekly Battles' "also" lines) are
    the wiki's and stay note arguments.

## Batch 3 (asked 2026-10-06)

30. **One call that draws several tables keeps one call, through generic
    options**: `tabs=<field>` draws a tabber of one table per value (Breeding
    mobs by world); `sections=<field>` a heading and banner per value (each
    Limited Specials period); intro lines are filled from the first drawn row
    (an Events box's milestone, once-per-account and rare-drop lines); a
    table's related tables (a box's rare-chance, spawn and count tables) are
    drawn after it with the same arguments.
31. **A list in a call is an any-of filter**: a declared filter given a
    comma-separated list keeps the rows matching any listed value (Dungeon
    `rooms=0,14,16`). CardPack's `packs=` becomes `columns=` through the
    subject's call mapping, its `pass=` the roll that covers it, and its odds
    footer is filled from the drawn rows.
32. **Anvil's tab table is declared, the rest kept**: the call switch writes
    `tab=N` into each tab page's call; the picker, the template-driving
    functions (itemDisplay, forgeRows, eachItem) and the Lua API read by other
    modules (smithed, recipeFrom, usedIn, costs) stay in Module:Anvil.
33. **Boxes drawn by a template per row are declared too**: a template-per-row
    form makes DungeonItems' `{{RNGItem}}`, Dungeon enemies' `{{DungeonEnemy}}`
    and PortalRequirements' row templates declarations; Trapping's cards are
    declared with a tier-slider kind, and its `forItem` (read by
    Module:ItemSections) calls the generic table. Gemshop's Cargo store stays
    in Lua.
34. **Events is declared and compared on the live data page only**: its
    editions' builds are not extracted here, so its tables are checked against
    the published `Module:Events/data.json`, and Events stays out of the
    batch-3 publish until a run with those builds regenerates its data page.
35. **Batch 3 goes straight to live** (25 subjects; Events, Stamps and
    Gemshop left out), with the switch and the finish in one go. Accepted
    differences: the Tasks merit shops show their purchase words, and a task
    text the game ends with a space loses it. Kept Lua: Anvil's picker,
    recipe templates and Lua API; Laboratory's board; Wind Walker's drop tiles
    and medallion; Trapping's `forItem`, drawn through Module:GameTable.
36. **The data pages are made smaller, in W34's scope (asked 2026-10-06)**:
    a spread or list whose part reads a single field publishes that field's
    values as a plain list; a field holding one value across all rows sharing
    the table's filter values is published once per group under the table,
    and one the same on every row once for the table, the generic table
    filling them back in as it draws. Both go out with batch 4: a GameTable
    reading the old shape and the new, and every declared subject's data page
    resent in the new shape, compared before and after.

## Styling on the wiki, data in Python (asked 2026-10-07)

37. **Each subject's module draws its tables; data.json holds data only.**
    Module:GameTable is a library, not the one place a table is drawn.
    - `data.json` holds rows, row keys, the filter fields a call selects rows
      by, a `fields` list per table, and a picture file name only where it
      needs a lookup the bot holds.
    - `Module:<Subject>` holds every styling choice: captions, headings,
      column order, kinds, chips, roles, alignment, before/after text, cards
      or table, tabs and sections, intro and footer wording, how a game
      text's marks are filled, the notes page read. Its layout is the shape
      the JSON declarations have now, read by `T.subject(name, layout)`.
    - Three levels of control in the module: change a declared option; give
      one column a `draw` function (the bot's row and the generic drawing in,
      wikitext out); write the whole table as `p.<table>` over the bot's rows
      with GameTable's helpers.
    - Hand-over: Python writes each module once from its declaration, as a
      sandbox draft published with a go; articles call
      `{{#invoke:<Subject>|<table>}}` again; Python's declaration then
      shrinks to rows, key and filters, and wikitext built into rows moves
      to the module. The bot never rewrites a handed-over module: a new
      table's layout is drafted in the sandbox for the wiki side to merge.
    - Guards: GameTable draws a red error naming a field a layout reads and
      the data does not publish; before a data publish the bot renders every
      article calling the subject and stops on an error.
    - GameTable gains an option only where several subjects need it; a
      one-off is Lua in the subject's module.
    - The module and every layout option are documented comprehensively, in
      plain words (the maintainer's requirement).
38. **Killroy's shop and Skill Mastery (asked 2026-10-07, no preference)**:
    superseded by 37. Killroy's shop, Skill Mastery's overview and its
    editor-kept skills, and Star Signs' chart are hand-written tables in
    their modules over the bot's rows; no generic option is added for them.
39. **The hand-over's details (asked 2026-10-07)**:
    - Documentation: `Module:GameTable/doc` documents the module and every
      layout option; a Help page (`Help:Game Tables`) teaches it with worked
      examples. Both are plain words, comprehensive, synced to `wiki/`.
    - Order: a pilot first — `T.subject`, the layout generator and the docs,
      then Breeding (with the shiny bonus chip labelled "Shiny Bonus"),
      Cooking, and Killroy with its shop hand-written — reviewed before the
      other subjects follow in batches.
    - Cooking, Forging, Gaming and JellyOperator start from layouts generated
      from their declarations in this branch.
    - Articles call `{{#invoke:<Subject>|<table>}}` again: each subject's
      hand-over publish rewrites its articles' calls.
40. **The help page joins the Bot Data help set (asked 2026-10-07)**: it is
    `Help:Bot Data/Modules`, not `Help:Game Tables`, and the set's other
    pages link it. Each subject module has a `/doc` page (written by
    `wiki-module` with the module) linking `Help:Bot Data/Modules` and
    `Module:GameTable/doc`; the module's header comment names both.
41. **The remaining subjects (asked 2026-10-07)**:
    - Display text Python builds into rows (joined lists, formatted numbers,
      tooltips, bold labels) stays in the rows at hand-over: each module
      first draws exactly what the page shows today. Each subject's
      Python-built text is listed in the changes note, to move into its
      module one subject at a time afterwards.
    - Going live: a batch whose every page compares the same (the class-name
      boxes aside) goes live straight after its check, the articles drawn
      through the drafts by TemplateSandbox; a batch with a difference gets
      sandbox pages and a Changes page, and waits for the maintainer's go.
    - Subjects with hand-written modules (SkillMastery, Sneaking, StarSigns,
      Tome, Alchemy, Caverns, Farming, Summoning, the subjects with no table):
      Python publishes their rows as data-only tables, and each module reads
      them with T.rows and T.values, as Killroy's does, using generic
      layouts where a table fits them and its own Lua where it does not.
