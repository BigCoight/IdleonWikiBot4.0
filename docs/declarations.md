# Declarations

Which declaration to use, by job. Each entry is the kind's own docstring (written by `library` from it, so it cannot drift).

## Read the game's data

### `Section`

A section of the build read into ``model`` rows, its shape the option given.

- **Reads**: One raw section the extractor wrote (``generated/sections/<v>/<Name>.json``), or one entry of a ragged one (``entry=``): a list of rows (``AtomInfo``: ``[["Hydrogen_-_Stamp_Decreaser", "1", ...], ...]``), a map (``keyed=True``: ``{"Copper": {...}, ...}``), a list of groups (``grouped=True``: the ``RandoListo`` lists of lists), or one value (``one=True``). :mod:`~idleonwikibot.repos._core.section_kinds` says which shape a section has; ``docs/sections.md`` lists every section with the declaration that fits it.
- **Gives**: The rows, each read into the model named first, on the repository's attribute: by position (``dict[int, M]``), by key (``keyed``, ``dict[str, M]``), in groups (``grouped``, ``list[Group[M]]``), the one value (``one``, ``M``; ``optional=True`` gives ``None`` on a build without it), or several entries of a ragged section in the order named (``entries=(2, 5)``, ``tuple[M | None, ...]``). A row that does not fit is reported and left out.
- **Use when**: A repository reads the game's data as it ships: one table or value of the bundle.
- **Not when**: The input is a code fact's record (`FactGroups`, `FactEntries`), a rule's values (`Rule`), or another repository's rows (`Combined` with `Join`).
- **Example**: ``achievements = Section(Texts, "RegAchieves")``, ``steam_numbers = Section(Wholes, "AchSteam2Reg", one=True)`` (`AchievementRepo`); ``pools = Section(TextRows, "FishPools", keyed=True)`` (`CardDropChanceRepo`).

### `Across`

Rows by position across entries of a ragged section, each field from its own entry (``fields``: a field to its entry's name); the first entry fixes the rows. ``fixed`` gives every row the same value of a field the section does not hold (a share of a rule the screen draws, until a fact reads it).

- **Reads**: A ragged section whose entries are parallel lists (``HolesInfo``: one entry per field of the studies).
- **Gives**: One row per position, each field from its own entry.
- **Use when**: One table's columns are spread over several entries of one section.
- **Not when**: A table sits in one entry (`Section` with ``entry=``), or each row is one joined string (`Split`).
- **Example**: ``studies = Across(BolaiaStudy, "HolesInfo", position="index", cavern="BolaiaCaverns", ...)``.

### `Split`

Entry ``entry`` of a ragged section, one row per string of fields joined by ``mark``, read by the model's declared columns; a row of any other width than the model's is reported and left out, since the game reads each field by its place and one field more or less moves every later one.

- **Reads**: One entry of a ragged section, a list of strings each joining a row's fields by ``mark``.
- **Gives**: One row per string, its fields read by the model's columns.
- **Use when**: A row's fields arrive joined in one string (``"1|2|Gambit Bonus"``).
- **Not when**: Each row is a list already (`Section`), or the entry is one flat run (`Chunks`).
- **Example**: ``bonuses = Split(GambitBonus, "HolesInfo", "GambitBonuses", mark="|", position="index")``.

### `Chunks`

Entry ``entry`` of a ragged section read as runs of values, each as wide as the model's declared columns (``HolesInfo``'s bell bonuses: a text, then its value); a trailing run short of that is reported, never read with a field missing.

- **Reads**: One entry of a ragged section, a flat run of values, a row every so many.
- **Gives**: One row per run, as wide as the model's declared columns.
- **Use when**: Rows arrive flattened into one list.
- **Not when**: Each row is a list (`Section`) or a joined string (`Split`).
- **Example**: ``bonuses = Chunks(BellBonus, "HolesInfo", "BellBonuss", position="index")``.

## Read a code fact

### `FactGroups`

The groups ``groups`` reads of ``fact``'s record (a map of lists of ``E``), as ``model`` rows tagged with their key under ``group``.

