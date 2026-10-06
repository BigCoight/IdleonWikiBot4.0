# Adding a wiki table

A table on idleon.wiki is drawn from the game's data in three pieces, and only
the first is written by hand:

1. **A subject**: a Python class saying which repositories the tables draw and
   what each column shows.
2. **Its data page**, `Module:<Subject>/data.json`, which the bot publishes:
   every table's declaration and rows.
3. **One call on the article**: `{{#invoke:GameTable|table|<Subject>|<table>}}`.
   `Module:GameTable` draws any declared table; no Lua is written.

The data comes from repositories ([adding-a-data-type.md](adding-a-data-type.md)).
A table that needs data no repository holds starts there.

## Start with `new-subject`

```bash
python -m idleonwikibot new-subject JadeEmporium --repo JadeEmporiumUpgradeRepo
```

It writes the subject with one column per model field, **row 0's value written
beside each**, a test, the notes page's first text (`wiki/Data_Jade_Emporium_Notes.wiki`)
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
| `col.link` | a link to the page the value names | `col.link("Boss", "boss")` |
| `col.area` | a map, as `{{Area}}` draws it | `col.area("Found", "map")` |
| `col.item` | an item, as `{{ItemDisplay}}` draws it | `col.item("Ore", "ore", quantity=col.amount(field="ores"))` |
| `col.coins`, `col.bits` | a price in coins or bits | `col.coins("Cost", "cost")` |
| `col.price` | a price in the currency the row names | `col.price("Cost", "cost", currency=Field("currency"))` |
| `col.template` | any template, its arguments from fields | `col.template("Class", "ClassIcon", "{class}", size=38)` |
| `col.per_level` | a value growing with a level (`Module:PerLevel`) | `col.per_level("Bonus", "bonus_curve")` |
| `col.costs` | cost lines a level box drives | `col.costs("Cost to Max", formula="cost_formula", max="max_level")` |
| `col.list_of` | every entry of a list, each drawn by a kind | `col.list_of("Recipe", "costs", col.item(field="item"))` |
| `col.spread` | one column per entry of a list | `col.spread("costs", heads="odds", head=lambda o: f"{o * 100:g}%", each=col.amount)` |
| `col.note` | an empty column the notes page fills | `col.note("Notes")` |

Every kind also takes `before=` and `after=` (words on either side),
`bold=`, `italic=`, `small=`, and `empty=` (what a cell with no value draws).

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

### A cell holding two things

The second thing is an option of the first: an item's `quantity=`, a text's
`fill={"{": ...}` (each mark filled by a kind), `under=[...]` (lines below it)
and `costs=` (its cost lines), a picture's `name=` and `link=`.

### Pictures

`file=` is a rule over the row's fields (`{position}` is the row's place, from
1) or a function of the row. The bot publishes each row's file name, and
`wiki-preview` and `new-subject` stop on any file the wiki does not have, naming
it for upload.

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
| `at_level=AtLevel(...)` | a box over the table computing each output at a typed N |
| `notes=False`, `notes="Data:Gem shop notes"` | no notes, or another notes page |

A game's board is a `Board`: each row a card at its `row` and `column`, its
`body` a list of kinds drawn one per line, with `level_box=LevelBox(...)` for a
level box over the card.

## Notes

A table reads its notes from `Data:<Subject> Notes` by default: one
`{{TableNote|<table>|<row>|<column>=<text>}}` per note, which shows the
editor's text in that cell. A note holds only what the game does not say: a
link, a remark, a name the game lacks. A subject whose notes are a template of
its own (`{{TalentNote|...}}`) declares it: `Notes(page=..., template="TalentNote")`.

## The article's call

```
{{#invoke:GameTable|table|Divinity|styles}}
{{#invoke:GameTable|table|Divinity|offerings|collapsed=yes}}
{{#invoke:GameTable|table|RoyalGuardian|outposts|world=3}}
```

| Option | Does |
|---|---|
| `caption=` | the table's title |
| `style=table`, `upgrade`, `numbers` | the form, over the subject's |
| `collapsed=yes` | starts folded |
| `level=no` | no level boxes |
| `columns=style,text` | those columns, in that order |
| `<field>=<value>` | only the rows whose field holds that value |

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
