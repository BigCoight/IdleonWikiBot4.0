# Publishing a data type to the wiki

The wiki reads bot data out of Cargo tables. Every subject is published the same
way. Companions, talents and the gem shop use this today.

The pages themselves are kept in [`wiki/`](../wiki/README.md), so one lost on
the wiki can be restored.

## The six pages

| Page | Written by | Purpose |
|---|---|---|
| `Module:X/data.json` | the bot | the data, as JSON |
| `Module:X` | a person, once | reads the JSON, emits one store call per row |
| `Data:X` | a person, once | invokes the module; fills the table |
| `Template:XStore` | a person, once | declares the Cargo table, stores one row |
| `Template:XNote` | a person, once | declares the notes table |
| `Data:X notes` | editors | the notes, stored and displayed |

Display templates — `Template:XTable` and `Template:XTable/row` — query the
tables and call whatever template already renders that subject.

A subject with more than one shape gets more than one of the first four.
Talents have `Talents` and `TalentTabs`: a talent appears on up to four tabs,
and one table would repeat every description per tab.

### Replacing a pipeline that already exists

The gem shop had a module and a data page before this arrangement, and the
module formatted the tables itself. Replacing one:

- **Keep the titles the wiki already uses.** `Module:Gemshop/data.json` stays
  where it is rather than gaining a second home.
- **The module and its data page change together.** The data shape moves with
  the module, so either pasted alone leaves the page blank.
- **A template that opened a table on the page's behalf is retired**, not kept.
  `Template:Gemshop/head` opened each table and the page closed it;
  `Template:GemShopTable` does both, so the page holds one call rather than
  three lines.

## The notes table

The bot writes what the game states. Everything a person worked out lives in the
notes table, which the bot never writes.

| Field | Purpose |
|---|---|
| `<Subject>Name` | the name a person types |
| `NameKey` | the join key |
| `Page` | `*` for everywhere, or one page name |
| `Note`, `Source`, `Image`, … | whatever the subject needs |

`ORDER BY Page DESC` puts a row naming the current page above the `*` row, so a
page-specific entry wins.

The notes table also holds presentation the wiki chose and the game does not
state — the embargo image, the exclusive companions' colour. Changing those is a
data edit, not a template edit.

Scale: 90 of 347 talent calls carried a hand-written note before this pattern.

## Extractable is not publishable

The bot can read the whole game. What the wiki shows is the maintainer's
decision.

Unreleased content reaches the game files before it reaches players. A cuttable
sprite, a row in `CompanionDB`, a named item — none of these clears anything for
publication. 19 of 93 companions are held behind an embargo image whose pictures
are in the build.

- Do not publish something because it can be generated. Ask.
- Withholding lives in the notes table: an `image` row points at the embargo
  picture. Deleting the row clears it.
- Hand over the named set, not everything a run produced.

An uploaded image needs a sysop to remove. No null edit undoes it.

## Wiki constraints

### An apostrophe cannot reach a Cargo query

No escape works. A backslash escape is stripped before the SQL is built. Two
apostrophes are italic markup and are removed by the parser, so `Page=''`
arrives as `Page=` and a leading `'` in a value consumes the opening quote.

The bot writes a `NameKey` — the name with apostrophes removed — and queries
join on it. 18 talent names carry an apostrophe; across 390 names, removing them
causes no collisions.

Do not derive the key in wikitext: a value reaching a template arrives either as
the character or as `&#39;`.

### A query result is a strip marker, not text

`{{#if:}}` can test whether a `#cargo_query` returned anything. Nothing else
works:

- `{{#ifeq:}}` and `{{#switch:}}` against the value it holds both fail.
- Inside `[[File:...]]` or `[[Page]]` the link never forms; the markup renders
  as literal text.
- `{{#vardefine:}}` and `{{#var:}}` do not help.

It does work inside an HTML attribute: `<tr style='background-color:QUERY'>`
renders correctly.

Two ways to use a value:

- Pass it to a template with `format=template`. Cargo hands a template its
  fields as ordinary parameters.
- Store the finished form. `CompanionNotes.ColourValue` holds a CSS value
  because the colour name cannot be switched on; the row template uses it as it
  stands.

### Cargo appends "More..." to a query result

