# Publishing a data type to the wiki

The wiki reads bot data out of Cargo tables. Every subject is published the same
way, so a reader who knows one knows all of them, and an editor knows which
pages are theirs.

Two subjects use this today: **companions** and **talents**.

## The six pages

| Page | Written by | Purpose |
|---|---|---|
| `Module:X/data.json` | **the bot** | the data, as JSON |
| `Module:X` | a person, once | reads the JSON, emits one store call per row |
| `Data:X` | a person, once | invokes the module; this is what fills the table |
| `Template:XStore` | a person, once | declares the Cargo table and stores one row |
| `Template:XNote` | a person, once | declares the **notes** table; editors fill it |
| `Data:X notes` | **editors** | the notes themselves, stored and displayed |

Plus display templates — `Template:XTable` and `Template:XTable/row` — which
query the tables and call whatever template already renders that subject.

A subject with more than one shape gets more than one of the first four. Talents
have `Talents` and `TalentTabs`, because a talent appears on up to four tabs and
one table would repeat every description per tab.

## Why a notes table

The bot writes what the game states. It must never write, and never overwrite,
what a person worked out.

Before this pattern, hand-written notes lived inside the same template call as
the numbers, so rewriting the numbers meant rewriting the notes. On the class
pages **90 of 347 talent calls carried a note** — a quarter of the content
would have been destroyed by a naive migration.

The notes table keeps them apart. The bot owns `X`; editors own `XNotes`; the
row template joins them at render.

**The notes table also holds presentation the wiki chose and the game does not
state.** The World 7 embargo image and the exclusive companions' colour are
`CompanionNotes` rows, not template code, so lifting the embargo is a data edit.

### Notes table fields

| Field | Purpose |
|---|---|
| `<Subject>Name` | the name a person types |
| `NameKey` | the join key — see below |
| `Page` | `*` for everywhere, or one page name |
| `Note`, `Source`, … | whatever the subject needs |

`Page` lets one row say something different on one page. `ORDER BY Page DESC`
puts a row naming the current page above the `*` row, so the specific one wins.
Only one entry needs this today (`Happy Dude`, on `Journeyman`), and it was
found by measurement rather than foreseen.

## Extractable is not publishable

**The bot can read the whole game. The wiki chooses what it shows.** Those are
different questions, and only the second is the maintainer's to answer.

Unreleased content reaches the game files before it reaches players. A sprite
this project can cut, a companion in `CompanionDB`, an item with a name --
none of that means the wiki may show it. **19 of 93 companions are held behind
an embargo image today** while their pictures sit in the build, perfectly
cuttable.

So:

- Never publish something because it could be generated. Ask.
- The withholding lives in the **notes table**, not in code: an `image` row
  points a companion at the embargo picture, and lifting the embargo is
  deleting that row.
- A generated image is not a deliverable until somebody has said which ones may
  go up. Hand over the named set, not everything that came out of the run.

This is the one mistake in this pipeline that cannot be undone by a null edit:
an image, once uploaded, needs a sysop to remove.

## What the wiki will not let you do

Every item below cost a round of debugging. None is documented where you would
look for it.

### An apostrophe cannot reach a Cargo query

There is no escape that works.

- A backslash escape is **stripped before the SQL is built**.
- Two apostrophes are **italic markup**, removed by the parser — so `Page=''`
  arrives as `Page=`, and `Name='` plus a leading `'` in the value loses the
  opening quote as well.

**The bot writes a `NameKey`** — the name with apostrophes removed — and every
query joins on that. 18 talent names carry an apostrophe; across 390 names,
removing them causes no collisions. Doing the strip in wikitext instead is
fragile: a value reaching a template may arrive as the character **or** as
`&#39;`, so the same strip has two spellings to catch.

### `LENGTH()` and most SQL functions are refused

`Error: The SQL function "LENGTH()" is not allowed.` Test for a sentinel value
(`Page='*'`) rather than for an empty string.

### A query result is a strip marker, not text

`{{#if:}}` can test whether a `#cargo_query` returned anything. Nothing else
about the value works:

- `{{#ifeq:}}` against the value it plainly contains returns false.
- Placed inside `[[File:...]]` or `[[Page]]`, **the link never forms** and the
  markup renders as literal text.
- Storing it with `{{#vardefine:}}` and reading it back does not help.

To use a value, pass it to a template with `format=template`. Cargo hands a
template its fields as ordinary parameters, which behave normally —
`Template:Talent` builds `[[File:{{{name}}}.png]]` from one and the icons
render.

