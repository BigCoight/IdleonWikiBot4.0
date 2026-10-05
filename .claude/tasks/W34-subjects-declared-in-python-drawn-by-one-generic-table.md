# Task W34 — Subjects declared in Python, drawn by one generic table, started by one command

**Model:** Opus · **Size:** XL · **Touches:** a new `core/wiki/subject.py` (the `Subject` base, `Table`, the column kinds), `core/wiki/data_pages.py` (discovery in place of `BUILDERS`), every subject under `core/wiki/subjects/`, moved to `idleonwikibot/subjects/`, `Module:GameTable` (one generic entry point), the 74 bot modules that draw through `T.draw`, the articles that call them, `core/cli/` (`new-subject`, `wiki-preview`), `docs/`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Every bot table", "Calculators" and "Cards read well" sections, and
`docs/adding-a-data-type.md` (the `new-repo` command this task matches).

## What the maintainer asked

> I want other users to be able to make new modules and new subjects without
> the use of claude. Is there a way we can make these new subjects and models
> easily through code. some form of builder or some abstract classes or
> something

The shape was shown on Divinity (two tables, the offerings one a column per
odds) and agreed. Answers, 2026-10-05:

1. **Every subject is converted**, not only new ones.
2. A W task.
3. The audience writes Python, "even a decent amount of python". No wiki-side
   declaration page.
4. The column kinds below are agreed.
5. The `#invoke` options below are agreed, and **a contributor can add more
   options and column kinds through code**.
6. *(open: whether editors may override headings and column order, e.g. on
   the notes page; ask)*
7. Pictures by file-name rule, checked against the wiki, missing ones reported
   for upload.
8. **One command from section to page**, which uses the repository when one
   exists already.
9. `wiki-preview <Subject>` renders the tables in a sandbox page and prints
   the link.
10. The generated test checks each declared column has values on the current
    build; a declared picture missing on the wiki fails the check.
11. A per-level column brings its level box and cost lines; a table can also
    ask for an "at N" box (Emperor showdowns).

## The design, as agreed on Divinity

```python
class Divinity(Subject):
    """Publishes Module:Divinity/data.json; notes go on Data:Divinity Notes."""

    styles = Table(
        DivinityStyleRepo, key="name", caption="Meditation Styles",
        columns=[
            col.picture("Style", file="Divinity Style {name}.png", size=57),
            col.amount("Level Requirement", "level_required"),
            col.text("Description", "desc"),
        ],
    )
    offerings = Table(
        DivinityOfferingCostRepo, key="divines_pleased", caption="Offering Costs",
        columns=[
            col.number("Divines Pleased Before", "divines_pleased"),
            col.spread("costs", heads="odds", head_format="{:%}", kind=col.amount),
        ],
    )
```

```
{{#invoke:GameTable|table|Divinity|styles}}
{{#invoke:GameTable|table|Divinity|offerings|collapsed=yes}}
```