- **Reads**: A code fact's record holding a map of lists (``arcade_grants``: each bucket's draws by tier).
- **Gives**: One ``model`` row per list entry, tagged with its list's key under ``group``, keyed by position.
- **Use when**: A repository reads rows a code fact holds in groups.
- **Not when**: The rows sit in a raw section (`Section` with ``grouped=True``) or the fact holds a map of single entries (`FactEntries`).
- **Example**: ``code = FactGroups(ARCADE_GRANTS, bucket_draws, ArcadeCodeDraw, group="tier")`` (`ArcadeCodeDrawRepo`).

### `FactEntries`

The entries ``entries`` reads of ``fact``'s record (a map of ``E`` by key, a reward's grant by its id), as ``model`` rows with the key under ``key``; an entry that does not fit is reported and left out.

- **Reads**: A code fact's record holding a map of entries by key (``arcade_grants``: each reward's grant by its id).
- **Gives**: One ``model`` row per entry, its key under ``key``.
- **Use when**: A repository reads one-per-key rows a code fact holds.
- **Not when**: The fact holds lists (`FactGroups`), or the rows are a raw section's (`Section` with ``keyed=True``).
- **Example**: ``grants = FactEntries(ARCADE_GRANTS, grants_of, ArcadeGrant, key="id")`` (`ArcadeGrantFacts`).

## Run a rule

### `Rule`

A rule a repository runs, on each row of ``over`` or once with ``arguments``, its page input as ``mode`` says.