### Cargo appends "More..." to a query result

Every `#cargo_query` used for a single value needs `more results text=`.
Without it the value arrives with a **More...** link stuck to the end, which
inside link syntax splits the link.

### `join on` is an inner join

Joining an optional table drops every row without a match — **389 of 485** tab
slots have no note. Look optional data up per row instead.

### Parser functions strip whitespace from their arguments

Wikitext heading markup emitted from inside `{{#if:}}` loses the newlines that
made it a heading and renders as literal `== text ==`. Use an HTML `<h2>`, which
MediaWiki still gives an `mw-headline` anchor.

### A declaration does not build a table

`#cargo_declare` only describes. **Run "Create data" after every declaration
change**, at `Special:RecreateCargoData/<TemplateName>`. Forgetting this
produces `Unknown column`, which reads like a template bug and is not one.

On this wiki `Special:CargoTables` returns HTTP 500 — a server fault unrelated
to permissions, present for anonymous readers too. Per-table pages
(`Special:CargoTables/Talents`) work, and so does the API
(`action=cargorecreatetables`, which needs the same right).

### Saving a module stores one blank row

Observed on all three modules. Harmless except that a blank row sorts first
under `ORDER BY`. A null edit on the module clears it.

### `Module:*.json` pages are validated

They take the `json` content model, so invalid JSON is refused on save rather
than published broken. Creating a page whose title ends `.json` selects it.

### Size is not the constraint

`#cargo_store` is **not** an expensive parser function, so the 100-call limit
does not apply. Measured on 93 stores in one parse:

| Limit | Used | Of |
|---|---|---|
| `ppvisitednodes` | 6,273 | 1,000,000 |
| `templateargumentsize` | 12,646 | 2,097,152 |
| `expensivefunctioncount` | 1 | 100 |

At 1,165 stores the worst ratio is about 7.5%. Split a subject across pages
because the parts change independently, not because of size.

## Text the bot must transform

| In the game | On the wiki | Why |
|---|---|---|
| `_` | space | the game's space |
| `\|` | `<br/>` | a pipe starts a new template parameter and would take the rest of the sentence |
| `{` and `}` in a talent | `(Table 1)`, `(Table 2)` | the two value slots the wiki's script fills |
| `{` in a companion | `+` | **the opposite** — the number is already written and the brace is a plus |

The last two are the same character meaning different things in different
tables. Neither is guessed: each was measured against the live pages.

## Verifying before publishing

`action=parse` with `text=` renders wikitext **without saving anything**. Use it
to check a template against the live tables before anyone pastes it — it caught
the `LENGTH()` refusal, the italics fault and the missing `Chance5` field, each
before it reached a page.

```python
urllib.parse.urlencode({
    "action": "parse", "format": "json", "text": wikitext,
    "title": "User:Someone/sandbox", "contentmodel": "wikitext", "prop": "text",
})
```

`prop=limitreportdata` on a real page returns the limit table above.

## Adding a subject

1. Build the rows in `core/wiki/data_pages.py`. Include a `nameKey` — see
   `_name_key`. Add the page to `pages()`.
2. `python -m idleonwikibot wiki-data` writes them under
   `generated/exported/<version>/wiki/`. **Nothing is sent without `--upload`.**
3. Create `Template:XStore`, run Create data, then `Module:X/data.json`,
   `Module:X`, `Data:X`.
4. Create `Template:XNote`, run Create data, then `Data:X notes`.
5. Create the display templates last, and try one page before the rest.

Check the column count after every Create data. A stale declaration is the
single most common cause of a page that looks broken.

## What the bot may send

**The JSON data pages, and nothing else.**

| Page | Bot may send |
|---|---|
| `Module:X/data.json` | **yes** — it is regenerated every build |
| `Module:X`, `Data:X`, `Template:XStore` | no |
| `Template:XNote`, `Data:X notes` | no — these are editors' |
| display templates | no |

The data pages are the only ones this project can regenerate. Everything else is
written once by a person and then belongs to whoever maintains the wiki; a run
that overwrote one would undo an editor's work with no record that it had.

`data_pages.only_data` enforces this: a page that is not a `Module:*/data.json`
under the `json` content model **stops the run** rather than being skipped, so a
page added to the owned list by mistake is a failure and not a silent
overwrite.

Uploading is still not the default. `wiki-data` prints its pages and stops;
sending needs `--upload` with `--api`, and reading needs no account at all.
Every page on the wiki today was pasted by a person.