- The subject is **discovered** like a repository: no `BUILDERS` entry.
- The data page carries the rows (the model's field names) and a `_tables`
  block declaring each table's key, caption and columns; **one generic Lua
  function in `Module:GameTable` draws any declared table** through the
  existing helpers and `T.draw`. A plain table needs no Lua; a module stays
  only for a layout no declaration can say, and the declaration covers the
  rest of that subject.
- **Column kinds**: amount, exact number, chance, game text (underscores,
  `@` line breaks, `Module:Autolink`, the game's glyphs), picture by file-name
  rule, page link, area, item (picture and link), coins (`Coindisplay`),
  spread (one column per list entry, headed by another list), per-level
  (`Module:PerLevel` curve, level box, cost lines), and notes by row key.
  **A new kind is a class registered in Python and a function in the
  generic Lua**, documented in the guide.
- **`#invoke` options**: a filter on any declared field (`world=3`), a column
  subset, caption, cards or table, collapsed. New options added in code the
  same way.

## Subjects leave `core/` (the maintainer, 2026-10-05: "After w32 merges yes")

A subject is what a contributor writes, and `core/` is the machinery nobody
needs to open, so the subjects move to **`idleonwikibot/subjects/`**, a
sibling of `models/` and `repos/`:

```
idleonwikibot/
  models/      a row of game data
  repos/       a table of game data
  subjects/    a wiki page made from repositories
  overrides/   what a person worked out
  core/        machinery, including core/wiki/subject.py
```

- **Not under `repos/`**: the repository layer holds game data only; a
  subject is the step after it.
- **Not named `wiki/`**: the top-level `wiki/` folder holds the copies of the
  live pages.
- `subjects/shared.py` splits: `DataPage`, `JSON_MODEL` and the notice move to
  `core/wiki/`; helpers a contributor reuses stay beside the subjects.
- **The move waits for W32's merge**, and is one rename in step 3 with the
  conversion. `docs/architecture.md` and `docs/adding-a-data-type.md` gain the
  folder, and the Architect is told: the folder map is the Architect's.

## Notes tables (the maintainer, 2026-10-05: "needs to account for note tables too")

Notes reach tables two ways today, and the declared form covers both:

- **59 `Data:X Notes` pages** read through `Module:Notes` (`T.notes`, 95
  calls). Editors write `{{TableNote|table|key|field=…}}`; the fields vary by
  table (most used: `crop` 330, `name` 293, `id`, `img`, `note`, `type`,
  `notes`, `column`, `pass`, `info`, `achievement`).
- **13 note templates stored to Cargo**: TalentNote, NPCNote, CompanionNote,
  GemShopNote, TomeNote, CavernsNote, EnemyNote, QuestNote, SailingNote,
  SkillMasteryNote, SpelunkingNote, TasksNote and TableNote, each with its own
  fields and page.

What the declaration does with them:

1. **A `Table` declares its notes**: the notes page (default `Data:<Subject>
   Notes`), the key a note is matched on (the table's key), and each field an
   editor may set, with what it does (a note under the row, `after`/`before`
   text, a column's value the wiki owns, a picture name). The generic renderer
   applies them through `Module:Notes` as the modules do now.
2. **`new-subject` writes the notes page stub**: its usage box, one example
   line per declared field, and the table's keys an editor can note.
3. **The Data notice** (`{{TableNotes}}`) is drawn from the declaration, so a
   page names its notes pages without a hand-kept list.
4. **The notes rule holds**: a declared notes field may not supply a game fact
   (a table must stand with its notes page emptied); `notes_audit.py` runs in
   the check and fails a field that does.
5. **The 13 Cargo-stored note templates**: surveyed in step 1. Whether each is
   declared as a notes source as it stands (editors' syntax unchanged) or
   moved onto `TableNote` is a question for the maintainer, shown with real
   rows.
6. **Nothing an editor wrote is lost**: the render check of step 3 covers the
   notes, and every existing notes page and note call keeps working unchanged
   unless the maintainer approves a move.

## What it builds

1. **The framework**: `Subject`, `Table`, the column kinds and discovery in
   Python; the generic entry point in `Module:GameTable`; the `_tables` block.
2. **`new-subject`**: from a section (running `new-repo` first) or from
   existing repositories, writes the subject with one column per model field
   carrying row 0's value as a comment, a test, the notes page stub, the
   `_pages.json` entry and the docs row; all pass `pytest`, `ruff` and
   `mypy` as generated.
3. **`wiki-preview <Subject>`**: renders the subject's tables on a sandbox page
   (the maintainer's login) and prints the link.
4. **Every subject converted** (90 files today, more after W30 and W32 merge),
   each module reduced to what no declaration can say, each article's call
   moved to the generic entry where its module goes.
5. **The guide** in `docs/`: "Adding a wiki table", from a section to a
   published page, and how to add a column kind or an option. Shipped text:
   it names no task, decision or Claude.

## How it runs

1. **Read-only, a stop**: every `T.draw` call (240 today) sorted by what its
   cells need, against the column kinds; the calls no kind covers named with
   what they need; the framework's API and Divinity drawn on the sandbox at
   375 px and desktop.
2. **The framework, `new-subject` and `wiki-preview`**, with three subjects
   converted as examples (Divinity, one card board, one per-level table),
   shown before the rest.
3. **The conversion**, in batches, each with the maintainer's go: **every
   converted page renders the same as before** (the rendered HTML compared,
   old against new, through TemplateSandbox), differences listed and
   explained. Live modules are read and patched on their live revision.

## Coordination

W30 and W32 are running and add or change subjects (Royal Guardian, Birthday
Card, Minigames, Bonuses). **Steps 1 and 2 start now; step 3 converts their
subjects after they merge**. W35 (item sources) owns the item subject and
`Module:ItemSources`; they are converted after W35 merges; the Gaming subject and `Module:Gaming`
are W36's and wait for it the same way; the trap tables and Journeyman's
Birthday droptable are W39's; `Module:ItemUsedIn`'s jewel and chip rows and the
Gaming bonus tabs are W40's, and messages them before touching any file they
own. `Module:GameTable` is free (W31 merged); W32 draws through it and is told
before the generic entry point is published.

## Acceptance

- A new table needs a subject file and an `#invoke`, no Lua, no registration.
- `new-subject` produces passing files from a section or from a repository.
- Every subject is declared; the remaining Lua is only what declarations
  cannot say, each named with why.
- Every converted page renders the same as before, or its differences are
  listed and approved.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
