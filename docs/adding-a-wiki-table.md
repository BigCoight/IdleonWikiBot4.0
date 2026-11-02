# Adding a wiki table

A table on idleon.wiki is drawn from the game's data in four pieces:

1. **A subject**: a Python class saying which repositories the tables draw.
2. **Its data page**, `Module:<Subject>/data.json`, which the bot publishes:
   every table's rows, key, filters and values.
3. **Its module**, `Module:<Subject>`, the wiki's: how each table looks
   (`T.subject(subject, layouts)`, documented on `Module:GameTable/doc`, taught
   on `Help:Bot Data/Modules`).
4. **One call on the article**: `{{#invoke:<Subject>|<table>}}`.

**Data is the bot's, styling the wiki's.** A new subject starts with its
layouts in Python, as this guide describes (columns, captions, options), so
the bot can preview it whole. Once it is published, `wiki-module <Subject>`
writes the module's first version from those layouts, and the subject is
handed over (below): its tables become data-only, and the wiki maintains the
module. **The bot never rewrites a handed-over module.**

The data comes from repositories ([adding-a-data-type.md](adding-a-data-type.md)).
A table that needs data no repository holds starts there.

## Handing a subject to its module

1. `python -m idleonwikibot wiki-module <Subject> --out wiki/Module_<Subject>.lua`
   writes the first version: each table's layout, the declaration without its
   data. A box's formulas are read from the table's `values`
   (`{ value = 'exp_to_next_lv' }`); a heading computed from the rows is
   flagged in a comment, to be read from `T.values`.
2. The subject's tables become data-only: `Table("mob_rows", key="name")`,
   with `filters`, `range` and `notes` where they had them, `pictures` naming
   the fields that hold a file name (the bot checks those files), `fields`
   where the rows are a repository's, and `values` for a formula or a text
   the game writes. Every field the layout reads must be a row's field: a
   picture's file name (`<id>_file`) becomes one, and wikitext Python built
   into a row (a joined list, a formatted multiplier) moves to the module as
   a `draw` function.
3. Compare every article's tables, drawn through the draft module, with the
   live ones. A layout reading a field the data no longer publishes draws a
   red error naming it.
4. Publish the data page (keeping the keys the live module reads, where it
   reads any), then the module, then the articles' calls, then drop the old
   keys. `wiki-update` renders every reader with the new data before it sends
   anything, and stops where a page would show a new problem.

A data-only row publishes every field of a mapping as the subject wrote it:
a plain string keeps its underscores; the game's text (`GameText`) is read as
`said` reads it.

## Start with `new-subject`

```bash
python -m idleonwikibot new-subject JadeEmporium --repo JadeEmporiumUpgradeRepo
```

It writes the subject in the subject shape (`.claude/rules/subjects.md`): a typed
row model per table at the top, keeping the repository's field names so the columns
read them as they stand, and each table declared over its View
(`idleonwikibot/repos/<subject>_page_views.py`, written beside it: the repository's
rows as they stand, the place for any join or maths the page comes to need). It has
one column per model field, **row 0's value written beside each**, a test, the notes
page's first text (`wiki/Data_Jade_Emporium_Notes.wiki`)
and the data page's row in [publishing-to-the-wiki.md](publishing-to-the-wiki.md).
`--section JadeUpg` starts from a section instead and writes the repository
first. Each column's kind is a first guess from its field's type: read the
value beside it and choose.

Then look at it on the wiki:

```bash
python -m idleonwikibot wiki-preview JadeEmporium --upload
```

It checks every picture the tables name is on the wiki, publishes the data
page, writes `User:<you>/sandbox/JadeEmporium` holding one call per table, and
prints the link. When the tables read right, the article gets the same calls.

