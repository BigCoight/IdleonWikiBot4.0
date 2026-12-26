# Library

What the package already holds, by need. Search this and the other catalogues (`docs/fact_library.md`) before writing a helper: a copy of one fails the merge review and the tests that name the helper to use. Written by `python -m idleonwikibot library`; a test fails when it is out of date.

## Game text and plain text

- `despace` (`models._core.types`): Turn ``Quick_Ref_Access`` into ``Quick Ref Access``
- `writes_as_integer` (`models._core.types`): Whether this number should be *written out* as an integer
- `whole_or_float` (`models._core.types`): A number as an int where it is whole, else as the float it is
- `titlecase` (`models._core.types`): Title-case a short category name: ``ORE`` becomes ``Ore``
- class `GameText` (`models._core.types`): The game's text, in both the form it ships and the form it reads in
- `shipped` (`models._core.types`): The game's text as it ships, underscores and marks kept: a :class:`GameText`'s ``raw``
- `spaced` (`models._core.types`): The game's text with its underscores made spaces, and nothing else
- `spaced_words` (`models._core.types`): The game's ``|``-separated words (one per level of a task or a purchase), each :func:`spaced`
- class `TwoForms` (`models._core.types`): Marks a field as carrying both forms of the game's text
- class `GameId` (`models._core.types`): An id as the game writes it, validated as text and kept as its own type, so the page's writer knows what it names
- class `ItemId` (`models._core.types`): An item's id as the game writes it (``ArcBallOmega``)
- class `MonsterId` (`models._core.types`): A monster's id as the game writes it (``babaMummy``): a companion, a boss
- class `QuestKey` (`models._core.types`): A quest's key, ``<NPC>: <quest>``, the NPC by its spaced game name
- `snake` (`core.text`): ``GuildBonus`` as the module or table name the tree uses: ``guild_bonus``
- `file_stem` (`core.text`): ``assets/data/Ccards27.png`` -> ``Ccards27``: the file's name without folder or suffix
- `file_named` (`core.text`): ``name`` as a file stem: each character Windows refuses in a file name made ``_``, ends trimmed
- `nth` (`core.text`): ``values[index]``, or ``None`` past the end
- `distinct` (`core.text`): ``values`` without repeats, each where it first comes
- `mention` (`core.text`): The first of ``texts`` that names ``name``, and how it words it: its position, and as many of its words as ``name`` has from where ``name``'s first word stands (``Jelly Operator`` in "Boosts your Jelly Operator Bloodcell gain" for ``Jelly Operation``)
- `words` (`core.text`): ``HatRack`` as words: ``Hat Rack`` (``gamingPC`` ``gaming PC``, ``LAB`` ``LAB``, ``Research_Desk`` ``Research Desk``)
- `continued` (`core.text`): Two lines the game splits one text over (``...`` ending the first and starting the second) as one text: a space between them where the first breaks mid-sentence, on a word that carries on, and a full stop where it ends one

## Numbers and words on a page

