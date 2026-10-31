# Declarations

Which declaration to use, by job. Each entry is the kind's own docstring (written by `library` from it, so it cannot drift).

## Read the game's data

### `Section`

A section of the build read into ``model`` rows, its shape the option given.

- **Reads**: One raw section the extractor wrote (``generated/sections/<v>/<Name>.json``), or one entry of a ragged one (``entry=``): a list of rows (``AtomInfo``: ``[["Hydrogen_-_Stamp_Decreaser", "1", ...], ...]``), a map (``keyed=True``: ``{"Copper": {...}, ...}``), a list of groups (``grouped=True``: the ``RandoListo`` lists of lists), or one value (``one=True``). :mod:`~idleonwikibot.repos._core.section_kinds` says which shape a section has; ``docs/sections.md`` lists every section with the declaration that fits it.
- **Gives**: The rows, each read into the model named first, on the repository's attribute: by position (``dict[int, M]``), by key (``keyed``, ``dict[str, M]``), in groups (``grouped``, ``list[Group[M]]``), the one value (``one``, ``M``; ``optional=True`` gives ``None`` on a build without it), or several entries of a ragged section in the order named (``entries=(2, 5)``, ``tuple[M | None, ...]``). A row that does not fit is reported and left out.
- **Use when**: A repository reads the game's data as it ships: one table or value of the bundle.
- **Not when**: The input is a code fact's record (`FactGroups`, `FactEntries`), a rule's values (`Priced`, `Stepped`), or another repository's rows (`Combined` with `Join`).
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

### `Priced`

A rule priced on each row of ``over``; ``args`` only where its arguments pick no section row, and ``arguments`` the literal ones after the row's.

- **Reads**: A rules fact's rule (``ArcadeCost``) and the repository whose rows it prices (``over``), its arguments from each row (``args``).
- **Gives**: The rule's price on each row: a formula the writer publishes (``RulePrice``), held whole where joined (``into="cost"``).
- **Use when**: A row's cost or value is a rule the game runs on it, and the page shows the rule's formula.
- **Not when**: The page shows the rule's value at levels (`Stepped`, `Tested`, `At`, `Summed`).
- **Example**: ``Join(Priced(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",)), into="cost")``.

### `Stepped`

A rule run with one save slot at a step; how far is the page's (``Sampled``).

- **Reads**: A rules fact's rule and the save slot it reads, set step by step.
- **Gives**: The rule's value at each step of a range the page chooses (`Sampled`).
- **Use when**: A page tabulates a rule over levels, waves or counts the game sets no end to.
- **Not when**: The game tests the input at given values (`Tested`), or a row names the level (`At`).
- **Example**: ``stepped = Stepped(CAVERN_RULES, "HoundNextOpalScoreReq", shown="round")`` (`CavernStepRulesRepo`).

### `SteppedRepo`

A rule at each step of a save slot, on each row of another repository (:class:`Stepped`).

- **Reads**: A `Stepped` declaration (``stepped``): one rule and the save slot it steps.
- **Gives**: The rule at each step, the rows a `Sampled` range on a page reads.
- **Use when**: A page tabulates a stepped rule: the repository its `Sampled` runs.
- **Not when**: The rule is priced as one formula (`Priced`) or tested at given values (`Tested`).
- **Example**: ``class HoundOpalScoreRepo(SteppedRepo): stepped = Stepped(CAVERN_RULES, "HoundNextOpalScoreReq", shown="round")``.

### `Tested`

A rule at each value its code tests the page input ``input`` equal to, run with ``arguments``; each row keyed by the value plus ``offset``. ``page`` sets the rule's other page inputs.

- **Reads**: A rules fact's rule and the values its code tests its input against.
- **Gives**: One row per tested value, the rule's value there.
- **Use when**: The game branches on given values of the input (the arcade's levels past the gold balls).
- **Not when**: The input runs over a range (`Stepped`).
- **Example**: ``tested = Tested(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,))`` (`ArcadeLevelBonusRepo`).

### `At`

A rule on each row of ``over``, with its page input ``input`` at the row's ``at`` field where one is named; ``page`` sets the rule's other page inputs.

- **Reads**: A rules fact's rule, the repository whose rows it runs on and the field naming each row's input.
- **Gives**: The rule's value on each row at that row's own level.
- **Use when**: A row shows the rule at a level it holds (its maximum).
- **Not when**: The level is the page's choice (`Stepped`), or every level matters (`Summed`).
- **Example**: ``At(ARCADE_BONUS, "ArcadeBonus", over=ArcadeShopBonusRepo, at="max_level", args=("index",))``.

### `Summed`

A rule summed over its page input ``input`` from 0 up to each row's ``upto`` field, on each row of ``over``; ``page`` sets the rule's other page inputs (a stamp past its floor).

- **Reads**: A rules fact's rule, the repository whose rows it runs on and the field each row's sum runs to.
- **Gives**: The rule summed from 0 up to each row's ``upto`` (a cost to max).
- **Use when**: A page shows a total over levels the row bounds.
- **Not when**: The page shows the value at one level (`At`) or a formula (`Priced`).
- **Example**: ``COST_TO_MAX = Summed(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, upto="max_level", args=("index",))``.

### `Answered`

Every pair of arguments a rule answers, each on the row of ``over`` whose own save slot its run reads.

- **Reads**: A rules fact's rule that reads a save slot per row, and the rows of ``over`` whose slot it reads.
- **Gives**: Every pair of arguments the rule answers, on the row whose slot its run reads: a table of answers.
- **Use when**: A row's bonus is a rule over several of its own inputs (the Lamp's wishes).
- **Not when**: The rule takes one input (`Stepped`, `Tested`).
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

- **Reads**: One source with one row per thing: a repository, a rule declaration (`Priced`, `Tested`, ...), or an override file's ``table``.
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

- **Reads**: `Stepped` repositories and the range of steps a page lists (`page_rows`, or the rule's own).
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
