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


### Commands for trying and tidying

Each prints what it would do and sends nothing without `--upload` (`wiki-check` and
`wiki-help-index` never write to the wiki).

- `wiki-sandbox --write --page "<sub title>=<file>"` saves local files as pages
  under `User:<account>/sandbox/` and enters the new ones in the ledger, so
  `wiki-sandbox --delete` can remove them. A title outside that sandbox is refused.
- `wiki-purge --embedding "Template:X"` purges every page that transcludes a
  template; `--null-edit` saves each page's own text instead, which stores Cargo
  rows and a page's search image (a purge stores neither); `--namespace 0` keeps
  articles; `--missing-rows TABLE` keeps the pages that hold no row in a Cargo table.
- `wiki-check cards` renders the pages drawn through `Module:GameTable` and reports
  leaked placeholders, empty fields and untitled tables; `wiki-check help` compares
  the `Help:Bot Data` pages in `wiki/` with the live templates; `wiki-check
  bonus-notes` reports a bonus-list note row that repeats a bonus the game's data
  already draws, and is run on update day with the others.
- `wiki-help-index --write` rebuilds the notes-page index in `wiki/Help_Bot_Data_Notes.wiki`.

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

One command, after `update`, puts up what changed:

```bash
python -m idleonwikibot wiki-update            # the plan; sends nothing
python -m idleonwikibot wiki-update --upload   # sends it
```

It builds all 57 data pages and compares each with the live page (parsed
values, so the wiki's re-laid-out JSON is not a difference). Then:

| A page is | What the run does |
|---|---|
| the same rows as the wiki | nothing; it is not sent and its tables are not re-stored |
| new, or its rows differ | sends it, null-edits the `Data:` pages that store its Cargo tables, and nothing else |
| last saved by an account other than the bot's | **stops the run before anything is sent**, naming every such page. `--skip <titles>` leaves some out; `--take-over <titles>` overwrites them |
| on another build than this run (the live `_generated.from` differs) | left alone and listed. `--include <titles>` sends them |
| missing a key the live page holds | left alone and listed: it was published from a branch this checkout does not have. `--include <titles>` sends them |
| built from a code fact the build lacks (`extract` says `failed`) | held, naming the fact: the page would carry nulls where the fact's values go. `--accept-missing-facts <titles>` sends it anyway |
| a subject that cannot be built | refused and named; every other page still builds and goes. The run exits 1 |

Before the go, every changed page's diff is printed table by table (rows added,
removed and changed, the first few named), with a `FLAG` on a change nothing the
page reads can explain, and on a table that loses half its rows.