- **Reads**: A rules fact's rule, and the repository whose rows it runs on (``over``) with the fields ``args`` and ``field`` name.
- **Gives**: Per ``mode``: a formula (``RulePrice``), a value per row (``RuleTested``), a total per row (``RuleTotal``), a row per tested level (``RuleTested``), a step per sampled level (``RuleStep``), a yes or no per row (``RuleTest``) or a number per row (``RuleValue``).
- **Use when**: A row's cost, value or table is a rule the game runs; the page shows its formula, a value or a table.
- **Not when**: The rule answers several inputs of a row at once (`Answered`), or the game holds the value in data (`Section`).
- **Example**: ``Join(Rule(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",), mode=Mode.PRICED), into="cost")``; ``declared = Rule(CAVERN_RULES, "HoundNextOpalScoreReq", shown="round", mode=Mode.STEPPED)``.

### `Mode`

What a rule's page input does: the one value of a run not read from the game.

- **Reads**: Nothing: it is named on a `Rule`.
- **Gives**: ``PRICED`` the rule's formula, the input left open; ``AT`` its value at the row's ``field``; ``SUMMED`` its values summed from 0 up to the row's ``field``; ``TESTED`` its value at each input its code tests equal to; ``STEPPED`` its value with a save slot (``field``, by save name) at each step a page samples (`Sampled`); ``HOLDS`` whether it answers yes on each row, ``VALUED`` its number on each row (or once with no ``over``), both on a fresh account with ``terms`` bound to the row's fields.
- **Use when**: Declaring a `Rule`: the mode is the one part that differs between a cost formula, a value at a level, a cost to max, the game's tested levels and a table over levels.
- **Not when**: The rule answers several inputs of a row at once (`Answered`).
- **Example**: ``Rule(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",), mode=Mode.SUMMED, field="max_level")``.

### `SteppedRepo`

A rule at each step of a save slot, on each row of another repository (a :class:`Rule`, ``Mode.STEPPED``).

- **Reads**: A `Rule` in ``Mode.STEPPED`` (``declared``): one rule and the save slot it steps.
- **Gives**: The rule at each step, the rows a `Sampled` range on a page reads.
- **Use when**: A page tabulates a stepped rule: the repository its `Sampled` runs.
- **Not when**: The rule is priced as one formula or tested at given values (another `Mode`).
- **Example**: ``class HoundOpalScoreRepo(SteppedRepo): declared = Rule(CAVERN_RULES, "HoundNextOpalScoreReq", shown="round", mode=Mode.STEPPED)``.

### `Answered`

Every pair of arguments a rule answers, each on the row of ``over`` whose own save slot its run reads.

- **Reads**: A rules fact's rule that reads a save slot per row, and the rows of ``over`` whose slot it reads.
- **Gives**: Every pair of arguments the rule answers, on the row whose slot its run reads: a table of answers.
- **Use when**: A row's bonus is a rule over several of its own inputs (the Lamp's wishes).
- **Not when**: The rule takes one input (a `Rule`, ``Mode.STEPPED`` or ``Mode.TESTED``).
- **Example**: ``Join(Answered(BUFF_CAVERN_RULES, "LampBonuses", over=LampWishRepo, slot_by="index"), ...)``.

## Join

### `Combined`

One row per thing, joined from :attr:`primary` and :attr:`joins`, each row the ``R`` it names.

- **Reads**: Its ``primary`` repository and each `Join`'s source: repositories, rules run on each row, override files.
- **Gives**: One ``R`` row per primary row, by the primary's key and in its order, the joined fields filled from each source (``None`` where a source holds none); exported, stored and diffed.
- **Use when**: One thing of the game is described in several tables, codes or rules (a guild bonus, its screen's cost).
- **Not when**: The join adds the wiki's words or pictures (`JoinedView`), or the rows group another's (`GroupedRepo`).
- **Example**: ``class GuildBonus(Combined[GuildBonusRow]): primary = GuildBonusRepo; joins = (Join(GuildBonusScreenRepo, to="position", drop=("index",)),)``.

### `Join`

A source with one row per thing, joined onto the primary's rows: a repository, a rule run on each primary row, or an override file's ``table`` (its rows' fields ``take``, each row naming its row by ``by``; its claim, each row naming a row and each row named, is checked on every build).

- **Reads**: One source with one row per thing: a repository, a rule declaration (`Rule`, `Answered`), or an override file's ``table``.
- **Gives**: Its fields on the combined row, under ``rename``'s names, or its row whole under ``into``.
- **Use when**: A `Combined` or a `JoinedView` takes a source's fields; a `GroupedRepo` an override file's table.
- **Not when**: The source holds several rows per thing (group them first: `GroupedRepo`), or it is a section (read it into a repository first: `Section`).
- **Example**: ``Join(GuildBonusScreenRepo, to="position", drop=("index",))``; ``Join(ArcadeBucketsFile, table="bucket", by="tier", take=("name",))``.

### `JoinedView`

A view whose rows are ``primary``'s joined with ``joins`` (repositories and views), each the ``R`` it names.

- **Reads**: Its ``primary`` repository or view and each `Join`'s source, repositories and views only.
- **Gives**: One ``R`` row per primary row, as a `Combined` gives them, built for the build being sent and never exported.
- **Use when**: A page needs a repository's rows joined with wiki-side data: told names, pictures, override words.
- **Not when**: Every source is game data (`Combined`, which the changelog sees), or one rule is joined (a repository's `Combined`).
- **Example**: ``class BonusListing(JoinedView[BonusListingRow]): primary = BonusEntryRepo; joins = (Join(BonusRows, rename={"name": "listed_name"}), ...)``.

## Group

### `Grouped`

``over``'s rows grouped by their field ``by``, each group's rows held under ``into``.

- **Reads**: One repository's rows and the field they are grouped by.
- **Gives**: The declaration a `GroupedRepo` builds from: each value's rows under ``into``.
- **Use when**: A `GroupedRepo` declares what it groups.
- **Not when**: The rows group in the raw section itself (`Section` with ``grouped=True``).
- **Example**: ``grouped = Grouped(ArcadeBucketRewardRepo, by="tier", into="rewards")`` (`ArcadeBucketRepo`).

### `GroupedRepo`

A grouping of another repository's rows (:class:`Grouped`), one row per value, in first-seen order.

- **Reads**: Another repository's rows (its `Grouped`), and override files' tables joined on each group (`Join` with ``table=``).
- **Gives**: One ``G`` row per value of the grouping field, in first-seen order, its rows held under ``into``.
- **Use when**: Several rows describe one thing (a bucket's rewards) and the page lists them together.
- **Not when**: Each thing has one row in each table (`Combined`).
- **Example**: ``class ArcadeBucketRepo(GroupedRepo[ArcadeBucketRow]): grouped = Grouped(ArcadeBucketRewardRepo, by="tier", into="rewards")``.

## Publish a page

### `Table`

One table a subject declares.

- **Reads**: A repository or view (or a `Sampled`, or a method's rows), and how the page draws it.
- **Gives**: One table of the data page: its rows published by the writer, keyed, with notes and columns.
- **Use when**: A module draws rows as a table.
- **Not when**: A module reads rows by key with no table (`Keyed`) or reads one block of values (`Values`).
- **Example**: ``bonuses = d.Table(arcade.ArcadeShop, key="order", row=ShopBonus)`` (`Arcade`).

### `Keyed`

A map of rows by key a page publishes at its top level, where its modules read a row by its key rather than draw a table.

- **Reads**: A repository or view, its rows typed ``R``, and an optional `Shown` row over them.
- **Gives**: A map of rows by a field at the page's top level (the field leaves the row).
- **Use when**: A module reads rows by name (``{{BonusModifiers|bonuses=...}}``).
- **Not when**: The module draws a table (`Table`) or reads page values (`Values`).
- **Example**: ``bonuses = d.Keyed(bonus_views.BonusListing, key="name", row=BonusShown, hidden=(...))`` (`Bonuses`).

### `Listed`

A list of rows a page publishes at its top level, each row as it stands or through a `Shown` row, and the counts the page's ``_generated`` carries of them.

- **Reads**: A repository or view, its rows typed ``R``, and an optional `Shown` row over them.
- **Gives**: A list of rows at the page's top level, and its counts under ``_generated``.
- **Use when**: A Cargo store or a module reads every row in turn (``Module:ItemUses/data.json``'s ``uses``).
- **Not when**: A module reads rows by name (`Keyed`) or draws a table (`Table`).
- **Example**: ``uses = d.Listed(items.ItemUseEntryRepo, counts={"items": items.ItemUsageRepo, "uses": None})`` (`ItemUses`).

### `Values`

One block of a page's own values, published once under ``_tables.values.values``.

- **Reads**: A repository or a `Sampled` range, and where the block sits under ``values``.
- **Gives**: One block of the page's own values: a list, a map by ``key=``, lists by ``group=``, or one row (``one=``).
- **Use when**: A module reads a grid or a set of values beside its tables.
- **Not when**: The rows are drawn as a table (`Table`) or read by name at the top level (`Keyed`).
- **Example**: ``well_opals = d.Values(d.Sampled((the_caverns.WellOpalCostRepo,), WELL_OPALS, offset=1), under="grids.wellOpals")``.

### `Shown`

Columns derived for display over a repository's or a view's row ``S``: the row is published as it stands, then these fields after it. Its ``of`` derives them from the typed row; it repeats none of the row's.

- **Reads**: A table's or block's typed source row ``S``.
- **Gives**: The source row as it stands, then the display columns the `Shown` row declares (owning those names).
- **Use when**: A page needs a column the row does not hold: words a page writes, a spaced text, a label.
- **Not when**: The column is game data (a field of the repository's model) or a join (`Join`, `JoinedView`).
- **Example**: ``class BonusShown(d.Shown[BonusListingRow]): name: str; text: str = ""`` (`Bonuses`).

### `Sampled`

Stepped rules run at every step of a range the page chose.

- **Reads**: `SteppedRepo` repositories and the range of steps a page lists (`page_rows`, or the rule's own).
- **Gives**: One row per step and rule (``steps``), or per series (a grid's rows).
- **Use when**: A page tabulates stepped rules over a range.
- **Not when**: The table is a repository's rows as they stand (a repository in `Table`).
- **Example**: ``d.Table(d.Sampled((the_caverns.VillagerExpRepo,), VILLAGER_LEVELS), key="key")``.

### `page_rows`

The steps a page lists of a quantity the game sets no end to (``range(start, stop)``), with the page's reason: what it lists and why there. A count the game holds is read, and a cap it sets is a fact, instead.

- **Reads**: The first and stop step of a range the game sets no end to, and the page's reason for it.
- **Gives**: The range a `Sampled` runs over, its reason counted with the bot's own numbers.
- **Use when**: A sampled table needs an end and the game gives none.
- **Not when**: The game caps the input (read the cap: a fact, or ``pending(..., why="fact: ...")``).
- **Example**: ``VILLAGER_LEVELS = d.page_rows(1, 200, why="Module:Caverns lists villager levels 1 to 199; ...")``.