**The same start, in the app**: `/subjects/new` ([app.md](app.md#new-subject--subjectsnew))
shows each repository's fields with rows 0 to 4 beside them, offers every kind
below with its options, and previews the tables as the wiki draws them --
`wiki-preview <Subject> --draft <file> --render <dir>`, which renders through
`action=parse` and writes nothing to the wiki. Its **Write the subject** writes
exactly what `new-subject <Subject> --draft <file>` writes from the same draft.

A field holding a record is drafted as one column per sub-field
(`col.amount("Scaling X1", "scaling_x1", value=lambda row: None if row.scaling
is None else row.scaling.x1)`), and a list of records as one `list_of` drawing
each entry's fields; a field no kind draws as it stands (a mapping of records)
is named in a comment over the columns.

## A subject

```python
from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table


class Divinity(Subject):
    """Divinity's styles and offerings."""

    styles = Table(
        DivinityStyleRepo, key="name", caption="Styles",
        columns=[
            col.picture("Style", file="Divinity Style {name}.png", size=57),
            col.amount("Level Requirement", "level_required", id="level"),
            col.text("Description", "desc", id="text"),
        ],
    )
```

- The class name is the wiki module's: `Divinity` publishes
  `Module:Divinity/data.json`. `name = "..."` sets it otherwise.
- **A subject is found, not listed**: a `Subject` class in a module under
  `idleonwikibot/subjects/` is published.
- `Table(<repository>, key=...)` draws the repository's rows, one per key, in
  its order. `rows="<method>"` names a method of the subject returning the rows
  instead, for rows filtered, joined or ordered.
- `key` names the field that names a row: notes match it, and a row's level box
  is named by it.
- `caption` is the table's title. An article's `caption=` stands over it.
- A column's `id` defaults to its field. A table converted from a module keeps
  the module's ids, which its notes already name.

## Columns

Each column is a kind: a heading, the field it reads, and options.

| Kind | Draws | Example |
|---|---|---|
| `col.plain` | the value as it stands | `col.plain("Shape", "name")` |
| `col.name` | a name; one in capitals gets capital initials | `col.name("Name", "name")` |
| `col.amount` | an amount as `{{Numdisplay}}` draws it | `col.amount("Max Level", "max_level")` |
| `col.number` | a number written in full; `commas=True` for an exact price, `format="%.2f"` | `col.number("Pleased", "divines_pleased")` |
| `col.chance` | a probability, as `{{Chancedisplay}}` draws it | `col.chance("Drop Rate", "chance")` |
| `col.text` | the game's text: marks filled, `@` a line break, glyphs | `col.text("Effect", "description")` |
| `col.picture` | a picture named by a rule on the row | `col.picture("Icon", file="Gem {index}.png", size=40)` |
| `col.link` | a link to the page the value names, or to `to=`; unlinked where a row's `to` is empty | `col.link("Boss", "boss")` |
| `col.tooltip` | a value with text shown on hover, linked to `to=` | `col.tooltip(field="extra", hover=Field("hover"))` |
| `col.area` | a map, as `{{Area}}` draws it | `col.area("Found", "map")` |
| `col.item` | an item, as `{{ItemDisplay}}` draws it | `col.item("Ore", "ore", quantity=col.amount(field="ores"))` |
| `col.coins`, `col.bits` | a price in coins or bits; coins take `format="%.0f"` | `col.coins("Cost", "cost")` |
| `col.price` | a price in the currency the row names | `col.price("Cost", "cost", currency=Field("currency"))` |
| `col.template` | any template, its arguments from fields; `field=` one it is drawn only where set | `col.template("Class", "ClassIcon", "{class}", size=38)` |
| `col.per_level` | a value growing with a level (`Module:PerLevel`) | `col.per_level("Bonus", "bonus_curve")` |
| `col.costs` | cost lines a level box drives | `col.costs("Cost to Max", formula="cost_formula", max="max_level")` |
| `col.list_of` | every entry of a list, each drawn by a kind | `col.list_of("Recipe", "costs", col.item(field="item"))` |
| `col.spread` | one column per entry of a list | `col.spread("costs", heads="odds", head=lambda o: f"{o * 100:g}%", each=col.amount)` |
| `col.choose` | the kind the row names, from `kinds=` | `col.choose(by=Field("dollar"), kinds={"pats": col.plain(field="pats")})` |
| `col.note` | an empty column the notes page fills | `col.note("Notes")` |
| `col.level_group` | a level box named by the value, driving the parts in `body=` | `col.level_group(None, "name", max=Field("max_level"), body=[...])` |
| `col.tiers` | a slider over the row's tiers for the calculator gadget, a line each of `picks=` and `amounts=` | `col.tiers("Tiers", "tiers", slider=Field("slider"), label="tierName", picks=[["Time", "time"]])` |

Every kind also takes `before=` and `after=` (words on either side),
`bold=`, `italic=`, `small=`, `empty=` (what a cell with no value draws,
`""` for nothing), `align=` and `cell=` (attributes on each of the column's
cells), `then=[...]` (parts drawn straight after it) and `under=[...]` (parts on
lines below it; one starting with `{` starts a line of its own). A column with
no heading (`None`) sits under the heading before it, which spans it
(`'colspan="2" | Upgrade'`).

A few kinds take more: `col.amount(..., whole=True)` rounds to a whole number
first; `col.text(..., autolink=True)` links the terms `Module:Autolink` knows,
`autolink="before"` only the game's own words, before the fills go in;
`col.link(..., if_exists=True)` names a page the wiki has not got without
linking it.

### A value worked out in Python

A column's field names **a method of the subject before it names the row's own
field**. A value the page needs and the model does not hold is a method:

```python
    def cost_formula(self, one: ZenithMarketUpgrade) -> str:
        return floored_below(f"L + {number(one.unlock_cost)} * pow(...)", ...)
```

The data page carries the method's result under its name, and the method sees
the whole build through `self.source`. `value=lambda row: ...` does the same
inline. An option can be read per row too: `unit=Field("cost_unit")`.

### A price from the game's cost rule

A price by level is **never typed**: the game's rule for it is extracted every
build (a rules fact, `facts/rules`), and `CostRead` (`core/wiki/rule_formula.py`)
writes it as the calculator gadget's formula for one row.

**A new price is declared on its repository**: `Rule(<rules fact>, "<branch>", over=<repository>, mode=Mode.PRICED)` (`repos/_core/rule_declaration.py`), its level term declared once in the fact (`page_inputs`), joined to its thing by a `Combined`'s `Join(<price repository>, into="cost")`; the page writes the column as the formula, checked against the rule. The form below, with bindings, is what the older subjects use.

Declare it once at
module level, naming the rule's branch and the term it reads the level from:

```python
COST = CostRead(BUBBA_COST, "UpgCost", "Bubba[1][t]")

def cost_formula(source: Source, position: int, one: BubbaUpgrade) -> str:
    upgrade = {position: {1: float(one.cost_multiplier), 2: float(one.cost_exponent)}}
    return COST.price(source, [position, 0], {**NO_DISCOUNTS, "CustomLists": {"h": {"BubbaUpg": upgrade}}},
                      int(one.max_level)).formula
```

- The bindings are what the price is shown at: every discount at none, the
  row's own table values. A term the rule reads and nothing binds refuses the
  page, so a build that adds a discount is caught, never priced from a guess.
- `price()` returns a `RuleCost`: `formula`, `at(level)`, `total(start, stop)`,
  and `steps`, the levels the rule prices on its own (`100 == ArcadeUpg[t] ? 5`),
  kept out of the formula because they are often paid in another currency.
- Each written price is checked against the rule run level by level as the page
  builds; where they part, the page is refused.
- A new read is added to `PAGES` in `tests/test_rule_formula.py`, which builds
  the page on one build per distinct value of its rule.
- `update-checklist` lists every page priced from a rule that no longer builds,
  and every cost rule a new build gained that no page reads.

A value only the wiki knows, a name the game lacks or a link's target, is read
from the row's note with `Noted("coralName")`: as an option
(`to=Noted("link")`) or as the part's value where the note sets it
(`noted=Noted("name", table="bonuses", key="bonus")`, another table's note by a
field of the row). `page=` reads another subject's notes page, `template=` a
note template laid out as `TableNote` is, `row=` names the note's row outright,
and `args=` adds arguments to a note that is a template call. A game fact never
is; it is a field.

### A cell holding two things

The second thing is an option of the first: an item's `quantity=`, a text's
`fill={"{": ...}` (each mark filled by a kind), `under=[...]` (lines below it)
and `costs=` (its cost lines), a picture's `name=` and `link=`.

### Pictures

`file=` is a rule over the row's fields (`{position}` is the row's place, from
1) or a function of the row. The bot publishes each row's file name, and
`wiki-preview` and `new-subject` stop on any file the wiki does not have, naming
it for upload. `if_exists=True` draws a picture only where its file is on the
wiki, checked as the page renders, for a picture the wiki has not got and the
game's files cannot supply; the commands report it without stopping.

## Table options

| Option | Does |
|---|---|
| `collapsible=True`, `collapsed=True` | the table folds, or starts folded |
| `sortable=True` | the table sorts |
| `max_level="max_level"`, `min_level=` | the fields bounding a row's level box |
| `level=False` | no level boxes |
| `form="table"` | a table where the content would draw cards (`upgrade`, `numbers`) |
| `group=Group("hand", title="{hand}")` | a heading row before each run of rows sharing a field |
| `per_row=2` | entries side by side |
| `head=False` | no heading row |
| `at_level=AtLevel(...)` | a box over the table (or board) computing each output at a typed N; its outputs a method's name where the formulas hold the build's own numbers |
| `notes=False`, `notes="Data:Gem Shop Notes"` | no notes, or another notes page |
| `caption="Upgrades"`, `"List Of Possible {type_caption} Actions"` | the title; `{field}` from the first row drawn |
| `filters=["type"]`, `range="press"` | fields an article keeps rows by: `type=ATTACK`, `from=1\|to=100` |
| `intro=`, `footer=` | wikitext before or after the table: text, or a subject method given the rows; templates expand |
| `footer_form="small"`, `"lines"` | the footer small, or as its lines stand (a list), not in italics |
| `page_input=PageInput("promotion", "Promotion")` | a number box over the table the cost formulas read |
| `highlight=Highlight("mastery", {32: " style='...'"})` | each row's attributes, by a field's value |
| `classes="Building"`, `class_name="mw-collapsible wikitable"` | further classes, or the classes as written |
| `style=`, `wide=True` | as `T.draw` takes them |
| `title=False`, `title="name"` | no card title, or the column that titles a card |
| `head_rows=[...]`, `head_rows="method"` | heading rows written as they stand (two-row headings), with `head=False` |
| `last_row=Noted("display", row="after")` | a row under the data rows, written from a note |
| `caption_anchor=True` | an article's caption is also an anchor |
| `tabs=Tabs("world", "World {value}")` | one table per value of a field, as tabs |
| `sections=Sections("period", heading="{heading}", intro=..., outro=...)` | one table per value, each under a heading; `{@name}` in a line is the call's argument |
| `template="RNGItem"` | each row a call of that template, its columns the named arguments; `row_sep=` between calls |
| `form="text"` | each row its columns' text, a paragraph each |
| `after_tables=("rare", "drops")` | the subject's tables drawn after this one with the same arguments |
| `skip_empty=True` | nothing where the call keeps no row |
| `around_sep="

"` | what stands between the table and its intro or footer |

An intro's or footer's `{field}` is filled from the first row drawn, and a line
whose fields are all empty is left out.

A game's board is a `Board`: each row a card at its `row` and `column`, its
`body` a list of kinds drawn one per line, with `level_box=LevelBox(...)` for a
level box over the card.

The data page carries each row's values once: a field the same on every row
is published under the table's `constant`, one the same on every row a call
draws together (the rows sharing the table's filter values) under `shared`,
and a list or spread entry holding one value as that value. The generic table
fills them back in; in Python, `expanded(declared)` reads the rows that way.

## Notes

A table reads its notes from `Data:<Subject> Notes` by default: one
`{{TableNote|<table>|<row>|<column>=<text>}}` per note, which shows the
editor's text in that cell. A note holds only what the game does not say: a
link, a remark, a name the game lacks. A subject whose notes are a template of
its own (`{{TalentNote|...}}`) declares it: `Notes(page=..., template="TalentNote")`.

`Module:GameTable` reads that page for every subject table whose data page and
layout name none (the subject's words spaced: `FriendBonuses` reads
`Data:Friend Bonuses Notes`), so an editor can note any table without setup. A
note's arguments: a column's id replaces that cell (title, picture, value);
`<column>_tip=` adds a tooltip to it; `note=` fills the Notes column, or sits
under the row's first cell where there is none; `hide=yes` leaves the row out;
`row=` sets the row's attributes; a `before <row>` note with `raw=` adds a row.
`Template:TableNote` and `Module:GameTable/doc` list them for editors.
A note named by several of a row's fields (`{{TasksNote|<world>|<task>|<tier>}}`)
gives them in order: `Notes(page=..., template="TasksNote", keys=("world", "task", "tier"))`.

## The article's call

```
{{#invoke:Breeding|mobs}}
{{#invoke:Cooking|meals|collapsed=yes}}
{{#invoke:RoyalGuardian|outposts|world=3}}
```

A subject whose module is not yet its own is drawn by
`{{#invoke:GameTable|table|<Subject>|<table>}}`, which reads the subject
module's layouts where it has them. The options are the same.

| Option | Does |
|---|---|
| `caption=` | the table's title |
| `style=table`, `upgrade`, `numbers` | the form, over the subject's |
| `collapsed=yes` | starts folded |
| `level=no` | no level boxes |
| `columns=style,text` | those columns, in that order |
| `<field>=<value>` | only the rows whose field holds that value |
| `from=`, `to=` | only the rows whose range field lies between them |
| `class=` | the table's classes, over the subject's |
| `<field>=a,b,c` | for a declared filter: the rows holding any of them, in that order |
| `also=rare,drops` | which of the table's `after_tables` to draw (`no` for none) |

A subject converted from a module whose calls took other arguments maps each
article's call to its table and arguments in `call_for(function, args, page)`
(the page for a module that read its title). A subject read from builds a
checkout may not hold sets `on_request = True`: a run builds it only when
`--only` names its page.

## Sections and tabs

A module puts a table in a folding box with `T.sectionStart` / `T.sectionEnd`
(`lead = { label, value }` adds a chip line at its top), and shows two views of
one thing as tabs with `T.tabs(frame, { tabs = { { name, id, body }, ... } })`.
A tab's link is its name (`#Totals`); every panel stays in the page, so the
browser's find reaches a closed one, and a reader without the script sees them
stacked. An article writes the same with `{{Section Box}}` and `{{Tab Box}}`,
`{{Tab Box/Tab}}`, `{{Tab Box/End}}` (`Module:GameTable/doc`, "Drawing tabs
yourself"). The script is `MediaWiki:Gadget-GameTabs.js`; its source is
`.claude/context/state/mediawiki/Gadget-GameTabs.js`.

## Checking

- `pytest tests/test_subject_<subject>.py`: every declared column has a value
  on the build, and every table has rows.
- `wiki-preview <Subject>`: the pictures, and the tables as the wiki draws them.
- A table converted from a module draws as it did: render both through
  TemplateSandbox and compare the HTML before the article's call changes.

## Adding a column kind

A kind is a Python class and a Lua function of the same name.

1. In `idleonwikibot/core/wiki/columns.py`, a class with its `kind` and the
   `options` it publishes, and its lowercase name at the end of the file:

   ```python
   class Bits(Part):
       """A price in bits, as {{Bitsdisplay}} draws it."""

       kind = "bits"
   ```

   `prepare(value)` changes the value as published; `publish` writes more than
   one field.
2. In `Module:GameTable`, a function in `KINDS`:

   ```lua
   function KINDS.bits(value)
       if value == nil then return '&mdash;' end
       return '{{Bitsdisplay|' .. string.format('%.17g', value) .. '}}'
   end
   ```

   It is called with the row's value, the column's declaration and the row.
   `drawPart(part, row)` draws a part nested in the declaration.
3. A test in `tests/test_subject.py`, and a row in this page's table.

## Adding an `#invoke` option

`p.table` in `Module:GameTable` reads the call's arguments. A new option is
added to `RESERVED` there (so it is not read as a filter on a field) and
handled where the table is built, and gets a row in the table above.

## A subject converted from its own module

A subject whose tables a module of its own drew keeps publishing the keys that
module reads, from its `module_keys()` method, beside `_tables`; the live
tables keep drawing while the articles move to the generic call. Once no
article calls the old module's functions, those keys go. A module that draws
what no declaration can say keeps reading its keys for good, the same way.