Every `#cargo_query` used for a single value needs `more results text=`.

### An existing row with an empty field is not no row

A lookup that finds a row whose field is blank returns something `{{#if:}}`
treats as present, so the field's label renders with nothing after it. Guard
every single-value lookup:

```
AND <Field> LIKE '_%'
```

`_` matches one character, so the clause is true only for a non-empty value.
`<Field>!=''` is not usable (two apostrophes are italic markup) and `LENGTH()`
is refused.

### `LENGTH()` and most SQL functions are refused

`Error: The SQL function "LENGTH()" is not allowed.` Test a sentinel value
(`Page='*'`) rather than an empty string.

### `join on` is an inner join

Joining an optional table drops every row without a match: 389 of 485 tab slots
have no note. Look optional data up per row.

### Parser functions strip whitespace from their arguments

Heading markup emitted from inside `{{#if:}}` loses the newlines that made it a
heading and renders as literal `== text ==`. Use an HTML `<h2>`; MediaWiki still
gives it an `mw-headline` anchor.

### A declaration does not build a table

`#cargo_declare` describes only. Run **Create data** at
`Special:RecreateCargoData/<TemplateName>` after every declaration change.
Skipping it produces `Unknown column`.

`Special:CargoTables` returns HTTP 500 on this wiki, for anonymous readers too.
Per-table pages (`Special:CargoTables/Talents`) work, as does
`action=cargorecreatetables`.

### Saving a module stores one blank row

Observed on all three modules. A blank row sorts first under `ORDER BY`. A null
edit on the module clears it.

### `Module:*.json` pages are validated

They take the `json` content model. Invalid JSON is refused on save. A title
ending `.json` selects the model.

### Size is not the constraint

`#cargo_store` is not an expensive parser function, so the 100-call limit does
not apply. Measured on 93 stores in one parse:

| Limit | Used | Of |
|---|---|---|
| `ppvisitednodes` | 6,273 | 1,000,000 |
| `templateargumentsize` | 12,646 | 2,097,152 |
| `expensivefunctioncount` | 1 | 100 |

At 1,165 stores the worst ratio is about 7.5%. Split a subject across pages when
the parts change independently, not for size.

## Text the bot transforms

| In the game | On the wiki | Reason |
|---|---|---|
| `_` | space | the game's space |
| `\|` | `<br/>` | a pipe starts a new template parameter |
| `{`, `}` in a talent | `(Table 1)`, `(Table 2)` | the two value slots |
| `{` in a companion | `+` | the number is already written; the brace is a plus |

The last two are the same character with different meanings in different tables.

## Sentinels the bot drops

A number standing for "none of this applies" is not a value, and publishing one
puts it on the page as a fact.

| Where | The game writes | Published as |
|---|---|---|
| Companion upgrade cost | `9999` | nothing; Pet Mart+ does not sell it |
| Gem shop purchase limit | `100000` | nothing; the purchase is unlimited |
| Gem shop empty slot | `NAME_OF_ITEM` | the row is dropped |
| Item name | `DONTFILL` | nothing; the row is unwritten |

**Read the field that means it, not one that correlates.** The gem shop's empty
slots carry two different item ids and one of them, `Blank`, is also the id on
a purchase the shop sells; dropping rows by item id would delete it. The shop's
own name is the field that says a slot is empty.

A placeholder can also be a real-looking value. Every `GemP`/`GemQ`/`Pdaily` id
resolves in the item data, and the name it resolves to is shared across the
block — `Infinite Forge` sits on 23 of them.

## Verifying before publishing

`action=parse` with `text=` renders wikitext without saving:

```python
urllib.parse.urlencode({
    "action": "parse", "format": "json", "text": wikitext,
    "title": "User:Someone/sandbox", "contentmodel": "wikitext", "prop": "text",
})
```

`prop=limitreportdata` on a page returns the limit table above.

## Adding a subject

1. Build the rows in `core/wiki/data_pages.py`. Include a `nameKey`; see
   `_name_key`. Add the page to `pages()`.
2. Run `python -m idleonwikibot wiki-data`. Output goes to
   `generated/exported/<version>/wiki/`. Nothing is sent without `--upload`.
3. Create `Template:XStore`, run Create data, then `Module:X/data.json`,
   `Module:X`, `Data:X`.
