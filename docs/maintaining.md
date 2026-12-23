# Maintaining the bot

What to do when the game updates, and how the local app's screens fit together
while you do it. This guide is ordered by task. [app.md](app.md) describes
each page; [workflow.md](workflow.md) covers capturing a build; and
[adding-a-data-type.md](adding-a-data-type.md) covers the code. Read this one
first.

Every example below was done in the app on build 1.22. Start the app with:

```bash
python -m idleonwikibot app
```

It opens on <http://127.0.0.1:8000/>. Each section names the page it uses. The
header groups the pages by task: **Update**, **Data**, **Facts**, **Wiki** and
**Tools**. Anything that takes more than a moment runs as a job: the page shows
its stage and a bar, a **Cancel** button and its output, and the strip at the
foot of every page shows what is running.

## Contents

1. [Update day](#1-update-day)
2. [Working the "Not yet read" lists](#2-working-the-not-yet-read-lists)
3. [A game table into a repository: `/label`](#3-a-game-table-into-a-repository-label)
4. [A fact from the code: `/capture`](#4-a-fact-from-the-code-capture)
5. [Finding things: `/find` and `/catalogue`](#5-finding-things-find-and-catalogue)
6. [Keeping facts healthy: `/facts`](#6-keeping-facts-healthy-facts)
7. [Releasing the change](#7-releasing-the-change)

## 1. Update day

### Run `update`

When Steam installs a new build, run `update`: **Update → Run update** in the
app, or in a terminal:

```bash
python -m idleonwikibot update
```

In the app it runs as a job. The bar counts its ten stages -- naming the build,
extracting, exporting (with a count of repositories), deciphering logic and the
rest -- and the output arrives as it is printed. Leaving the page does not stop
it, and coming back follows it again; its whole log stays on **Tools → Jobs**.
`update` does not wait behind another job: while one runs, it is refused and
says which.

![update running as a job](images/update-job.png)

It reads the installed build, extracts and exports it, and archives it. It
compares the new build with the one before and lists what nothing reads. It
writes all of this to one report, `update_report.json`, next to the build's
export. Expect it to take minutes.

**If the build is already captured, `update` stops and writes nothing:**

```
the installed build is already captured as 1.22 (49a106e5ea60, captured 2026-09-22 09:53:48)
Nothing was rebuilt. Pass --force to do it anyway.
```

The front page `/` shows the same thing ("Installed build … is captured as
1.22"). Do not pass `--force` just to get a report: it captures the build into
`archive/` again. To write the report for a build already captured, run:

```bash
python -m idleonwikibot update-report --version 1.22
```

It reads the build's `not_yet_read.json`, compares the build with the one before
it, and writes `update_report.json` without capturing. Which repositories failed
to build is not kept after the capture, so the report lists none and says so.
Where the previous build has no `problems.json`, `/report` says that every
problem listed is listed as new.

### Read "what broke" on `/report`

Open `/report`. It has three parts, read top to bottom.

![The update report for 1.22](images/report.png)

**What broke** lists three kinds of trouble:

- **Facts that refused.** A fact is a value the bot reads out of the game's code
  (a cost, a chance, a list). A refusal comes with the reader's reason and,
  where it has one, the code that came closest and how that code differs.
  [Section 6](#6-keeping-facts-healthy-facts) shows how to read one.
- **Repositories that failed to build.** A repository turns one of the game's
  tables into exported rows. A failure here means it exported nothing for this
  build.
- **Repositories with new problems.** A problem is a warning a repository
  recorded while building, such as a duplicate key or a row of the wrong width.
  Only messages the previous build did not have are listed. If the previous
  build's export has no `problems.json`, nothing can be compared, so every
  problem is listed and the page says so. On 1.22 that is 25 repositories,
  all listed because 1.21's export has no `problems.json`.

**Is a break the game's change, or a reader to fix?** Open the code the
refusal names on `/rules` or `/handlers`, and compare it with the "differs" part
of the message:

- **The same code with a renamed or moved term** is a reader to fix. The game
  still does the same thing, so the fact should still read. Examples: a loop
  variable that was `i` and is now `s`, a sum whose terms changed order, or a
  sum that gained or lost a term the fact does not use. Re-capture it
  ([section 4](#4-a-fact-from-the-code-capture)) or widen its pattern.
- **New or different code** is a change in the game: a new branch, a new term
  the value depends on, or a constant that changed. Look at the logic
  comparison of `/changelog` for that function. If the game's meaning changed,
  so must the fact.
- **A repository problem that names a row** ("RegAchieves has 490 rows, more
  than the 6 known worlds account for") usually means the game added rows.
  The message says what to edit, which is usually a file under
  `idleonwikibot/overrides/`.

### Read "what's new" and "what changed"

**What's new** counts each "Not yet read" list for this build and how many
entries are new in it. Each count links to its list, already filtered to the
new entries. On 1.22 against 1.21: 114 tables, 15 columns, 28 unnamed columns
and 179 code entries, 37 of them new.

**What changed** has one line per comparison: sections, data, logic, assets
and maps. Each line links to that part of `/changelog`. On 1.22: 1 new
section, 54 repositories changed, 21 rules added and 86 changed, and 210
pictures added and 43 redrawn. Read the data and logic comparisons for each
system you maintain. A fact whose value moved between the two builds is listed
here as well, for review: a moved value may be a patch changing a constant, or
a reader that has started matching the wrong code.

### The checklist

`/report` is the build's update page, and the front page while an update is
due or half done. Its checklist reads: captured, new tables labelled or set
aside, facts captured, changelog published, subjects published, images
uploaded, committed. Captured, tables, facts and committed are measured each
time the page is drawn; the three publishes are ticked by the run that did
them, or by hand. The ticks are kept in
`generated/updates/<label>/checklist.json`, so an update stopped halfway opens
on the first step left. "Facts captured" means every fact's history holds the
build: run `facts-history` after the update.

### Numbers and lists the bot holds about the game

No repository or subject types a number the game holds. `tests/test_constants_guard.py` fails on a
module-level number, `range` or number list that is not read from the game or declared with one of
the calls of `overrides/constants/__init__.py`: a `game_claim` (in its place's file,
`overrides/constants/<area>/<system>.py`, with the `Check` that refuses a build contradicting it), a
`column` (a field position in a section row), a `bot_parameter` or `wiki_choice` (with why, in the
module that uses it), or `pending`. Code imports a game claim by name. Inline numbers are counted by
kind (code anchor, section column, value); the values and the undeclared numbers per layer only
shrink. `python -m idleonwikibot.core.tools.checks.constants_scan` prints the counts.

A repository finds a ragged section's entry by name, `section_index("HolesInfo", "BellBonuss")`,
never by its number: the index lives in `overrides/names/section_indexes/` alone. An entry the code
reads carries `first`, the value of its own first element, and `update-checklist` part 2d lists every
entry a build moves. Part 2d also lists a "no limit" sentinel a build writes differently, and the
names a hand table holds that the build lacks; part 2e lists the ported rules
(`overrides/tables/ported_rules.toml`) whose text in the build no longer holds what the port copies.
Part 7c lists the stats of `Module:Bonuses/data.json` that hold bonuses and that no page draws.

### Pictures and animations

`update` does not cut the animated pictures. After it, run:

```bash
python -m idleonwikibot sprites --version 1.24
```

It writes the monsters, the NPCs and the scenery, each animation in the order
its code shows it (the frame rules are read from the build's code), plus
`Coins.gif` with every coin the build has, and the shops and Killroy cut from
their maps. `update-checklist` then lists, in part 6b, every animation whose
wiki file is older than the export, and any NPC sheet the wiki has no file for. Send
them, after a dry run and a go:

```bash
python -m idleonwikibot wiki-animations --version 1.24 --upload
```

A new NPC needs no line: its sheet goes to its NPC's wiki name
(`overrides/wiki/animation_files.toml` holds the scenery pictures the wiki
names by its own words, and the sheets set aside). A new vendor is one
`[[cut]]` in `overrides/wiki/shop_cuts.toml` (its map, the keeper's animation
and its box in map pixels; the wiki file is the map's name and `Vendor.gif`
unless the cut names one); the cut refuses a box its keeper no longer stands
in. After uploading, rerun
`python -m idleonwikibot.core.wiki.asset_files` so the tables find the new files.

### Row pictures: the changelog and the bonus lists

Every row the changelog and the bonus lists draw takes its picture from one index per
build, written by:

```bash
python -m idleonwikibot wiki-pictures --version 1.24
```

It reads the wiki's file list with each file's SHA-1 (read-only) and the images export,
and writes `exported/<v>/pictures.json`: for each row, the wiki file holding its sprite's
bytes, else the file its system's naming gives, else (for a repository with no rule) the
file its name gives; or the item it names; or why it has none. Each repository's rule is
in `overrides/wiki/row_pictures.toml` (`asset`, `picture`, `item`, `owner`, `none`, and
`rows` for a row drawn with a sprite no field names). `wiki-changes` and `wiki-data` stop
on a build without an index and name the command.

`update-checklist` part 6c lists, by repository, the published rows with no picture and
no recorded reason, and every sprite a rule names that the build lacks. The pictures
whose sprite and name are both known go up in one batch, after a dry run and a go:

```bash
python -m idleonwikibot wiki-files --version 1.24 --pictures
```

Then run `wiki-pictures` again, so the index finds the new files. A new system's rows
need one entry in `row_pictures.toml`: the sprite family its screen draws
(`addImgInst("MenaIconY"+i)` is `asset = "MenaIconY{#i}"`) and the wiki's naming for it.

### Publishing from the app

The changelog, the changed subjects' data pages and the images go to the wiki
from **Publish to the wiki** on the update page, or with `wiki-publish`. Three
batches, always in this order: changelog, subjects, images. Each batch:

1. **Plan** (`wiki-publish --batch subjects`): every page the batch would change,
   with its lines removed and added. Nothing is sent. The subjects' plan is
   also the update page's list of changed wiki subjects.
2. **Sandbox pass** (`wiki-publish --batch subjects --sandbox`): each changed page
   under `User:<account>/sandbox/<build>/<title>`, and one
   `User:<account>/sandbox/<build>/Changes/<Batch>` page with every changed
   line, removed red, added green, context grey. Read that page.
3. **Publish** (`wiki-publish --batch subjects --upload`): the go. The app asks for
   the batch typed back, then runs the batch's own command --
   `wiki-upload --tree changes`, `wiki-update`, `wiki-files` -- with
   `--upload`. It is refused if the sandbox pass is missing or is not what
   would be sent now. Several batches run as a chain that stops at the first
   that fails; each that succeeds is ticked.

Images have no sandbox: `File:` pages are shared. Their plan is the red file
links of the changelog's sandbox copies, which link the files the live pages
will. The sandbox pages are deleted with `wiki-sandbox --page ... --delete`.
The account and password are the credentials file's; the app never asks for
them.

## 2. Working the "Not yet read" lists

Two pages list what a build holds that the bot does not read yet:

- `/not-yet-read/tables` lists tables no repository reads, columns the game's
  code reads that no repository exports, and exported columns whose name is
  still a proposal.
- `/not-yet-read/code` lists data written into the game's code that no fact
  reads: arrays, packed number strings (`"0 6 8 11 12"`), chains of tests,
  rules that return one constant, and runs of strings.

Add `?new=1` to see only what is new against the build before
(`/not-yet-read/code?version=1.22&new=1`). On update day, start with the new
entries.

![Not yet read: code, new in 1.22](images/not-yet-read-code.png)

Each entry links to the code that reads it (`/handlers`, `/rules`) and to the
table (`/data`). The tables list puts the tables the game's code reads most
first; the code list puts the entries holding the most literals first.

### Data, or presentation?

Not every entry is game data. Something the wiki would show is data. Something
that only tells the screen how to draw is not. On 1.22:

| Entry | Data? | Why |
| --- | --- | --- |
| `BugNestInfo` (table, 15 × 3) | yes | each bug nest's spawn point; used as the example in section 3 |
| `Tower2Stats.BaseTowerCost` (code, chain of 18) | yes | each tower's base cost; used as the example in section 4 |
| `*LANG` tables, `NPCdialogue*` | no | translations and dialogue: 19 of the 114 tables |
| `AnimationOffsets`, `ExpBarHues`, `FishItemXYcoords` | no | how the screen draws |
| `["@TRADING@","__INTEL__",…]` (code array) | no | labels the screen draws over the Armory's shelves |

About a quarter of the code list's top entries are not data. **An entry that is
not data is set aside in `idleonwikibot/overrides/names/not_data.toml`**: a
section by name or pattern (`*LANG`, `NPCdialogue*`), a code entry by its kind
and the beginning of its sample, each with its reason. The lists leave it out
and count it ("listed as not data"), as they count screen positions ("23
lists of screen positions"). Add an entry there when a new build brings one
back; `not-yet-read --version <build>` applies the file.

## 3. A game table into a repository: `/label`

The example is the 1.22 table `BugNestInfo`, from the tables list. It has 15
rows of three numbers each.

### Open it

Open `/label?version=1.22&section=BugNestInfo`. You can also go to `/label` and
pick the section from the list there. The list shows each section's levels
(`15 x 3`) and the shape it most likely is.

On the left, **Detected shape** lists the section's levels, from the top: here
a list of 15 entries, each a list of 3 values. Under it are the presets the
section fits, and how rows are keyed. `BugNestInfo` is **Flat rows**.

Each column is a card:

- its name and type, and a **suggested type** as a badge (`Count?`). Hover the
  badge for why ("all 15 values are whole numbers, 0 to 15"); click it to use
  the type;
- its commonest values, wrapped, with **more** for the rest;
- under **more**: **asked**, **Refers to** (repositories whose keys the
  column's values are; only name-keyed ones are suggested, since every
  position-keyed repository has the keys 0, 1, 2…), an optional **note**, the
  bonus field for a text column, and **Read by**: the game's code that reads
  this column. **Read by is what you name a column from.**

### Name and type the columns from the evidence

Follow **Read by** to `/handlers`. `BugNestInfo` is read in
`Design_23_23_EveryScene._event_Every005Seconds`:

```
CreateMonster(
    "Bug" + round(r + 1),
    CustomLists.BugNestInfo[r][0],
    CustomLists.BugNestInfo[r][1]
)
save.MonsterHP[floor(CustomLists.BugNestInfo[r][2])] = 0
```

The handler alone settles columns 1 and 2. Column 0 needs the helper's own
code: `CreateMonster(type, node, x)` reads the spawn height from `NodeY[node]`.
That helper is neither a rule nor a handler. `/capture?find=` reaches it; the
functions it lists are named by their class and member
(`scripts.ItemDefinitions3.make`). So:

| Column | Name | Type | Why (an optional note, written beside the field) |
| --- | --- | --- | --- |
| 0 | `spawn_node` | Count | `CreateMonster(type, node, x)` spawns the swarm at this node; its height is `NodeY[node]` |
| 1 | `spawn_x` | Count | `CreateMonster`'s third argument: the swarm's x |
| 2 | `monster_slot` | Count | `MonsterHP[slot]` is reset and `MapMonstersList[slot - 1]` names the bug |

Name each field after what the game does with it, never `x1`. If nothing
settles what a column is, tick **asked**. The column then goes on the list of
questions for the game's developer, and you do not guess.

Fill in the model's name (`BugNest`), one line saying what a row is ("One bug
nest: where its swarm spawns."), its area and category. **Key rows by** is the
row's place unless a column is a name. **Rows the game never shows** leaves out
rows whose field holds a given value, and records the reason with them.

### Nested tables

`Hints` is four worlds, each a list of `[title, text]` hints: its levels read
`list of 4 entries`, `4 lists of 10-26 entries`, `62 lists of 2 entries`. The
screen offers **Nested levels, 2 deep** first. Name what each level means --
`world`, `position` -- and each becomes an `int` field of the model, filled by
the generated `build()`; rows are keyed `world:position` (`"0:1"`) unless a
column is chosen as the key. **+ level** and **- level** set the depth; any
depth works.

The other presets are the shapes the existing repositories read: **a dict
keyed by id**, **one element**
of a ragged section (with **split on** for packed strings like `"a|b|c"`),
**a flat list cut into groups** of N values, and **parallel lists** -- several
entries of one section read side by side as columns. Changing the shape reads
the section again, and the cards and rows follow.

![Labelling Hints](images/label-columns.png)

### Preview, then save

**Preview** shows each file a save would write, as a diff:

- the model `models/misc/bug_nest.py`;
- the repository `repos/misc/bug_nest_repo.py`;
- a test, `tests/test_bug_nest.py`, made from row 0;
- a change note.

It also shows the rows it would export as a table, key first (`0:1`, world
`0`, position `1`, title, text), cells cut to one line and opened by a click,
and the TypeScript interface.

**Save** asks you to confirm, writes those files into the checkout, and then
checks them. Each check runs in its own process: ruff, mypy, the new test, an
`export --only BugNestRepo`, and the wiki data pages of any wiki subject that
reads the repository. All five passed on 1.22.

### Reopen an existing repository

Open `/label?version=1.22&repo=GemShopEvolvingBundleRepo`, or any repository
by its class name. The screen opens already labelled, with its shape. A save
then rewrites only the field lines you changed, and keeps a hand-written
`build()` as it is. A `build()` the screen wrote has its key changed here; its
shape is changed by hand, with the model's level fields. A renamed field
is recorded in `overrides/names/renamed.toml`. Code elsewhere that reads the
old name is listed, not rewritten.

A save makes the app read the list of repositories again, so `?repo=` opens
the repository just saved without a restart.

![The repository reopened](images/label-reopened.png)

### What still needs a hand edit

The screen labels one table's columns. Anything else is an edit to the
written files:

- **Joining another table.** Which map a nest is on is in a second list,
  `BugNestCurrentMap[r]`, read by the same index. Reading it in is a few lines
  in `build()`.
- **A computed field**, a curve or a value from a rule. See
  [adding-a-data-type.md](adding-a-data-type.md).
- **The change note.** Check its wording before you commit
  ([section 7](#7-releasing-the-change)).

## 4. A fact from the code: `/capture`

The example is `Tower2Stats.BaseTowerCost` from the code list: a chain giving
each tower in the Worship tower defence its base cost.

### Find the code

You can reach the code three ways:

- **From `/rules` or `/handlers`.** Every rule and handler has a **capture**
  link. A rule whose name repeats its function's name, such as `Dungon.Dungon`
  (100 of the 1,722 rules on 1.22), is the whole function: it opens as the
  function's body, and a fact captured from it is declared on that function.
- **By a string the code holds**: `/capture?version=1.22&find=<the string>`
  lists the functions holding it, each with its name (a handler's name, the
  `_customBlock_` or event it is assigned to, named by its class where the
  bundle names one -- `scripts.DialogueDefinitions.make` -- or the variable
  holding it) and its size. It lists the first 200 and says how many there are
  in all; `?find=_NumberOfEnemiesTEMP` reaches 319 functions, `CreateMonster`
  the second. Choose a string few functions hold. The string is highlighted
  wherever it is drawn, and the code opens scrolled to it.
- **From a "Not yet read: code" entry**, which names its rule or handler.

Here: `/capture?version=1.22&rule=Tower2Stats.BaseTowerCost`.

![The capture view](images/capture.png)

### Click, choose a shape, name the holes

Click a piece of the code. The view looks outward from the click and offers
the largest structure around it first -- a threshold chain, an equality chain,
a screen's fills -- with one line saying what it reads ("Threshold chain: 26
steps, AnvilPAstats[2] to text"), then the clicked pieces themselves. A click
inside a dispatch branch is declared on that branch (`Branch(block, key)`), so
it needs no anchor: one click on any string of the Anvil's
`Costs2TypeAnvilPA` chain, opened by `?find=Grasslands2`, offers the whole
chain on `RunCodeOfType.Costs2TypeAnvilPA`.

Code a fact already reads is tinted. A click there says which fact captures it
("Already captured by `anvil_point_costs`"), linked to the fact drawn on its
code. Untinted literals are what is left to capture.

Each shape is already read on the build:

- **equality chain, read by key** reads a chain of `S == n ? value` tests as
  the game's own list. On this chain it reads on 1.22 as
  `{"reads": "t", "keys": {"0": 2, "1": 4, …, "8": 125}, "otherwise": 1}`.
  Tests joined by `&&` on two terms give keys such as `"0:8"`. An arm that
  gives code, not a number or a text, is refused. **This is the shape for this
  chain**; save it;
- **pieces** turns the code into a pattern whose numbers are holes. On this
  chain it makes 16 holes: `0` and `1` stay written by default, because they
  are usually arguments, not values. A selection with no number holes its
  strings instead, except a string that is the whole piece. Use it for code no
  structure fits;
- **threshold chain** runs a chain of `number > input` tests. It refuses this
  one because the tests are `==`: "compares nothing against a number";
- **screen fills** is offered where the selection tests a term and fills `$`
  in a text a statement before it drew (the Sushi Station's upgrades). It reads
  every arm after that statement, by key, and the saved test holds all of them.

**Add another piece** keeps what you have selected and adds a second place,
for a fact whose values are in several parts of the code.

### Save

Choose **equality chain, read by key**, give the fact a name (`tower_base_costs`), a place (`Construction`) and one line
saying what it is, then press **Save the declaration and its test**. It writes
`idleonwikibot/facts/world_3/construction/tower_base_costs.py` and
`tests/test_fact_tower_base_costs.py`. Run the test, then run `extract
--facts-only` for the build so the new fact reaches its sections:

```bash
python -m idleonwikibot extract --version 1.22 --facts-only
```

**A fact captured from a rule is declared on the rule.** A rule that is one
branch of a function is saved with `at=Branch("Tower2Stats", "BaseTowerCost")`
and no anchor; one that is a whole function, with `at=Block("Dungon")`. The
fact reads only that code: on 1.22 `tower_base_costs` reads in 3.5 seconds,
where the same pieces anchored across the whole bundle took 67. The pieces'
anchor list still offers a string, and choosing one reads the whole bundle
again. A fact captured from a handler or a `?find=` body is saved with the
anchor the view offers.

### When a shape does not fit

**A shape first, a hand reader last.** On 1.22, 139 of 232 facts are shapes or
rules: `Pieces`, `Chain`, `Fills`, `Collect` (a pattern matched many times,
grouped by a hole), `PerBranch` (a shape read per branch of a dispatch), `Join`
(several shapes or rules under their names) and `Run` (a formula run at chosen
inputs). Try `/capture` first; then a declaration of one of these (see
[adding-a-data-type.md](adding-a-data-type.md#shapes-reading-a-fact-so-a-rebuild-does-not-break-it)).
Write a reader by hand only when none fits:

- it finds its code by where it sits: a scene's span, a handler's window, the
  pushes before a picture;
- it reads rolls through the roll reader (`core.extract.rolls`);
- it joins readers whose parts are not shapes.

A hand reader **walks the syntax tree or the canonical tree and reads through
the shared helpers**: `literal`, `text_of`, `branch_value`, a shape's holes,
`facts.shapes.links.read_on` for a pattern on the canonical tree, and
`core.extract.code_literals.written` for how a node is written. Its values are
then marked on `/facts/code`. **No regex over the bundle**, nor a tree-sitter
`#match?` predicate: `tests/test_no_regex_over_source.py` fails on one, and its
allow-list names the few uses on a value the tree already isolated.

A hand reader goes in `idleonwikibot/facts/<place>/<name>.py`, beside the
shape-declared facts, as a function that takes the pointed node and the bundle
and returns the record. `new-fact` drafts one from a string the code holds
once (**Tools -> Commands -> new-fact**, or "Draft a fact" beside new code on the
update page):

```bash
python -m idleonwikibot new-fact killroy_weekly_ball_limit --string "balls..._Come_back_next_week!" --place Killroy --version 1.22
```

It writes the declaration, its record model, a one-row repository
(`OneRowFacts`, in `repos/_core/` until its place is chosen) and a test. The draft's reader returns the code around
the string -- the largest expression holding it, at most 400 bytes -- as the
record's one field, `code`; replace it with the values the game holds there.
A string held more than once is refused, with each place listed. Otherwise copy
the closest existing reader. A **screen that fills
a text's `$` place by place** (the Sushi Station's upgrades, the Compass, Mr
Minehead) is declared with the `Fills` shape in `facts/shapes/fills.py`. That
is a few lines of declaration (see
`facts/world_7/sushi_station/sushi_upgrade_fills.py`), not a hand reader; `/capture` offers it
as **screen fills** where the selection tests the screen's term.

## 5. Finding things: `/find` and `/catalogue`

### A value you saw in the game: `/find`

Type what the game shows. `/find?version=1.22&q=Arctis nods` finds the text in
the research-grid fact's record and in the handler that writes it, with `_`
read as a space:

![Finding a text](images/find.png)

**A number is also matched as the game displays it.** "How a number is read"
lists the forms, each a way the game turns a stored value `s` into the `x` you
typed:

- **stored**: `s = x`;
- **complement**: `100 − s = x`;
- **fraction**: a fraction shown as a percentage, `s × 100 = x`, so 0.001 is
  found by `0.1%`;
- **complement-fraction**: `(1 − s) × 100 = x`;
- **percent**: hundredths shown as a percentage, `s ÷ 100 = x`;
- **percent-reciprocal**: `100 ÷ s = x`;
- **reciprocal**: `1 ÷ s = x`, so a stored 1000 is found by `0.001`;
- **rounded**: `s` reads as `x` after rounding or truncating to `x`'s digits. Searching `0.1%` on 1.22 finds the Armory's
`0.1` and every 0.001 drop chance in the drop tables, each under the form that
matched it. Every hit links to the row (`/data`) or the code (`/rules`,
`/handlers`).

### Where does X live?: `/catalogue`

`/catalogue?q=armory` lists every repository and fact whose name or
description matches, with its source (a table, the code, or derived from
other repositories), its category, and how many wiki pages read it:

![The catalogue](images/catalogue.png)

A repository's own page, such as `/catalogue/ArmoryUpgradeRepo`, shows:

- its files and the tables it is built from;
- its fields;
- its row count on each exported build;
- the wiki subjects that read it;
- every rule and handler that reads its tables, with the columns each reads.

## 6. Keeping facts healthy: `/facts`

`facts-history` reads every fact on every archived build and records the
value, or why the reader refused:

```bash
python -m idleonwikibot facts-history
```

The first run parses every archived bundle: about 50 minutes for 53 builds
with the default 4 workers. A later run reads only what is
missing: a fact whose declaration changed, or a build not seen before.
`/facts` shows the result, and `/facts?fact=<name>` shows one fact's builds as
runs, one value per run.

![Facts across the archive](images/facts.png)

**Refuses after reading** is the column to watch. It means the fact read on
an earlier build and refuses on a later one. On the 53 builds up to 1.22, five
facts do: `crop_rules`, `boss_rules`, `anvil_recipe_unlocks`,
`summoning_discounts` and `weekly_shop_picks`, 31 builds in all.

**Changed in** lists the builds where a fact's value differs from the last
build that read it.

### Reading a refusal

A refusal names the piece that failed, the holes it lacks, the code that came
closest and how it differs. This one is a draft of the Armory's declaration,
read on 1.20b:

```
piece 14 (holes: support_row, support_base) matches nothing; holes not found:
none; nearest at byte 11040097 (87% alike):
`if (e == "SupportEXP" || e == "SupportCollection") {
    return (RoyalG("ArmoryUpgBonus", 43, 0) / 100 + 1) * 200
}`
```

"holes not found: none" means every value the fact wants is in the nearest
code. What differs is the shape around those values: on 1.22 the same return
has one more term added (`+ JellyOperation(...)`). So the reader was too
narrow. The fix is a pattern that allows any other terms, `... * $support_base
+ $$$`, not a new reading of the game.

### See where a fact reads: show in code

`/facts?fact=<name>` has a **Show in code** link (and each run of builds has
an **in code** link), and a published repository's page in `/catalogue` has one
beside its declaration. It opens `/facts/code?fact=<name>&version=<build>`: the
function the fact reads, drawn as `/capture` draws code, read live on that
build.

- A **piece** is outlined with a dashed line. A **hole** is filled and labelled
  with the value it read: `climbChance = 0.5` sits on the `.5` in the code.
- A **threshold chain** marks each number the input is compared against with
  the value below it, and the chain's outline says what it gives from the
  last threshold up. A **keyed chain** marks each arm with its keys; a
  **screen's fills** mark the arm each key is filled in.
- The build picker lists every archived build; where `facts-history` has read
  the fact, a build is marked `read` or `refused`, and the page opens on the
  newest build that read. A build is parsed on its first view (7 to 9
  seconds) and kept.
- Where the build **refuses**, the refusal is printed as in the report, the
  pieces that did match are marked, and the **nearest candidate** is marked in
  orange. The parts of the pattern that differ from it are in the refusal's
  `differs:` text, not marked in the code: a part the code lacks has no code to
  mark.
- A **rule** fact outlines each branch or function it keeps, labelled **a
  formula, run as code**: the fact stores the text and a repository runs it.
- A fact with a **hand-written reader** is marked value by value: each value
  sits on the code a shared helper read it from (`literal`, `text_of`, a
  shape's hole, a pattern read on the canonical tree). A value more than one
  place gave is marked with a dashed line at each; none is guessed. The note
  says how many of its values are marked. A reader whose values lie in several
  functions has a **function** picker; it opens on the one holding the first
  mark.
- A **Collect**, **PerBranch**, **Join** or **Run** fact marks its holes, its
  branches, its parts or its formula as a shape does.

Use it first on a refusal: open the last build that read and the first that
refused, and compare the marked code.

### A changed value

A value that changes between two builds is listed on `/facts` and in the
update report. Open both builds' code with **in code** on the fact's runs, or
on `/rules`:

- if the constant moved, the patch changed it, and the new value is right;
- if the code around it moved, the reader may now be matching something else.
  Re-capture the fact, or narrow its anchor.

### Re-capturing

Open the fact's code with `/capture`. Select the same piece, and check that the
holes read what the old declaration read on the builds where it worked. Save it
under a new name, or overwrite the old declaration by hand. Then run
`facts-history --only <name>` and compare the two.

## 7. Releasing the change

### The change note

Every change that alters the export carries a change note: one file under
`.claude/changes/`, named after the change, with this header:

```markdown
---
bump: minor        # minor: a new capability; patch: a fix
format: false      # true if the exported data's shape changed
renderer: false    # true if the deciphered rules' text changed
---
- New repository `BugNestRepo` (Misc), from `BugNestInfo`: 15 rows, 3 fields.
```

`/label`'s save writes one for you. Check its wording.

**`format` is measured, not judged.** Export one build with the old code and
with the new, and compare the keys of every exported file. A new repository is
`format: true`. Rows added to an existing repository keep its shape, so they
are `format: false`. `renderer` is measured the same way, by comparing the
deciphered rules' text. `release`, run on `main` after a merge, numbers the
version from the notes; never edit `RELEASES.md` by hand.

### Committing from the app

**Tools → Commit** lists every file changed since the last commit, each with its
diff, and runs the tests that touch them -- the changed test files and every
test that names a changed module. Everything is ticked except `.claude/`. Write
a message and press **Commit**; if a touched test failed it asks again.
**Push** is a separate button and asks again. **Undo this commit** takes back
the last commit the app made, while nothing came after it and it is not
pushed; its changes come back to the list.

![The commit view](images/commit.png)

### Refreshing `latest/`

`generated/exported/latest/` is the newest build's export, committed so that
`git diff` shows what a patch changed. `update` refreshes it as part of the
capture. A change merged between patches does not refresh it: re-export the
newest build with `--latest`, which mirrors it onto `latest/` afterwards. Then
commit `latest/` on its own, saying what moved.

```bash
python -m idleonwikibot export --version 1.22 --latest
```

### Handing a new repository to the wiki side

A repository only reaches the wiki through a wiki subject: a module under
`idleonwikibot/subjects/` that turns repository rows into a data page. A new
repository has no subject, which is why the labelling screen's check says "No
wiki subject reads BugNestRepo". [adding-a-wiki-table.md](adding-a-wiki-table.md)
covers adding one. [publishing-to-the-wiki.md](publishing-to-the-wiki.md)
covers what the bot may write to the wiki, and the commands that send it.