- class `Template` (`core.wiki.numbers`): The three answers a field can have
- class `Choice` (`core.wiki.numbers`): One field's answer, and the evidence written down for it
- class `Unwritable` (`core.wiki.numbers`): A value the named template would refuse, so nothing is written
- `choices` (`core.wiki.numbers`): Every field's answer, keyed by repository and field name
- `chosen` (`core.wiki.numbers`): Which template one field's values go through
- `positional` (`core.wiki.numbers`): One published number as digits the templates can read
- `figure` (`core.wiki.numbers`): A number to ``digits`` significant figures, written positionally
- `to_places` (`core.wiki.numbers`)
- `to_places` (`core.wiki.numbers`)
- `to_places` (`core.wiki.numbers`)
- `to_places` (`core.wiki.numbers`): A figure as a page shows it to ``places`` decimal places: ``3.333`` to one place is ``3.3`` (Python's rounding of the float, a half to the even neighbour where the float holds it exactly); None stays None
- `nonzero` (`core.wiki.numbers`): A count, or None where it is 0: a cell left empty where nothing is needed
- `places_then_commas` (`core.wiki.numbers`): A figure to ``places`` decimal places below ``whole_from``, and whole with commas from there: ``2.01``, ``2,000,000``
- class `Labelled` (`core.wiki.numbers`): An amount with the label a page writes after it (``5`` ``STR``)
- `signed_amounts` (`core.wiki.numbers`): Amounts with their labels, each signed: ``+5 STR, -1 AGI``
- `wrapped` (`core.wiki.numbers`): One side of a changelog line, through the template its field takes
- `readable` (`core.wiki.numbers`): Whether two values come out of the template as one string
- `exact` (`core.wiki.numbers`): An exact figure in full, with separators: a price the reader pays
- `price` (`core.wiki.numbers`): A price as a string a page formats exactly
- `multiplier` (`core.wiki.numbers`): A multiplier as the game's ``NotateNumber(..., "MultiplierInfo")`` writes it
- `chance_text` (`core.wiki.numbers`): A chance as a table draws it: ``{{Chancedisplay}}`` of its figure, a dash for none
- `colour_code` (`core.wiki.numbers`): A colour as the page writes one: ``#959494`` for 149, 148, 148
- `and_beyond` (`core.wiki.numbers`): A number (:func:`figure`), written ``26+`` where what it holds holds past it too
- `listed` (`core.wiki.words`): ``a``, ``a and b``, ``a, b and c``
- `among` (`core.wiki.words`): Which of ``everyone`` are ``given``, by the shorter list: ``All``, ``All but c and d``, ``a and b``; a lone one by its name
- `name_key` (`core.wiki.words`): A name in a form a Cargo query can carry: its apostrophes removed, not escaped
- `screen_text` (`core.wiki.words`): A text the screen cuts over two lines, as one text (:func:`core.text.continued`); None where it shows the text whole
- class `Scored` (`core.wiki.words`): A player's place: their name and score
- `with_score` (`core.wiki.words`): ``Bo (1,234)``: a player and their score, whole and with commas; blank where nobody held the place
- `with_commas` (`core.wiki.words`): ``5, 6, 7``: each value written out, between commas; None for none
- `counted` (`core.wiki.words`): ``1 tool``, ``2 tools``: so many of a word; None for a thing that stands alone (no word)
- `long_day` (`core.wiki.words`): ``2026-09-18`` as ``September 18, 2026``
- `dated` (`core.wiki.words`): A day as :func:`long_day` writes it, or the build (``Version 1.02``) where it is not known
- `span` (`core.wiki.words`): From ``start`` to ``end``, with an en dash: ``March 17, 2026 &ndash; Current``
- `available` (`core.wiki.words`): The days something was in the game, ``December 13, 2026 &ndash; Current``: from the day its first build was published to the day of the first build without it, each a build's name (:func:`dated`) where the day is unknown
- `capitalised` (`core.wiki.words`): The game's words as the wiki writes a name of them, each capitalised once: a purchase's, a talent's
- `yes_no` (`core.wiki.words`): A flag as a table cell says it: ``Yes`` or ``No``
- `blank_if_none` (`core.wiki.words`): ``text``, or the empty text a page tests for where there is none
- `with_added` (`core.wiki.words`): ``text``, then ``label`` and ``added`` on a line of their own; ``label`` and ``added`` alone where ``text`` is ``no_text`` (a placeholder, not text); ``text`` where nothing is added
- `ordinal` (`core.wiki.words`): An ordinal: 1st, 2nd, 3rd, 9th, 26th
- `after_or_never` (`core.wiki.words`): ``what`` after the ``count``-th (``A miss after the 10th scoring hit``); ``Never`` with no count
- `off_straight` (`core.wiki.words`): An angle as its size off ``straight`` and which way (``° up`` below it, ``° down`` above); none and no words where it is straight
- class `Percent` (`models._core.units`): A figure the game writes as a percent: ``25`` is one in four (a bucket panel's ``25%``)
- class `Milliseconds` (`models._core.units`): A time the game writes in milliseconds (a timer's delay)
- `says` (`core.wiki.readouts`): One description split into what it does and what the game reads out
- `without_phrases` (`core.wiki.readouts`): The game's text with each phrase cut from where it starts to the end of its ``@``-separated line, and a line left empty dropped
- `item_field` (`core.wiki.cargo_fields`): One field of an item's row, or nothing where it holds nothing
- `nested` (`core.wiki.cargo_fields`): An item block's nested object ``name`` (a card's ``cardData``, a stamp's ``scaling``), or nothing where it holds none: each nested object is a Cargo table of its own
- `nested_entries` (`core.wiki.cargo_fields`): An item block's list of objects ``name`` (a trap box's ``times``), each a row of its own table
- class `PerLevel` (`core.wiki.curves`): A per-level curve as ``Module:PerLevel`` and the Calculator gadget read it: what :func:`curve` and :func:`fitted_curve` make and a row carries
- `whole` (`core.wiki.curves`)
- `whole` (`core.wiki.curves`)
- `whole` (`core.wiki.curves`): A price as a number rather than as a float
- `per_level` (`core.wiki.curves`): A game mark filled per level: ``{10 per level}``, or ``{50 + 10 per level}`` over a base
- `curve` (`core.wiki.curves`): A per-level fill as data: the curve a table publishes in place of its text
- `notation_figure` (`core.wiki.curves`): A number as a per-level fill writes it
- `fitted_curve` (`core.wiki.curves`): A curve from a fit of the game's own expression (``models.common.level_curve``)
- `curve_text` (`core.wiki.curves`): The notation of a curve from :func:`curve`, as ``Module:PerLevel`` writes it
- `scaling` (`core.wiki.curves`): One scaling as its three fields, ``form``, ``x1`` and ``x2``, or three blanks where there is none
- `scaling_curve` (`core.wiki.curves`): A game scaling as a curve of the level (:func:`fitted_curve`); None for none or a constant
- `inverse_curve` (`core.wiki.curves`): A screen's ``}`` over a decaying scaling: ``of`` less the bonus, by level; None where it writes none
- `members_curve` (`core.wiki.curves`): A screen's ``]``: the level plus ``start``; None where it writes none
- `readable` (`core.wiki.curves`): A formula in the gadget's language as a reader follows it: ``pow(a, b)`` of two plain terms is ``a^b`` (each in brackets where it is a sum), ``*``, ``/`` and ``-`` are ``×``, ``÷`` and ``−``, ``jsround`` is ``round`` and ``L`` the counter
- `curve_formula` (`core.wiki.curves`): A curve as a calculator formula of the level ``L``: ``70 * L / (200 + L)`` for ``decay`` 70, 200
- `power_of_ten` (`core.wiki.curves`): ``10^(base + per × count)`` as a fill: an amount the game counts in digits, as the amount
- class `ReadingSchedule` (`core.wiki.schedule`): What a page says about its readings (``Module:Update Schedule``'s values)
- class `UnreadSchedule` (`core.wiki.schedule`): The workflow's cron is not one this reader understands
- `cron` (`core.wiki.schedule`): The workflow's one ``schedule`` cron line
- `hours_and_minute` (`core.wiki.schedule`): The UTC hours and the minute a daily cron runs at
- `update_values` (`core.wiki.schedule`): What a page says about its readings: the UTC hours and minute they run at, the hours between them where they are evenly spaced, and the newest reading (``taken``: ISO 8601 UTC moments) in Pacific time and as a moment
- class `ReadingShown` (`core.wiki.schedule`): What a page says about a history's readings (``Module:Update Schedule``'s values): the UTC hours and minute they run at, the hours between them, and the newest reading in Pacific time and as a moment

## Places, worlds and names

- class `Place` (`repos._core.places`): A repository's system, its subsystem if it has one, and whether it is plumbing
- class `Area` (`repos._core.places`): One area of the taxonomy, as ``places.toml`` lists it
- class `Placed` (`repos._core.places`): A place resolved against the taxonomy
- class `PlaceError` (`repos._core.places`): A repository with no place, or a place the taxonomy does not list
- `snake` (`repos._core.places`): ``The Caverns`` -> ``the_caverns``
- `folder_path` (`repos._core.places`): A place's export folder as a package path: ``World 5/The Caverns`` -> ``world_5/the_caverns``
- `areas` (`repos._core.places`): ``places.toml``'s areas, in order
- `area` (`repos._core.places`): One area by its name (``World 7``)
- `world_names` (`repos._core.places`): The worlds' names in order: ``Blunder Hills`` 
- `named_openings` (`repos._core.places`): ``[opened_by]``: system -> the map station whose screen opens it, where that station is named otherwise (the Resource Fund opens from ``Stamps``)
- `opening_station` (`repos._core.places`): The name of the map station whose screen opens ``system``: its ``[opened_by]`` entry, else the system's own name (the station ``Hat Rack`` opens the Hat Rack)
- `resolve` (`repos._core.places`): ``place`` against the taxonomy
- `place_of` (`repos._core.places`): A repository's resolved place
- `folder_of` (`repos._core.places`): A repository's export folder: ``World 6/Sneaking``
- `folder_by_name` (`repos._core.places`): The folder today's repository of that class name is filed under, if it exists
- `key_of` (`repos._core.places`): Today's export key of a repository, ``Folder/Name``: how a keyed export read through ``renamed.current_keyed`` holds it
- `faults` (`repos._core.places`): Every repository with no place or one not in the taxonomy, and every system no repository sits in
- class `TitledBy` (`views.item_titles`): Which rule gave a title: a dungeon copy's suffix, a hat's type, or the wiki's own choice
- class `ItemTitle` (`views.item_titles`): One id and its title, keyed by namespace and id together (``item:Fish1D``): 52 ids are in two namespaces
- `is_dungeon_copy` (`views.item_titles`): Whether the game marks ``detail`` as an item of the dungeons
- `dungeon_copies` (`views.item_titles`): ``item:<id>`` to ``<name> (Dungeon)``, for each dungeon copy one ordinary item shares its name with
- `typed_items` (`views.item_titles`): ``item:<id>`` to ``<name> (<type>)``, for each item of a type in :data:`TYPED` a monster's name matches
- class `ItemTitleRepo` (`views.item_titles`): ``namespace:id`` to the wiki's title, where it is not the game's name: the rules, then ``[wiki_names]``
- `title_of` (`views.item_titles`): What the wiki calls one id: its title, else the game's name, else the id itself (a real reference a person can look up, visibly wrong on a page where an invented name would not be)
- `slab_names` (`core.wiki.shared_names`): Each wiki name held by more than one item in the Slab, with those items' ids in Slab order
- `problems` (`core.wiki.shared_names`): One line per name two Slab items still share, naming the item that should take another
- `renamed` (`core.wiki.shared_names`): Each item the wiki titles otherwise (``Source.titles``), by its id, with the name the game gives it
- `misnamed` (`core.wiki.shared_names`): Where a JSON page names a renamed item by the game's name, beside the item's id

## Pictures and files

- `scenery_animations` (`core.wiki.files`): Each scenery animation the images export wrote, as ``scenery/<name>`` and ``scenery/<folder>/<name>``, to its path under ``images``
- class `Action` (`core.wiki.files`): What the plan does with one file
- class `EmbargoUnaccounted` (`core.wiki.files`): An embargo page on the wiki has no entry in ``embargoes.toml``
- class `Candidate` (`core.wiki.files`): One file the run would put on the wiki
- class `FilePlan` (`core.wiki.files`): One candidate, judged
- class `Embargo` (`core.wiki.files`): One embargo entry from ``overrides/wiki/embargoes.toml``
- `embargoes` (`core.wiki.files`): The hand-kept entries
- `check_embargo_pages` (`core.wiki.files`): The live embargo pages, refused if any has no entry
- class `ImageIndex` (`core.wiki.files`): The images export of one build, looked up by file name
- `red_file_links` (`core.wiki.files`): The files these pages link to that the wiki does not have, by name
- `plan` (`core.wiki.files`): Judge each candidate against the embargoes and the live wiki
- `render` (`core.wiki.files`): The plan, one line per file, the action first
- `description` (`core.wiki.files`): The one source line a new file's description page carries
- `open_picture` (`core.wiki.files`): An exported picture by its asset path, as RGBA
- `picture_bytes` (`core.wiki.files`): An exported picture's file, by its asset path, as it is on disk
- `png_bytes` (`core.wiki.files`): A picture as PNG bytes
- class `Indexed` (`core.wiki.files`): A row that holds its index
- `index_number` (`core.wiki.files`): A row's number, as its picture is named: its index
- class `MissingIndex` (`views.picture_index`): A build has no picture index yet
- class `Rule` (`views.picture_index`): How one repository's rows are pictured (``row_pictures.toml``)
- `loose` (`views.picture_index`): A file name with case and everything but letters and digits dropped
- class `WikiFiles` (`views.picture_index`): The files the wiki holds: each SHA-1 to the files holding those bytes, and file redirects
- `rules` (`views.picture_index`): Each repository's rule, by class name
- class `RowPicture` (`views.picture_index`): A row's picture: a file the wiki holds, or an item drawn by ``{{ItemDisplay}}``
- class `PictureIndex` (`views.picture_index`): A build's index, as ``wiki-pictures`` wrote it
- `forget_loaded` (`views.picture_index`): Drop the indexes read so far: a build's index was written anew
- class `RowPictureFile` (`views.picture_index`): A row's picture as the index holds it: a file the wiki holds, or an item ``{{ItemDisplay}}`` draws
- class `RowPictures` (`views.picture_index`): Every row's picture, keyed ``Repository|key``, for a view to join (``Join(RowPictures, on="{repository}|{key}")``)
- `asset_files_held` (`views.picture_index`): Each game picture, by its internal path, to the wiki file holding the same bytes (``overrides/wiki/asset_files.toml``, written by ``core/wiki/asset_files.py``)
- class `AssetFile` (`views.picture_index`): The wiki file holding a game picture's bytes
- class `AssetFiles` (`views.picture_index`): Each game picture the wiki holds, keyed by its internal path, for a view to join by a sprite field
- `row_names` (`views.picture_index`): The wiki's names for ``repository``'s rows the game names nowhere (the reef's corals), by place from 0: ``bonus_systems.toml`` ``[names]``, one list per repository in the rows' order
- `row_name` (`views.picture_index`): The wiki's name for the row at ``place``, or "" where it has none
- `wiki_hashes` (`core.wiki.asset_files`): Every wiki file's SHA-1, to the first file name holding it
- `game_hashes` (`core.wiki.asset_files`): Each internal asset path the images export wrote, and each scenery animation (``scenery/<name>``), to its file's SHA-1
- `render` (`core.wiki.asset_files`)
- `asset_file` (`core.wiki.asset_files`): The wiki file holding the game's picture ``asset`` (an internal path), or None
- `item_picture` (`core.wiki.asset_files`): The wiki file holding an item's own picture, as the game draws it (``assets/data/<internal>.png``), or None
- `missing` (`core.wiki.asset_files`): The assets no wiki file holds yet, for an upload
- `main` (`core.wiki.asset_files`)

## Declared repositories

- class `Rows` (`repos._core.declared`): What a declared repository reads of its source: each row by its key, and the sections it reads
- class `Answered` (`repos._core.declared`): Every pair of arguments a rule answers, each on the row of ``over`` whose own save slot its run reads
- class `Declared` (`repos._core.declared`): A repository built from one :class:`Rule` over the rows of another; each kind builds one :class:`Mode`
- class `RuleReader` (`repos._core.declared`): Reads rules facts and the build's environment for a page's writer; it builds no rows
- class `PricedRepo` (`repos._core.declared`): A rule priced on each row of another repository (a :class:`Rule`, ``Mode.PRICED``)
- class `SteppedRepo` (`repos._core.declared`): A rule at each step of a save slot, on each row of another repository (a :class:`Rule`, ``Mode.STEPPED``)
- class `AnsweredRepo` (`repos._core.declared`): A rule's answers, each on the row of another repository whose save slot its run reads (:class:`Answered`)
- class `SummedRepo` (`repos._core.levelled`): A rule summed over its page input on each row of another repository (a :class:`Rule`, ``Mode.SUMMED``)
- class `TestedRepo` (`repos._core.levelled`): A rule at each value its code tests its page input equal to (a :class:`Rule`, ``Mode.TESTED``)
- class `AtRepo` (`repos._core.levelled`): A rule on each row of another repository at a level the row holds (a :class:`Rule`, ``Mode.AT``)
- class `Grouped` (`repos._core.grouped`): ``over``'s rows grouped by their field ``by``, each group's rows held under ``into``
- class `GroupedRepo` (`repos._core.grouped`): A grouping of another repository's rows (:class:`Grouped`), one row per value, in first-seen order
- `named_in` (`repos._core.override_joins`): A joined field ``name`` under the combined row's name for it: ``rename``'s, else its own
- class `JoinOverride` (`repos._core.override_joins`): The rows of ``file``'s ``table``, each joined onto the row it names
- class `ReadsFacts` (`repos._core.fact_groups`): What reads a fact's rows: a repository, which reads its build's facts
- class `FactGroups` (`repos._core.fact_groups`): The groups ``groups`` reads of ``fact``'s record (a map of lists of ``E``), as ``model`` rows tagged with their key under ``group``
- class `FactEntries` (`repos._core.fact_groups`): The entries ``entries`` reads of ``fact``'s record (a map of ``E`` by key, a reward's grant by its id), as ``model`` rows with the key under ``key``; an entry that does not fit is reported and left out

## Reading a section (which declaration fits: `docs/sections.md`)

- class `Fit` (`repos._core.section_kinds`): The declaration that reads a section: its shape's option on `Section` (a key of :data:`OPTION_OF`) and the model its rows become
- `shape_of` (`repos._core.section_kinds`): A section's raw shape in words: ``list[list[text]]``, ``map[number|text]``
- `fit_of` (`repos._core.section_kinds`): The kind that reads ``value``, its rows named ``row``; None where no kind fits
- class `Reads` (`repos._core.declared_sections`): What reads a declared section: a repository, with the build it reads
- class `PerKey` (`repos._core.declared_sections`): A value for each row of a section, by the row's key (a :class:`~idleonwikibot.repos._core.membership.Membership`)
- class `Joined` (`repos._core.declared_sections`): What a declared section joins onto each row: worked out once per read, from the repository reading it
- class `RowSection` (`repos._core.declared_sections`): A declared section of rows, as the default build reads it: its rows by position or key
- class `DeclaredSection` (`repos._core.declared_sections`): What every declared section holds: its model, the section's name and the entry the rows sit in
- class `PositionalSection` (`repos._core.declared_sections`): A declared section of rows by position, read once per repository: a kind says how in ``_rows``
- class `SectionRows` (`repos._core.declared_sections`): A section's rows by position, each read into ``M``; a row that does not fit is reported and left out
- class `KeyedSection` (`repos._core.declared_sections`): A map section's entries by key, each read into ``M``; an entry that does not fit is reported and left out
- class `GroupedSection` (`repos._core.declared_sections`): A section of groups of rows, each row read into ``M``: a row that does not fit is reported and left out, and its group stays
- class `Value` (`repos._core.declared_sections`): The whole section, or its entry, as one ``M``
- class `OptionalValue` (`repos._core.declared_sections`): As :class:`Value`, for a section or an entry a later patch added: ``None`` on a build without it
- class `Entries` (`repos._core.declared_sections`): Several entries of a ragged section, in the order named, each one ``M``: ``None`` on a build whose section stops short of one (the repository reports it in its own words)
- `rows_of` (`repos._core.declared_sections`): ``name``'s rows read into ``model``, as a declared :class:`SectionRows` reads them, for a helper several repositories share (each still lists the section it reads)
- `groups_of` (`repos._core.declared_sections`): ``name``'s groups of rows read into ``model``, as a declared :class:`GroupedSection` reads them, for a check outside the repositories
- `keyed_rows_of` (`repos._core.declared_sections`): A map section's entries read into ``model``, as a declared :class:`KeyedSection` reads them, for a repository that reads every section of a prefix (``ItemDefinitions1`` on)
- `value_of` (`repos._core.declared_sections`): ``name`` whole as ``model``, as a declared :class:`Value` reads it, for a repository that reads sections named in data rather than declared (each still lists the sections it reads)
- `entry_of` (`repos._core.declared_sections`): Entry ``entry`` of ``name`` as ``model``, as a declared :class:`OptionalValue` reads it: ``None`` where the section stops short of it
- `declared_sections` (`repos._core.declared_sections`): Every section ``owner`` declares, its ancestors' first: each name, and whether it is optional
- `declare_rows` (`repos._core.declared_sections`): Name ``section`` as one of ``owner``'s declared sections of rows, for the default build: a declaration that is not a game section (a fact's rows) joins the list this way
- `row_sections` (`repos._core.declared_sections`): ``owner``'s declared sections of rows, its bases' first
- class `PlainValues` (`models._core.plain_values`): A list of plain values the game ships as one entry; built with :meth:`of`
- class `Recorded` (`models._core.plain_values`): A list a coverage run records the reads of (`core/coverage/column_reads.py`): a plain-value model built from it is read through it, so a read of ``values[2]`` is a read of the game's column 2
- class `Texts` (`models._core.plain_values`): A list of text the game ships as one entry (``ClassNames``)
- class `Figures` (`models._core.plain_values`): A list of numbers the game ships as one entry, each whole or not as it ships (``DungMobs`` rows)
- class `TextRows` (`models._core.plain_values`): A list of rows of text the game ships as one entry (an anvil recipe's ingredient pairs)
- class `FigureRows` (`models._core.plain_values`): A list of rows of numbers the game ships as one entry, each whole or not as it ships (``CogMatrices`` offsets)
- class `ByKey` (`models._core.plain_values`): A map of plain values the game ships as one entry; built with :meth:`of`
- class `TextsByKey` (`models._core.plain_values`): A map of text the game ships as one entry (``CogMapKeys``: a letter to its label)
- class `Single` (`models._core.plain_values`): One plain value the game ships as a whole section (``get_platformName``: ``"HTML5"``)
- class `Record` (`models._core.plain_values`): A map of plain values of any kind the game ships as one entry (a code grant, an attack move)
- class `Entry` (`models._core.plain_values`): A map of plain values, and lists of them, the game ships as one entry (a monster's definition)
- class `Document` (`models._core.plain_values`): A map the game ships as one entry whose values nest (an item's definition), each value as it ships; a model of the layer below reads it
- class `GameTexts` (`models._core.plain_values`): A list of names the game ships as one entry, each read as :class:`~idleonwikibot.models._core.types.GameText` (``ClassNames``): ``str(name)`` is the spaced name, :func:`~idleonwikibot.models._core.types.shipped` the game's
- class `PlainRows` (`models._core.plain_values`): A list of rows the game ships as one entry whose values are text or numbers as they come (``SceneTransitions``: a map number and a scene name)
- class `GameTextsByKey` (`models._core.plain_values`): A map of the game's text shipped as one entry, each value read as :class:`~idleonwikibot.models._core.types.GameText` (``CogMapKeys``: a letter to its label, spaced)
- class `FiguresByKey` (`models._core.plain_values`): A map of numbers the game ships as one entry (``WorshipMapType``: a map to its totem)
- class `Wholes` (`models._core.plain_values`): A list of whole numbers the game ships as one entry, as numbers or their text (``AlchemyVialQTYreq``)
- class `Numbers` (`models._core.plain_values`): A list of numbers the game ships as one entry, as numbers or their text (``HolesInfo`` building order)
- class `Shipped` (`models._core.plain_values`): A section whole, any shape, as the game ships it: for a reader that walks sections named in data (the text-mark readouts)
- class `HoldsValues` (`models._core.plain_values`): A plain-value model: what it holds, as :attr:`values`
- `values_of` (`models._core.plain_values`): Each row's values, in the section's order (a declared section of plain values, read as lists)
- `values_by_position` (`models._core.plain_values`): Each row's values by its position in the section: an entry the game did not ship stays absent
- `number_of` (`models._core.plain_values`): ``value`` as a :data:`~idleonwikibot.models._core.types.Numeric` field reads it: the game's number, or its text
- `whole_of` (`models._core.plain_values`): ``value`` as a :data:`~idleonwikibot.models._core.types.Count` field reads it
- `flag_of` (`models._core.plain_values`): ``value`` as a :data:`~idleonwikibot.models._core.types.Flag` field reads it: ``0`` or ``1``, as a number or text
- `number_or_none` (`models._core.plain_values`): ``value`` as a ``Numeric | None`` field reads it: nothing stays nothing, anything else is :func:`number_of`
- `whole_or_none` (`models._core.plain_values`): ``value`` as a ``Count | None`` field reads it: nothing stays nothing, anything else is :func:`whole_of`
- `maybe_number_of` (`models._core.plain_values`): ``value`` as a :data:`~idleonwikibot.models._core.types.MaybeNumeric` field reads it: the game's blank words and nothing are nothing, anything else a number
- `numbers_of` (`models._core.plain_values`): Each of ``values`` as :func:`number_of` reads it
- `wholes_of` (`models._core.plain_values`): Each of ``values`` as :func:`whole_of` reads it
- class `Group` (`models._core.group`): A group of rows, as :class:`~idleonwikibot.repos._core.declared_sections.GroupedSection` reads it
- `group_row` (`models._core.group`): One ``model`` row of a grouping: ``value`` under ``by`` and its ``rows`` under ``into``, as the model types them
- `tagged_row` (`models._core.group`): ``entry``'s fields (nested records as their fields) with ``value`` under ``field`` (the group or key it was read under), as ``model``

## Overrides

- `folders_under` (`repos._core.overrides.loader`): Each stem's folder under ``root``: where its file (or, for a split stem, its directory) is
- `path_of` (`repos._core.overrides.loader`): Where the override file or directory with this stem lives
- `load` (`repos._core.overrides.loader`): Read one override file, or one directory of them as if it were a file

## Models, repositories and subjects

- class `RowWidthError` (`models._core.base`): A game row was not the width its model expects
- class `Model` (`models._core.base`): Base for every game data model
- class `AnyRepository` (`repos._core.base`): Builds models for one kind of game data: a repository of any model, as a mixed collection holds one
- class `Repository` (`repos._core.base`): A repository of ``T`` rows
- `classes_in` (`repos._core.registry`): Every subclass of ``base`` defined in a module under ``paths`` (the package ``prefix`` names), but those ``skipped`` (by the module name's end), in the order of the walk and of each module's names
- `all_repositories` (`repos._core.registry`): Every concrete repository, sorted by its export folder then name; the walk is recorded
- `walked_repositories` (`repos._core.registry`): :func:`all_repositories`, walked once and not recorded as a read
- `by_name` (`repos._core.registry`): Find a repository by class name
- `builds_rows` (`repos._core.registry`): Whether ``repository`` builds rows: by a build of its own, or by the default over its one declared row section
- `section_readers` (`repos._core.registry`): Each section's reading repositories, by class name, from what each declares or lists

## Wiki tables

- class `Subject` (`core.wiki.subject`): A wiki subject: its declared tables, published to ``Module:<name>/data.json``
- `discover` (`core.wiki.subject`): Every `Subject` subclass defined in a module under ``package``, by page title
- `defined_in` (`core.wiki.subject`): Every subclass of ``base`` defined in a module under ``package``, in the modules' order
- class `RowMethod` (`core.wiki.subject`): A subject's method that reads one field of a row
- class `Sample` (`core.wiki.sampled`): One step: the step as the page numbers it, then each rule's figure there
- class `Series` (`core.wiki.sampled`): One row's steps, keyed as the repositories' rows
- `page_rows` (`core.wiki.sampled`): The steps a page lists of a quantity the game sets no end to (``range(start, stop)``), with the page's reason: what it lists and why there
- class `Sampled` (`core.wiki.sampled`): Stepped rules run at every step of a range the page chose
- class `DataPage` (`core.wiki.data_page`): One page this project owns, and where it goes
- `layouts` (`core.wiki.module_layout`): Each table's layout: its declaration without the data, in the module's names
- `headings_from_data` (`core.wiki.module_layout`): The ids of a table's columns whose heading the subject computes from its rows: written into a first version as the build had it, to be read from the table's values instead
- `module_source` (`core.wiki.module_layout`): The text of ``Module:<Subject>``'s first version
- `module_doc` (`core.wiki.module_layout`): The text of ``Module:<Subject>/doc``, shown above the module's code: what the module is, and links to the help, the reference and the notes page
- `lua` (`core.wiki.module_layout`): A value as a Lua literal, a table on one line where it fits, else one entry a line

## Wiki reads and writes

- class `Wiki` (`core.wiki.client`): One wiki, and a session against it
- class `Write` (`core.wiki.sandbox_write`): One page to write
- `split_pairs` (`core.wiki.sandbox_write`): ``"<title>=<file>"`` pairs as a title -> file map
- `full_title` (`core.wiki.sandbox_write`): A title as a page of the sandbox ``prefix``, or a refusal
- `plan` (`core.wiki.sandbox_write`): Each page's text and whether it is new, read from the live wiki
- `save` (`core.wiki.sandbox_write`): Save one page, retry once on a database error, and read the revision back
- class `NotHandedOver` (`core.wiki.handover`): A file in the folder cannot be published as it stands
- `refusal` (`core.wiki.handover`): Why a page may not live in the folder, or None when it may
- `filename_for` (`core.wiki.handover`): The file a title is kept in: its characters Windows refuses made ``_``, a module as ``.lua``
- `save_local` (`core.wiki.handover`): Keep a handed-over page in the folder, with its manifest entry
- `strays` (`core.wiki.handover`): Every file in the folder that blocks a send, each with the reason
- class `HandedOverPage` (`core.wiki.handover`): One page written once, then somebody else's
- `read` (`core.wiki.handover`): Every page the folder holds, in title order
- `for_subject` (`core.wiki.handover`): The pages whose title mentions ``subject``, for setting one up at a time
- `kind_of` (`core.wiki.pacing`): ``write``, ``render`` or ``None`` (not paced) for an API action
- `gap` (`core.wiki.pacing`): The seconds a kind waits after the last call of its kind, from the environment where set
- `wait` (`core.wiki.pacing`): Wait until an ``action`` call may go to the wiki; returns the seconds waited
- `admit` (`core.wiki.pacing`): Let one API call go to the wiki: refused if it asks for something the wiki must never do, then paced

## Tests

- `real_corpus` (`tests.conftest`): The label of the build the real-corpus checks read, or "no build"
- `extracted` (`tests.conftest`): Look up one named build's sections, skipping where they are not here
- `newest` (`tests.conftest`): The newest build extracted here, in the archive's order, unnamed: what an invariant test reads, since what it checks holds on every build
- `newest_export` (`tests.conftest`): What `export` wrote for the newest extracted build, unnamed
- `cut` (`tests.conftest`): The build this module's values were cut from (`tests/cuts.py`): ``cut()``, or ``cut(nth)`` where the module holds several, 0 the oldest
- `cut_build` (`tests.conftest`): The build this module's values were cut from
- `cut_source` (`tests.conftest`): The cut build as a subject's `Source`
- class `MakesBuild` (`tests.conftest`): ``tmp_build``'s maker: each section's rows by its name, the build they make
- `tmp_build` (`tests.conftest`): Makes a throwaway build: ``tmp_build(Section=rows, ...)`` writes each section as JSON
- `pytest_addoption` (`tests.conftest`)
- `pytest_configure` (`tests.conftest`)
- `pytest_runtest_setup` (`tests.conftest`)
- `pytest_sessionfinish` (`tests.conftest`)
- `exported` (`tests.conftest`): One named build's exported output, or a skip where it was never written
- `pytest_terminal_summary` (`tests.conftest`): Name every build a test asked for and this checkout does not hold, and say outright when the real corpus was not one of the things checked
- `real_decipherer` (`tests.conftest`): The installed build, deciphered once and annotated against its own sections
- `fake_overrides` (`tests.conftest`): Build a stand-in ``overrides/`` tree under ``root``, folders and all