**Only pages a change reaches are checked.** Before the first write, each reader
of a changed page is rendered with the new data. The readers are the pages a
changed row names (an item's page for a changed item), and the articles whose text
quotes a changed row's name or id or names a changed table. No sample of untouched
pages is taken: one changed item on `Module:Item/data.json` checked 81 of its 3,241
readers. A list page that draws every row without naming one is not found this way;
`--scan-all` is the sweep for it. After sending, it purges every article that
shows a sent page (found through the modules and templates that load it, and the
templates that query its Cargo tables), then parses the readers a change reached for
`class="error"`, `<BAD NUMBER>` and `1 in INF`. `--scan-all` checks and parses every
reader instead. A run with a problem exits 1 and names the pages. `--only <subject>`
narrows a run to the pages whose title mentions it, and **builds only those**.

**`--changed-only` builds only the pages a change can reach.** A full run records,
beside the build's pages (`generated/exported/<build>/wiki/_reads.json`), what each page
read while it was built: its repositories, the sections it reads itself and the code
facts, followed through the repositories to the sections and facts beneath. A later
`--changed-only` run builds a page when a repository, section or fact it reads changed
between the two builds (the update report names them), or when its own module, a
repository module it reads, the shared page-writing code or the overrides differ from
the recorded ones, or when the page was never confirmed equal to the live page; every
other page is named as left alone and is neither built nor diffed. The map is traced
as pages build, so a subject that reads something new is recorded the next time it
builds; nothing is declared by hand. On a large build nearly every page is reached
(1.23: 98 of 99); on a hotfix few are.

### Update day

The order of an update, each step started by the maintainer or a worker they started:

1. `update` captures the build and writes the update report.
2. On `main`, `extract --facts-only` for the previous build and the new one, so the facts read the same code.
3. `update-checklist --version N` (read-only; add `--patch-notes FILE`). It lists what
   the build gained that nothing reads, the models that read fewer columns than the table
   now holds, the facts that broke and the pages reading each, repositories short of rows,
   the pages that would change, renamed rows and the page moves they need, pictures the
   wiki lacks (with the `wiki-files` call), notes that match no row, and the patch notes
   beside the changelog. The text is also in `.claude/context/updates/N-checklist.md` and
   in the app at `/update-checklist`.
4. Fix models, facts and subjects the checklist names; run its sections again.
5. Pictures in one `wiki-files` batch, with the maintainer's go: the checklist's file
   names, and the rows' pictures (`wiki-files --pictures`); then `wiki-pictures` again.
6. Data pages in batches: `wiki-update --changed-only`, the printed diff, the maintainer's
   go per batch, `--upload`; a chain stops at its first failure.
7. Articles last, one-off edits with a go each.
8. A two-minute review in `.claude/context/updates/N.md`: what broke, what was slow, what
   was missed. The next update reads the newest earlier review first (the checklist names it).

A build that changes little (a hotfix) goes through the same steps; steps 3 and 6 show a
short list, and `--changed-only` builds only the pages that list reaches.

`wiki/` holds handed-over pages only. `handover.save_local(title, text)` is the one way
to write a page there, and refuses an article and a `Module:*/data.json`;
`wiki-check folder` lists any file that would stop a send.

`wiki-data` builds the same pages into `generated/exported/<build>/wiki/` and
sends nothing.

| Data page | Cargo tables it fills |
|---|---|
| `Module:Alchemy/data.json` | none: drawn from the JSON |
| `Module:Anvil/data.json` | none: drawn from the JSON |
| `Module:Arcade/data.json` | `ArcadeShop` |
| `Module:Area/data.json` | none: drawn from the JSON |
| `Module:AtomCollider/data.json` | none: drawn from the JSON |
| `Module:Beanstalk/data.json` | none: drawn from the JSON |
| `Module:BigFish/data.json` | none: drawn from the JSON |
| `Module:BirthdayCard/data.json` | none: drawn from the JSON |
| `Module:BonusBallot/data.json` | none: drawn from the JSON |
| `Module:Bonuses/data.json` | none: drawn from the JSON |
| `Module:Bosses/data.json` | none: drawn from the JSON |
| `Module:Breeding/data.json` | none: drawn from the JSON |
| `Module:Bubba/data.json` | none: drawn from the JSON |
| `Module:Button/data.json` | none: drawn from the JSON |
| `Module:CapeVine/data.json` | none: drawn from the JSON |
| `Module:CardPack/data.json` | none: drawn from the JSON |
| `Module:Cards/data.json` | none: drawn from the JSON |
| `Module:Caverns/data.json` | none: drawn from the JSON |
| `Module:Clamworks/data.json` | none: drawn from the JSON |
| `Module:Classes/data.json` | none: drawn from the JSON |
| `Module:Colosseum/data.json` | none: drawn from the JSON |
| `Module:Companion/data.json` | `Companions` |
| `Module:Construction/data.json` | none: drawn from the JSON |
| `Module:Cooking/data.json` | none: drawn from the JSON |
| `Module:CoralReef/data.json` | none: drawn from the JSON |
| `Module:DailyGifts/data.json` | none: drawn from the JSON |
| `Module:Divinity/data.json` | none: drawn from the JSON |
| `Module:Dungeon/data.json` | none: drawn from the JSON |
| `Module:DungeonItems/data.json` | none: drawn from the JSON |
| `Module:Dungeons/data.json` | none: drawn from the JSON |
| `Module:Enemy/data.json` | `EnemyData`, `EnemyDrops` |
| `Module:Equinox/data.json` | none: drawn from the JSON |
| `Module:EventPets/data.json` | none: drawn from the JSON |
| `Module:Events/data.json` | none: drawn from the JSON |
| `Module:EventShop/data.json` | none: drawn from the JSON |
| `Module:Farming/data.json` | none: drawn from the JSON |
| `Module:Forging/data.json` | none: drawn from the JSON |
| `Module:FriendBonuses/data.json` | none: drawn from the JSON |
| `Module:Gallery/data.json` | none: drawn from the JSON |
| `Module:Gaming/data.json` | none: drawn from the JSON |
| `Module:Gemshop/data.json` | `GemShop` |
| `Module:Glyphs/data.json` | none: read by Module:GameTable to draw the game's glyphs |
| `Module:Grimoire/data.json` | none: drawn from the JSON |
| `Module:Guilds/data.json` | none: drawn from the JSON |
| `Module:HatRack/data.json` | none: drawn from the JSON |
| `Module:HiddenCaps/data.json` | none: drawn from the JSON |
| `Module:Islands/data.json` | none: drawn from the JSON |
| `Module:Item/data.json` | `ItemData` |
| `Module:ItemExtras/data.json` | `CardData`, `FishingToolkits`, `GoldenFoods`, `ItemSets`, `StampData`, `StatueData`, `TrapBoxTiers` |
| `Module:ItemRecipe/data.json` | `ItemRecipeSteps`, `ItemRecipes` |
| `Module:ItemSource/data.json` | `ItemSourceData` |
| `Module:ItemUses/data.json` | `ItemUses` |
| `Module:JellyOperator/data.json` | none: drawn from the JSON |
| `Module:JellySlots/data.json` | none: drawn from the JSON |
| `Module:Killroy/data.json` | none: drawn from the JSON |
| `Module:Lab Rotation/data.json` | none: drawn from the JSON |
| `Module:Laboratory/data.json` | none: drawn from the JSON |
| `Module:Leaderboards/data.json` | none: drawn from the JSON |
| `Module:LegendTalents/data.json` | none: drawn from the JSON |
| `Module:LimitedSpecials/data.json` | none: drawn from the JSON |
| `Module:MasterclassDrops/data.json` | none: drawn from the JSON |
| `Module:Mechanics/data.json` | none: drawn from the JSON |
| `Module:Menagerie/data.json` | none: drawn from the JSON |
| `Module:Minehead/data.json` | none: drawn from the JSON |
| `Module:Minigames/data.json` | none: drawn from the JSON |
| `Module:MultiMeritocracy/data.json` | none: drawn from the JSON |
| `Module:NPC/data.json` | `NPCData` |
| `Module:NPCDialogue/data.json` | `NPCDialogue` |
| `Module:Obols/data.json` | none: drawn from the JSON |
| `Module:OreMunch/data.json` | none: drawn from the JSON |
| `Module:Orion/data.json` | none: drawn from the JSON |
| `Module:PackMule/data.json` | none: drawn from the JSON |
| `Module:PetMart/data.json` | none: drawn from the JSON |
| `Module:Poppy/data.json` | none: drawn from the JSON |
| `Module:PortalRequirements/data.json` | none: drawn from the JSON |
| `Module:PostOffice/data.json` | none: drawn from the JSON |
| `Module:Quest/data.json` | `QuestData` |
| `Module:RandomEvents/data.json` | none: drawn from the JSON |
| `Module:Research/data.json` | none: drawn from the JSON |
| `Module:ResourceFund/data.json` | none: drawn from the JSON |
| `Module:RoyalArmory/data.json` | `RoyalArmory` |
| `Module:RoyalGuardian/data.json` | none: drawn from the JSON |
| `Module:SailingShips/data.json` | none: drawn from the JSON |
| `Module:SaltLick/data.json` | none: drawn from the JSON |
| `Module:SetBonuses/data.json` | none: drawn from the JSON |
| `Module:SkeletonKey/data.json` | none: drawn from the JSON |
| `Module:Skilling/data.json` | none: drawn from the JSON |
| `Module:SkillMastery/data.json` | none: drawn from the JSON |
| `Module:Sneaking/data.json` | none: drawn from the JSON |
| `Module:Spelunking/data.json` | `SpelunkingAmber`, `SpelunkingChapters`, `SpelunkingElixirs`, `SpelunkingHauls`, `SpelunkingRocks`, `SpelunkingShop`, `SpelunkingTunnels` |
| `Module:Stamps/data.json` | none: drawn from the JSON |
| `Module:StarSigns/data.json` | none: drawn from the JSON |
| `Module:Summoning/data.json` | none: drawn from the JSON |
| `Module:SuperTalents/data.json` | none: drawn from the JSON |
| `Module:SushiStation/data.json` | `Sushi`, `SushiUpgrades` |
| `Module:Talent/data.json` | `Talents` |
| `Module:TalentBookLibrary/data.json` | none: drawn from the JSON |
| `Module:TalentTab/data.json` | `TalentTabs` |
| `Module:Tasks/data.json` | none: drawn from the JSON |
| `Module:Tesseract/data.json` | none: drawn from the JSON |
| `Module:TheRift/data.json` | none: drawn from the JSON |
| `Module:Tome/data.json` | `Tome` |
| `Module:Tournament/data.json` | none: drawn from the JSON |
| `Module:Trapping/data.json` | none: drawn from the JSON |
| `Module:UpgradeVault/data.json` | none: drawn from the JSON |
| `Module:Vendors/data.json` | none: drawn from the JSON |
| `Module:WeeklyBattles/data.json` | none: drawn from the JSON |
| `Module:WindWalker/data.json` | none: drawn from the JSON |
| `Module:Worlds/data.json` | none: drawn from the JSON |
| `Module:Worship/data.json` | none: drawn from the JSON |
| `Module:ZenithMarket/data.json` | none: drawn from the JSON |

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
pages that record it, or written on the item's page by an editor. It is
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