4. Create `Template:XNote`, run Create data, then `Data:X notes`.
5. Create the display templates last. Try one page before the rest.

Check the column count after every Create data.

## What the bot may send

The JSON data pages only.

| Page | Bot may send |
|---|---|
| `Module:X/data.json` | yes |
| `Module:X`, `Data:X`, `Template:XStore` | no |
| `Template:XNote`, `Data:X notes` | no |
| display templates | no |

`data_pages.only_data` enforces this. A page that is not a `Module:*/data.json`
under the `json` content model stops the run.

Uploading is not the default: it needs `--upload` with `--api`. Reading needs no
account.

## What the bot maintains every patch

**The pages in the table below, and nothing else.** They are the only pages any run writes, and
every one of them is replaced whole from the game's own files. Everything else
on the wiki — the modules, the store templates, the display templates, the notes
pages, the articles — is written once and then belongs to whoever maintains the
wiki.

One command puts the lot up:

```bash
python -m idleonwikibot wiki-data --upload
```

`--only <subject>` narrows it to one, which is what to reach for when a build is
extracted at an older format than the code reads: put up the page that has been
checked rather than rewriting eight nobody has looked at.

| Data page | Cargo tables it fills |
|---|---|
| `Module:Arcade/data.json` | `ArcadeShop` |
| `Module:Companion/data.json` | `Companions` |
| `Module:Enemy/data.json` | `EnemyData`, `EnemyDrops` |
| `Module:Gemshop/data.json` | `GemShop` |
| `Module:Item/data.json` | `ItemData` |
| `Module:ItemSource/data.json` | `ItemSourceData` |
| `Module:ItemRecipe/data.json` | `ItemRecipes`, `ItemRecipeSteps` |
| `Module:ItemUses/data.json` | `ItemUses` |
| `Module:ItemExtras/data.json` | `ItemSets`, `CardData`, `StampData`, `StatueData`, `FishingToolkits`, `GoldenFoods`, `TrapBoxTiers` |
| `Module:NPC/data.json` | `NPCData` |
| `Module:NPCDialogue/data.json` | `NPCDialogue` |
| `Module:Quest/data.json` | `QuestData` |
| `Module:RoyalArmory/data.json` | `RoyalArmory` |
| `Module:Spelunking/data.json` | `SpelunkingRocks`, `SpelunkingTunnels`, `SpelunkingShop`, `SpelunkingElixirs`, `SpelunkingHauls`, `SpelunkingAmber`, `SpelunkingChapters` |
| `Module:SushiStation/data.json` | `Sushi`, `SushiUpgrades` |
| `Module:Talent/data.json` | `Talents` |
| `Module:TalentTab/data.json` | `TalentTabs` |
| `Module:Tome/data.json` | `Tome` |

**A data page can fill more than one table.** Spelunking fills seven, because a
rock, a tunnel, a shop upgrade, an elixir, a drop, an amber tier and a chapter
bonus are seven different things and each gets a table of its own. The page is one because they are one subject
and the page is the bot's own business.

### Tables the bot never fills

These are editors' and no run touches them. They are listed so that a table
going empty is traced to the right place:

`AutolinkTerms`, `CompanionNotes`, `EnemyNotes`, `GemShopNotes`, `NPCNotes`, `QuestNotes`,
`SpelunkingNotes`, `TalentNotes`, `TomeNotes`.

`WrittenSourceData` is not fed by a `Data:` page either, but it is not an
editors' table in the same way: `wiki-item-migrate` writes its rows onto the
item pages, one `{{ItemWrittenSourceStore}}` call per source. It holds where an
item comes from when the game's own files do not say — transcribed from the hub
pages that record it, and from `overrides/tables/custom_sources.toml`. It is
separate from `ItemSourceData` so that one table answers *what the game says*
and the other *what a person wrote down*, and a query can tell which it has.

### Create data is not part of a patch

`Special:RecreateCargoData/<Store>` builds a table from its declaration. It is
needed when a **declaration** changes — a new field, a new table — and never
because the data changed. A patch changes the data.

### This table is checked

`tests/test_wiki_data_pages.py` walks the modules in `wiki/`, follows each store
template call to the table it declares, and fails if what is above disagrees.
A subject added without a line here does not pass.
