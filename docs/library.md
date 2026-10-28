# Library

What the package already holds, by need. Search this before writing a helper: a copy of one fails the merge review and the tests that name the helper to use. Written by `python -m idleonwikibot library`; a test fails when it is out of date.

## Game text and plain text

- `despace` (`models._core.types`): Turn ``Quick_Ref_Access`` into ``Quick Ref Access``
- `writes_as_integer` (`models._core.types`): Whether this number should be *written out* as an integer
- `titlecase` (`models._core.types`): Title-case a short category name: ``ORE`` becomes ``Ore``
- class `GameText` (`models._core.types`): The game's text, in both the form it ships and the form it reads in
- `shipped` (`models._core.types`): The game's text as it ships, underscores and marks kept: a :class:`GameText`'s ``raw``
- `spaced` (`models._core.types`): The game's text with its underscores made spaces, and nothing else
- class `TwoForms` (`models._core.types`): Marks a field as carrying both forms of the game's text
- class `ItemId` (`models._core.types`): An item's id as the game writes it (``ArcBallOmega``)
- `snake` (`core.text`): ``GuildBonus`` as the module or table name the tree uses: ``guild_bonus``
- `file_stem` (`core.text`): ``assets/data/Ccards27.png`` -> ``Ccards27``: the file's name without folder or suffix

## Numbers and words on a page

- class `Template` (`core.wiki.numbers`): The three answers a field can have
- class `Choice` (`core.wiki.numbers`): One field's answer, and the evidence written down for it
- class `Unwritable` (`core.wiki.numbers`): A value the named template would refuse, so nothing is written
- `choices` (`core.wiki.numbers`): Every field's answer, keyed by repository and field name
- `chosen` (`core.wiki.numbers`): Which template one field's values go through
- `positional` (`core.wiki.numbers`): One published number as digits the templates can read
- `figure` (`core.wiki.numbers`): A number to ``digits`` significant figures, written positionally
- `whole_or_float` (`core.wiki.numbers`): A number as an int where it is whole, else as the float it is
- `wrapped` (`core.wiki.numbers`): One side of a changelog line, through the template its field takes
- `readable` (`core.wiki.numbers`): Whether two values come out of the template as one string
- `exact` (`core.wiki.numbers`): An exact figure in full, with separators: a price the reader pays
- `listed` (`core.wiki.words`): ``a``, ``a and b``, ``a, b and c``

## Places, worlds and names

- class `Place` (`repos._core.places`): A repository's system, its subsystem if it has one, and whether it is plumbing
- class `Area` (`repos._core.places`): One area of the taxonomy, as ``places.toml`` lists it
- class `Placed` (`repos._core.places`): A place resolved against the taxonomy
- class `PlaceError` (`repos._core.places`): A repository with no place, or a place the taxonomy does not list
- `areas` (`repos._core.places`): ``places.toml``'s areas, in order
- `area` (`repos._core.places`): One area by its name (``World 7``)
- `world_names` (`repos._core.places`): The worlds' names in order: ``Blunder Hills`` 
- `resolve` (`repos._core.places`): ``place`` against the taxonomy
- `place_of` (`repos._core.places`): A repository's resolved place
- `folder_of` (`repos._core.places`): A repository's export folder: ``World 6/Sneaking``
- `folder_by_name` (`repos._core.places`): The folder today's repository of that class name is filed under, if it exists
- `key_of` (`repos._core.places`): Today's export key of a repository, ``Folder/Name``: how a keyed export read through ``renamed.current_keyed`` holds it
- `faults` (`repos._core.places`): Every repository with no place or one not in the taxonomy, and every system no repository sits in
- `is_dungeon_copy` (`core.wiki.name_rules`): Whether the game marks ``detail`` as an item of the dungeons
- `dungeon_copies` (`core.wiki.name_rules`): ``item:<id>`` to ``<name> (Dungeon)``, for each dungeon copy one ordinary item shares its name with
- `typed_items` (`core.wiki.name_rules`): ``item:<id>`` to ``<name> (<type>)``, for each item of a type in :data:`TYPED` a monster's name matches
- `titles` (`core.wiki.name_rules`): ``namespace:id`` to the wiki's title, where it is not the game's name: the rules, then ``[wiki_names]``
- `slab_names` (`core.wiki.shared_names`): Each wiki name held by more than one item in the Slab, with those items' ids in Slab order
- `problems` (`core.wiki.shared_names`): One line per name two Slab items still share, naming the item that should take another
- `renamed` (`core.wiki.shared_names`): Each item the wiki titles otherwise (``Source.titles``), by its id, with the name the game gives it
- `misnamed` (`core.wiki.shared_names`): Where a JSON page names a renamed item by the game's name, beside the item's id

## Pictures and files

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
- class `MissingIndex` (`core.wiki.picture_index`): A build has no picture index yet
- class `Rule` (`core.wiki.picture_index`): How one repository's rows are pictured (``row_pictures.toml``)
- `rules` (`core.wiki.picture_index`): Each repository's rule, by class name
- `loose` (`core.wiki.picture_index`): A file name with case and everything but letters and digits dropped
- class `WikiFiles` (`core.wiki.picture_index`): The files the wiki holds: each SHA-1 to the files holding those bytes, and file redirects
- `game_hashes` (`core.wiki.picture_index`): Each internal asset path the images export wrote, to its file's SHA-1
- class `Built` (`core.wiki.picture_index`): The index of one build: each repository's rows, and what the build contradicted
- `build` (`core.wiki.picture_index`): The index of every row
- class `RowPicture` (`core.wiki.picture_index`): A row's picture: a file the wiki holds, or an item drawn by ``{{ItemDisplay}}``
- class `PictureIndex` (`core.wiki.picture_index`): A build's index, as ``wiki-pictures`` wrote it
- `write` (`core.wiki.picture_index`): Write a build's index beside its export
- `wiki_hashes` (`core.wiki.asset_files`): Every wiki file's SHA-1, to the first file name holding it
- `game_hashes` (`core.wiki.asset_files`): Each internal asset path the images export wrote, to its file's SHA-1
- `render` (`core.wiki.asset_files`)
- `asset_file` (`core.wiki.asset_files`): The wiki file holding the game's picture ``asset`` (an internal path), or None
- `missing` (`core.wiki.asset_files`): The assets no wiki file holds yet, for an upload
- `main` (`core.wiki.asset_files`)

## Parse-tree nodes and code literals

- `text` (`core.extract.nodes`): The source text a node spans, undecodable bytes replaced
- `own_text` (`core.extract.nodes`): A node's own text, empty where the node carries none
- `field` (`core.extract.nodes`): The named child, or a refusal saying which node lacks it
- `operator` (`core.extract.nodes`): The type of a node's operator, empty where it has none
- `call_arguments` (`core.extract.nodes`): The argument expressions of a call or a ``new``, comments left out
- `unwrapped` (`core.extract.nodes`): The node inside any parentheses around it
- `walk` (`core.extract.nodes`): The node, then every node under it, each parent before its children in order
- `every_node` (`core.extract.nodes`): The node and every node under it, for a search that needs each once and no order
- `conjoined` (`core.extract.nodes`): The tests an ``&&`` chain joins, each on its own and out of its parentheses
- `text_of` (`core.extract.code_literals`): The source text a node spans
- `tokens` (`core.extract.code_literals`): The text of each leaf under ``node``, in the code's order: what a test on how a node is written reads, in place of a pattern over its text
- `holds_token` (`core.extract.code_literals`): Whether a leaf under ``node`` holds ``part`` in its text: a name or a string it is written with
- `written` (`core.extract.code_literals`): Whether ``node`` is written with each run of leaves, in order, anything between them: ``Math.min(2, 
- `find_written` (`core.extract.code_literals`): Every node of ``kinds`` under ``root`` written with ``runs`` (see :func:`written`), in the code's order
- `literal` (`core.extract.code_literals`): A string or number literal's value
- `query` (`core.extract.code_literals`): Every capture of a tree-sitter query under ``root``, by capture name
- `matches` (`core.extract.code_literals`): Every match of a tree-sitter query under ``root``, one capture each
- `matched_quietly` (`core.extract.code_literals`): :func:`matches` without logging what it found, for a helper whose matches are not values a fact reads (a table of definitions, of aliases)
- `strings_equal_to` (`core.extract.code_literals`): Every string literal under ``root`` whose text is exactly ``value``
- `branch_value` (`core.extract.code_literals`): The expression a dispatch function returns for ``key``
- `function_body` (`core.extract.code_literals`): The body of ``_customBlock_<block> = function (...) {...}``; the longest if several
- `threshold_chain` (`core.extract.code_literals`): ``5>P?"A":15>P?"B":"C"`` as the value below each threshold, in order
- `behaviour_prototypes` (`core.extract.code_literals`): Every behaviour class's methods, by the class's name
- `behaviour_prototype` (`core.extract.code_literals`): The object literal holding one behaviour class's methods
- `enclosing_behaviour` (`core.extract.code_literals`): The behaviour class whose prototype holds ``node``
- `place_of` (`core.extract.code_literals`): ``<behaviour>.<method>`` holding ``node``
- `account_slot` (`core.extract.code_literals`): ``n`` where ``node`` is ``getGameAttribute("OptionsListAccount")[n]``
- `raised_by` (`core.extract.code_literals`): ``k`` where ``value`` is the slot plus a literal ``k``, rounded or not
- `pushed_lists` (`core.extract.code_literals`): ``this._GenINFO[n].push(literal)``, per ``n``, in the order pushed
- class `DrawEvaluator` (`core.extract.code_literals`): Runs one of the game's drawing expressions over lists already read
- `run_drawing` (`core.extract.code_literals`): The value a drawing expression produces, or :class:`FactNotFound`

## Fact shapes

- class `Literal` (`facts.shapes.anchors`): A string literal in the code, by its value
- class `Name` (`facts.shapes.anchors`): A name the compiler keeps: a block (``_customBlock_X``), a property
- class `Prefix` (`facts.shapes.anchors`): A string literal in the code that starts with ``value``: a text whose end the game rewords from build to build
- class `Screen` (`facts.shapes.anchors`): A behaviour, by what its code names: every behaviour class whose methods hold each of ``holds``
- `screen_prototypes` (`facts.shapes.anchors`): Each behaviour prototype ``screen`` names, in the code's order
- `screens` (`facts.shapes.anchors`): The canonical tree of each behaviour prototype ``screen`` names
- `one_screen` (`facts.shapes.anchors`): The one behaviour prototype ``screen`` names
- `anchors_in` (`facts.shapes.anchors`): Every anchor a reader names, however deeply its shapes nest it
- `occurrences` (`facts.shapes.anchors`): Every node under ``within`` that is ``anchor``, in the code's order
- `scope_of` (`facts.shapes.anchors`): The innermost function holding ``node`` -- for a method's name, the method -- or ``within`` where that is smaller or there is none
- `around` (`facts.shapes.anchors`): The largest expression holding ``node`` -- ``node`` itself at least -- no longer than ``limit`` bytes, without leaving the statement or function it is in
- `scopes` (`facts.shapes.anchors`): The canonical tree of each scope ``anchor`` has under ``within``, each once, a scope inside another read as part of it
- `canonical_of` (`facts.shapes.anchors`): ``node``'s canonical tree, built once per facts pass
- `read_wanted` (`facts.shapes.anchors`): The holes of a ``(pattern, holes)`` pair read on ``node``'s canonical tree, or None
- `keyed_chain_around` (`facts.shapes.branches`): The first link of the keyed chain holding the code at ``start..end``
- class `Value` (`facts.shapes.branches`): A number or a string the code writes, a whole number as an ``int``: a keyed chain's arm, which is a value or is refused
- class `Branches` (`facts.shapes.branches`): What a ``PerBranch`` read: the terms tested, each key's reading in the code's order, and the reading for any other key (None for a dispatch)
- class `PerBranch` (`facts.shapes.branches`): A reading per branch, as one record
- class `Keyed` (`facts.shapes.branches`): A keyed chain of values, ``{"reads", "keys", "otherwise"}``: a :class:`PerBranch` whose arms are literals
- class `Step` (`facts.shapes.chain`): One band of a chain: the value below ``below``; None is the last band
- class `ChainRead` (`facts.shapes.chain`): What running a chain gave
- class `Chain` (`facts.shapes.chain`): A threshold chain, run over its input
- `find_chain` (`facts.shapes.chain`): The chain a reader with this ``anchor`` and ``holds`` reads, in the scopes under ``node``
- `chain_holding` (`facts.shapes.chain`): The one chain in ``trees`` around the literal ``value``: a string, or a number (``1e-8``, a chain's first threshold)
- `chain_around` (`facts.shapes.chain`): The outermost ternary of the chain holding the code at ``start..end``
- `run_chain` (`facts.shapes.chain`): Run ``chain`` at every number it compares its input against
- `limit_nodes` (`facts.shapes.chain`): The numbers the chain's input is compared against, as the code writes them, in the order written
- class `Behaviour` (`facts.shapes.collect`): Group by the behaviour class a match sits in, named without ``prefix``; a match in no class of that prefix is no entry
- class `Method` (`facts.shapes.collect`): Group by the ``<behaviour>.<method>`` holding a match, or the block's name where no behaviour does (:func:`core.extract.code_literals.place_of`)
- class `Entry` (`facts.shapes.collect`): One match: where it is, what its holes read, and the group it is in
- class `Collect` (`facts.shapes.collect`): A pattern read everywhere the anchor's scopes reach, as one record
- `guarded_by` (`facts.shapes.collect`): Every test the code passes to reach ``node`` (:func:`core.extract.guards.guards`, those it passes as written, not negated), and the condition of each loop holding it, innermost first
- class `Kinds` (`facts.shapes.collect`): Several collections' entries as one list in the code's order: ``{into: [{"kind": name, field: value, ...}]}``, each kind's fields in the order it names them
- class `Called` (`facts.shapes.composite`): A call of a dispatch block with a key and a number, ``Block("key", n)`` with any further arguments ``0``: ``{"block", "bonus", "number"}``
- class `Terms` (`facts.shapes.composite`): A sum read term by term, in the code's order: ``{"base", "terms"}``, the base the sum of its number terms (None where there is none), each other term the holes of the first of ``kinds`` -- ``(pattern, holes)`` -- it matches, with ``"kind"`` its place in ``kinds``; a pattern that is one hole (``"$call"``) takes the whole term
- class `Strings` (`facts.shapes.composite`): An array of string literals, read as their values in order
- class `OneOf` (`facts.shapes.composite`): Code that is one of several kinds, read as the first kind -- ``(name, pattern, holes)`` -- whose pattern matches it and whose holes read: ``{"kind": name, **holes}``, the name under ``key``
- class `Within` (`facts.shapes.composite`): The holes of the first code inside this code, in the code's order, that matches ``pattern`` and whose holes read
- class `Is` (`facts.shapes.composite`): Whether the code matches ``pattern``: a form told apart from the others one collection reads (``pow($_, $_)``)
- class `MemberOf` (`facts.shapes.composite`): A member of one object, read as the member's name: ``DNSM.h.AlchBubbles.h.W8`` with ``of="DNSM.h.AlchBubbles.h"`` reads ``"W8"``
- class `Arms` (`facts.shapes.composite`): A run of arms, each testing ``tested == n`` (or several such joined by ``||``) with ``&&`` or ``? :``, read as ``{str(n): [each literal the arm assigns to ``sets``, in order]}``
- class `Bands` (`facts.shapes.composite`): A conditional chain on one value, ``limit > of ? a : limit2 > of ? b : c``, read as ``[{"below": limit, **arm}, ..., {"below": None, **last}]``, each arm read by ``arm`` (a hole reading a mapping, :class:`OneOf` or :class:`Within`)
- class `Steps` (`facts.shapes.composite`): A conditional chain read arm by arm: each test by ``test`` and each arm by ``then`` (``(pattern, holes)``), as rows under ``into``; the last arm, by ``final`` (``then`` where None), under ``last``: its one hole's value, or its holes where it has several
- `dispatch_key` (`facts.shapes.dispatch`): The rule key ``node`` is under (``if ("Max" == e)``, ``0 == e ? ...``: a test of the block's first parameter), and the values of its other parameters a conditional or ``if`` on the way sends elsewhere (``2 == t ? a : node``)
- class `Drawn` (`facts.shapes.drawn`): A drawing expression, the variable it is run over, and its behaviour
- class `Drawing` (`facts.shapes.drawn`): The drawing around this hole, which is the variable it is run over
- `dollar` (`facts.shapes.fills`): ``{"dollar": {key: value}}``: the record of a screen that fills ``$``
- class `Start` (`facts.shapes.fills`): One match of the start: its subjects, and the code that follows it
- class `Fills` (`facts.shapes.fills`): A screen's fills, read after its start
- class `Coefficient` (`facts.shapes.gathered`): A product's number: the product of its number terms, or ``none`` where it has none (``5 * x`` reads 5; ``x * y`` reads 1)
- class `Keys` (`facts.shapes.gathered`): Every member of one object the code reads or writes, by name -- ``of.Name`` or ``of["57a"]`` -- each once, in the code's order
- class `Thresholds` (`facts.shapes.gathered`): A chain of conditionals each testing ``limit > of``, read as its limits in order: ``0.002 > Roll ? a : 0.01 > Roll ? b : c`` reads ``[0.002, 0.01]``
- class `Ranges` (`facts.shapes.gathered`): A test that a value is in one of several ranges, ``lo <= i && i <= hi || ...``, read as every whole number of every range, in order
- class `Values` (`facts.shapes.gathered`): A conditional chain's values, each arm's then the last, read as numbers (a number or a text of one); with ``last_first``, from the last arm back: a chain that tests the highest tier first, read lowest first
- class `HoleRefused` (`facts.shapes.holes`): The code in a hole is not what the hole's type allows
- class `HoleType` (`facts.shapes.holes`): Reads the code in one hole, or refuses it
- `number_of` (`facts.shapes.holes`): A number literal's value
- class `Int` (`facts.shapes.holes`): A whole number, from ``low`` to ``high`` where the game's code fixes them, both included; a bound left None is no bound
- class `Ordinal` (`facts.shapes.holes`): A whole number the code counts from 0, read as counted from 1: the first tier, rank or row is 1
- class `Number` (`facts.shapes.holes`): Any number, read as a float, from ``low`` to ``high`` where the game's code fixes them, both included; a bound left None is no bound
- class `Chance` (`facts.shapes.holes`): A probability strictly between 0 and 1
- class `Text` (`facts.shapes.holes`): A string literal, read as its value
- class `Words` (`facts.shapes.holes`): A string literal split on ``separator``: the game's packed lists, ``"PEARL_VALUE CLAM_COMRADES ...".split(" ")``
- class `Named` (`facts.shapes.holes`): A name: an identifier, a game attribute or a called block's name
- class `Code` (`facts.shapes.holes`): Any code, read as its canonical text
- class `Raw` (`facts.shapes.holes`): Any code, read as the bundle writes it: a rule stored to be run (:mod:`core.logic.run_rule`) keeps the bundle's own text, which the patch report compares build to build
- class `Calls` (`facts.shapes.holes`): Every call of ``block`` keyed ``key`` in the code, read as the numbers they pass after the key, in the code's order: a sum of upgrades the game writes one call per upgrade (``UpgradeQTY 4 + UpgradeQTY 5 + ...``)
- class `Opening` (`facts.shapes.holes`): A text the code writes as a string, or as a string with more joined on: ``[the string, whether more follows]``
- class `Cases` (`facts.shapes.holes`): The whole numbers one term is tested against: ``G == 4 || G == 18 || G == 26`` reads ``[4, 18, 26]``, in the code's order (``||`` keeps it); a single ``G == 4`` reads ``[4]``
- class `Members` (`facts.shapes.holes`): A run of assignments to members of one object, read as the members' names in order: ``(StarSignsUnlocked.h.The_Buff_Guy = 1, ...)`` with ``of="StarSignsUnlocked.h"`` reads ``["The_Buff_Guy", ...]``
- class `FirstSentence` (`facts.shapes.holes`): The first text the code assigns to ``target`` that is a sentence -- at least ``least`` characters, with a lower-case letter -- in the code's order; None where it assigns none
- class `InBlock` (`facts.shapes.join`): A part read on the body of ``_customBlock_<block>``, found from the whole bundle the fact is pointed at
- class `InBranch` (`facts.shapes.join`): A part read on the branch ``key`` of ``_customBlock_<block>``: the expression it returns, or its statements where it runs more than a return
- class `Join` (`facts.shapes.join`): Named parts, each read on the fact's node, as one record
- class `Present` (`facts.shapes.join`): ``read``'s record where ``gate`` finds the code at all, else None: a screen a build may not have, read whole where it does
- class `Either` (`facts.shapes.join`): ``first``'s record, or where it refuses, ``second``'s: one value a build writes one way or, before a patch, another
- class `Read` (`facts.shapes.join`): The node the part is pointed at, read whole by ``hole``: a branch's expression that is one value
- `keyed_arms` (`facts.shapes.keyed`): The terms a chain tests, each arm as ``(its keys, the code it gives)``, and the code given for any other key
- `keyed_branches` (`facts.shapes.keyed`): :func:`keyed_arms` for any chain of keyed tests: ``k == 0 ? A : ...``, ``if (k == 0) A; else if ...``, a last ``k == 9 && (...)``, and a block of ``if (k == 0) return A;`` statements whose last statement continues it
- `is_keyed_test` (`facts.shapes.keyed`): Whether ``test`` is a key test: terms against whole numbers
- `read_keyed` (`facts.shapes.keyed`): The terms a chain tests, the value by key, and the value for any other
- `number_of` (`facts.shapes.links`): A number the code writes, a negative one included; None for anything else
- `read_on` (`facts.shapes.links`): The holes of the pattern ``wanted`` matched on ``node`` itself, or None where it does not match or a hole does not read
- `tests_of` (`facts.shapes.links`): The parts of an ``||``; the test itself where there is none
- `subject_of` (`facts.shapes.links`): What a test of ``subject == n`` compares, in its first part
- `listed_by` (`facts.shapes.links`): The numbers ``subject == n || ...`` tests, in the code's order; None for another test
- `keyed_links` (`facts.shapes.links`): The links ``subject == n || 
- `merged` (`facts.shapes.links`): The numbers each kind is given for, every link of a kind merged: by kind, or in the order the code first gives each kind
- `kind_rule` (`facts.shapes.links`): A rule giving a kind by a number: ``listed`` numbers per kind, then each of ``ranges`` (``n >= start ? min(floor(n / per) % modulo, most)``), then the number ``otherwise``; None where the chain is another shape
- `climb` (`facts.shapes.links`): The outermost node above ``node`` reached through parents of the types ``through``: the expression an anchor sits in, without canonicalising the function around it
- class `KindRule` (`facts.shapes.links`): A hole: :func:`kind_rule` of its code, which must list numbers per kind and give ranges
- class `Listed` (`facts.shapes.links`): A hole: the links ``subject == n || 
- class `HoleOffer` (`facts.shapes.offer`): One literal of the selection, and what it would be as a hole
- class `Offer` (`facts.shapes.offer`): One shape that could read the selection, and what it reads now
- `snake` (`facts.shapes.offer`): ``"Grid_Bonus"`` as ``grid_bonus``: the name a string suggests
- `hole_offers` (`facts.shapes.offer`): Every literal of the selected pieces, numbers holed by default, names suggested and distinct across the pieces
- `anchors_for` (`facts.shapes.offer`): String literals to anchor on, rarest in the bundle first
- `pieces_offer` (`facts.shapes.offer`): The selected pieces, their chosen literals holes, read on this build as the declaration would read them: from the anchor across the whole bundle
- `chain_offer` (`facts.shapes.offer`): The threshold chain the selection is or sits in, run; None where there is none
- `fills_offer` (`facts.shapes.offer`): The fills of a screen's text, where the selection tests a term and fills ``$`` in the text a statement before it drew; None where it does not
- class `Where` (`facts.shapes.offer`): Where the clicked body is: the bundle's root, the body's own syntax node, and, for a rule, its block and key
- `offers` (`facts.shapes.offer`): Every shape offered for the selected pieces, the pieces first; a chain is offered for the last piece selected
- `body_tree` (`facts.shapes.offer`): The canonical tree of a body, as its shapes will see it
- class `PatternError` (`facts.shapes.pattern`): A pattern that cannot be parsed, or is not a pattern of one thing
- `pattern` (`facts.shapes.pattern`): ``source`` as a canonical tree with holes
- `is_hole` (`facts.shapes.pattern`)
- `hole_name` (`facts.shapes.pattern`): A hole's name: ``$name``'s, or a named run's (``$$$name``)
- `holes_in` (`facts.shapes.pattern`): The named holes of ``node``, in order, each once
- `matches` (`facts.shapes.pattern`): Every distinct way ``p`` matches ``t`` at ``t`` itself
- `lone_term` (`facts.shapes.pattern`): The one term of a sum or product written ``term + $$$``: with no other terms, the code is that term alone
- class `Near` (`facts.shapes.pattern`): The candidate that came closest to a pattern, and how it differs
- `nearest` (`facts.shapes.pattern`): The node in ``scopes`` that matches the most of ``p``, or None where no node is even of ``p``'s kind
- class `Found` (`facts.shapes.pieces`): One piece's match: where it is and what its holes read
- class `PieceRefused` (`facts.shapes.pieces`): A piece that matches nowhere, with the candidate that came closest
- class `Each` (`facts.shapes.pieces`): A piece matched ``least`` times or more: each hole is the list of its values
- class `Same` (`facts.shapes.pieces`): A piece matched one or more times, every match reading the same values
- `piece_pattern` (`facts.shapes.pieces`)
- class `Pieces` (`facts.shapes.pieces`): Patterns read near an anchor, as one record
- `scopes_of` (`facts.shapes.pieces`): The scopes of one anchor, or of several together, each once; of a :class:`~facts.shapes.anchors.Screen`, each behaviour it names
- `read_piece` (`facts.shapes.pieces`): The one match of ``piece`` in ``trees``; for :class:`Each`, every match
- `candidates` (`facts.shapes.pieces`): Every match of ``p`` whose holes read, and why each other match did not
- `read_holes` (`facts.shapes.pieces`): Each hole's value from the code it matched; a hole that reads the code as written (:class:`~facts.shapes.holes.Raw`, :class:`~facts.shapes.written.Formula`) is given the bundle, and one that reads the code around it (:class:`~facts.shapes.scratch.Pushes`) the bundle's tree
- class `Columns` (`facts.shapes.record`): A table's rows from list holes of one length: ``{column: hole}``
- class `Rows` (`facts.shapes.record`): One ``Each`` piece's holes, and how the record holds its matches
- `assembled` (`facts.shapes.record`): The record from ``values``, as the module docstring lays it out
- `used_slot` (`facts.shapes.rolls`): The code of the slot ``item`` is tested against, read from ``slot_from``
- class `ItemRoll` (`facts.shapes.rolls`): What using ``item`` draws: ``{key: item, "outcomes": [leaf, ...]}``
- class `UsedRolls` (`facts.shapes.rolls`): Every item the behaviour uses in place with a draw, in the code's order: ``{"items": [{"item", "outcomes"}]}``, read in the roll reader's item-use mode
- class `LoopedRolls` (`facts.shapes.rolls`): Every item starting with ``prefix`` the behaviour opens in a loop, by id: ``{into: [{key, "passes", "outcomes"}]}``, ``passes`` the loop's count and ``outcomes`` one pass's draws
- `function_rule` (`facts.shapes.rules`): ``{"inputs", "statements", "expression"}`` for a function that returns one value
- `sub_expression` (`facts.shapes.rules`): The one ``kind`` of expression under ``root`` written with ``runs`` of leaves (see :func:`core.extract.code_literals.written`), the first starting it unless not ``anchored`` -- the runs name the term by what it reads
- class `Parameters` (`facts.shapes.rules`): A reader: ``{into: [...]}``, the parameters of the function the fact is pointed at (a ``Block``), past its first ``skip``: a dispatch's inputs after its key
- class `BranchRule` (`facts.shapes.rules`): The branch ``key`` of ``_customBlock_<block>``
- class `FunctionRule` (`facts.shapes.rules`): The whole function ``_customBlock_<block>``, returning one value
- class `ExpressionRule` (`facts.shapes.rules`): One expression written with ``runs`` (:func:`sub_expression`), searched in the behaviour ``within`` names, or the node the fact is pointed at
- `enclosing` (`facts.shapes.rules`): The expression a rule's site sits in: out through operators, brackets and value wrappers, up to a comma sequence, an assignment or another call; with ``sequence``, out through the comma sequence too
- class `SiteRule` (`facts.shapes.rules`): The expression around the one match of ``wanted`` in the scopes of ``anchor`` (:func:`enclosing`); with ``sequence``, the comma sequence the match is a step of
- class `GuardedRule` (`facts.shapes.rules`): The code a guard runs: the right side of the one ``guard && code`` in the behaviour ``within`` names whose guard is written with ``guard`` and whose code with ``code`` (:func:`core.extract.code_literals.written`)
- class `ArgumentRule` (`facts.shapes.rules`): One argument of the one call a test written with ``runs`` makes (``1 == randomInt(low, high)``): rules that are one draw's arguments
- class `RuleSet` (`facts.shapes.rules`): A fact's rules by name: ``{"block": block, "rules": {name: rule}}``
- class `BranchOf` (`facts.shapes.run`): The branch ``key`` of the dispatch function the fact is pointed at
- class `Count` (`facts.shapes.run`): The inputs ``0`` to ``n - 1``, ``n`` the whole number a branch returns
- class `Outcome` (`facts.shapes.run`): One run: the inputs it was given, in order, and the value it gave
- class `Run` (`facts.shapes.run`): Code run once per combination of its inputs, as one record
- `scene_nodes` (`facts.shapes.scenes`): Each scene behaviour's body, by its scene id
- `acts_in_order` (`facts.shapes.scenes`): Every call and assignment under ``node``, in the order :func:`~idleonwikibot.core.extract.nodes.walk` meets them (an enclosing one first), found by a query and kept for the pass
- `property_of` (`facts.shapes.scenes`): The property a member expression names, or ``""``
- `called` (`facts.shapes.scenes`): A call's method name and its arguments, or ``("", [])`` for anything else
- class `SceneWords` (`facts.shapes.scenes`): ``{"scenes": {scene: [word, ...]}}``: per scene, the words its acts name by the first of ``named`` (``(kind, name)``, ``kind`` ``assign`` or ``call``) that reads each act, in order, each once
- class `ScenePortals` (`facts.shapes.scenes`): ``{"scenes": {scene: {"exits", "portals"}}}``, every scene listing one; a portal is an actor of type ``portal_type``
- class `MapDrops` (`facts.shapes.scenes`): ``{"drops": {map: [monster, ...]}}``, as the module says
- class `Pushed` (`facts.shapes.scratch`): The value the behaviour pushed at the index this hole holds
- class `Pushes` (`facts.shapes.scratch`): The literals pushed to one list from this push on: the hole is the first push's value, ``first``, and the pushes to the same list that follow it (:func:`core.extract.pushed.pushes_from`)
- `resolved` (`facts.shapes.scratch`): One match's values, each :class:`Pushed` hole read as its push (each of a list, at its own span), and its index kept where the hole names one
- class `Spent` (`facts.shapes.spent`): ``read``'s record, and ``spends``: for each ``key`` its ``rows`` name, the targets the counter ``_customBlock_<via>``'s branch for it adds to is spent on, in the code's order
- class `Callers` (`facts.shapes.spent`): ``{into: [place, ...]}``: each ``<behaviour>.<method>`` or block calling ``_customBlock_<block>``, sorted; its definition is not a call
- class `Mark` (`facts.shapes.trace`): A span of the bundle and what it was read as
- class `Function` (`facts.shapes.trace`): A function holding marks, as the picker lists it
- class `Trace` (`facts.shapes.trace`): One fact on one build
- `trace` (`facts.shapes.trace`): ``fact`` read on the build ``tree``
- class `Variants` (`facts.shapes.variants`): The record of the first of ``shapes`` that reads, newest first
- class `SaveRefused` (`facts.shapes.writer`): What a save would write is not writable: a bad name, a file in the way
- class `Capture` (`facts.shapes.writer`): Everything a save writes from
- `paths_for` (`facts.shapes.writer`): Where the declaration and the test go, under the checkout ``root``
- `write` (`facts.shapes.writer`): Write the declaration and the test
- `declaration_source` (`facts.shapes.writer`): The module that declares the fact
- `written_test` (`facts.shapes.writer`): The test: the matched code, read, against the values captured from it
- class `Formula` (`facts.shapes.written`): Arithmetic, written as the bundle orders it: ``(5000 + 800 * L) * pow(1.25, L)``
- class `Spliced` (`facts.shapes.written`): Code as the bundle writes it, spacing and all, with parts rewritten: each code matching a pattern of ``names`` is written as its name; each call of a block in ``calls`` by its template, ``{0}`` its first argument as written; ``Math.max`` is ``max``; a number in exponent form is written out (``5e3`` is ``5000``)
- class `Loop` (`facts.shapes.written`): The ``for`` loop whose body this hole is, written as a statement a rule runs: ``for(<counter's start>;<test>;<step>){<body>}``, the initializer cut to the assignment that starts its counter (the minifier folds earlier statements into it)
- `facts.shapes.one`: a shape one fact uses, by that fact's name; not shared

## Rules and formulas

- class `RuleRefused` (`core.logic.run_rule`): A rule read a term nobody bound, or a construct the evaluator cannot run
- `refused_problem` (`core.logic.run_rule`): The problem line for a rule refused while ``repository`` built ``what`` (``row 6``, ``statue 3``)
- class `ReadsSave` (`core.logic.run_rule`): A refusal its repository means: the value is the player's own state
- class `PlayerState` (`core.logic.run_rule`): A term bound as the player's own state: reading or calling it raises :class:`ReadsSave`
- `player_state` (`core.logic.run_rule`): ``terms`` bound as the player's own ``what``: a row reading one answers that it reads the save
- `player_states` (`core.logic.run_rule`): Each term or block branch bound as the player's own state it names: ``{"FuelCap": "the station's fuel cap"}``
- `term_name` (`core.logic.run_rule`): The minifier-proof name of the term ``node`` reads, or None
- class `RuleRunner` (`core.logic.run_rule`): The data evaluator, with every term looked up in the caller's bindings
- `parsed_expression` (`core.logic.run_rule`): A rule's return expression as a syntax node, with the tree that owns it
- `parsed_statements` (`core.logic.run_rule`): A rule's statements as one block node, with the tree that owns it
- `exact_levels` (`core.logic.run_rule`): Every whole number ``expression`` tests the term ``level`` equal to
- `run_rule` (`core.logic.run_rule`): What ``expression`` returns, with its inputs and terms bound

## Declared repositories

- class `Rows` (`repos._core.declared`): What a declared repository reads of its source: each row by its key, and the sections it reads
- class `Priced` (`repos._core.declared`): A rule priced on each row of ``over``; ``args`` only where its arguments pick no section row
- class `Stepped` (`repos._core.declared`): A rule run with one save slot at a step; how far is the page's (``Sampled``)
- class `PricedRepo` (`repos._core.declared`): A rule priced on each row of another repository (:class:`Priced`)
- class `SteppedRepo` (`repos._core.declared`): A rule at each step of a save slot, on each row of another repository (:class:`Stepped`)

## Overrides

- `path_of` (`repos._core.overrides.loader`): Where the override file or directory with this stem lives
- `load` (`repos._core.overrides.loader`): Read one override file, or one directory of them as if it were a file

## Models, repositories and subjects

- class `RowWidthError` (`models._core.base`): A game row was not the width its model expects
- class `Model` (`models._core.base`): Base for every game data model
- class `Repository` (`repos._core.base`): Builds models for one kind of game data
- `all_repositories` (`repos._core.registry`): Every concrete repository, sorted by its export folder then name
- `by_name` (`repos._core.registry`): Find a repository by class name
- `scaling` (`subjects._core.shared`): One scaling as three fields, or three blanks where there is none
- `name_key` (`subjects._core.shared`): A talent's name in a form a Cargo query can carry
- `says` (`subjects._core.shared`): One description split into what it does and what the game reads out
- `price` (`subjects._core.shared`): A price as a string a page formats exactly
- `multiplier` (`subjects._core.shared`): A multiplier as the game's ``NotateNumber(..., "MultiplierInfo")`` writes it
- `geometric` (`subjects._core.shared`): ``first * ratio**level`` summed over levels 0 to ``count - 1``
- `item_field` (`subjects._core.shared`): One field of an item's row, or nothing where it holds nothing
- `without_phrases` (`subjects._core.shared`): The game's text with each phrase cut from where it starts to the end of its ``@``-separated line, and a line left empty dropped
- `chance_text` (`subjects._core.shared`): A chance as a table draws it: ``{{Chancedisplay}}`` of its figure, a dash for none
- `index_number` (`subjects._core.shared`): A row's number, as its picture is named: its index
- `monster_name` (`subjects._core.shared`): A monster's name with its words spaced, or its key where the repository has none
- `cost_item` (`subjects._core.shared`): The item an upgrade costs, named ``<prefix><cost type>``: its id and the game's name for it
- `tournament_shop_update` (`subjects._core.shared`): How often the Tournament shop's readings are taken and the newest one (:mod:`core.wiki.schedule`)

## Wiki tables

- class `FactMissing` (`core.wiki.subject`): A page cannot be built because a code fact (or a rule) it needs is missing from the build
- `needs` (`core.wiki.subject`): ``value``, or ``FactMissing`` naming ``what`` when the build holds none (None or an empty list)
- class `Subject` (`core.wiki.subject`): A wiki subject: its declared tables, published to ``Module:<name>/data.json``
- `discover` (`core.wiki.subject`): Every `Subject` subclass defined in a module under ``package``, by page title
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
- `tmp_build` (`tests.conftest`): Makes a throwaway build: ``tmp_build(Section=rows, ...)`` writes each section as JSON
- `pytest_addoption` (`tests.conftest`)
- `pytest_configure` (`tests.conftest`)
- `pytest_runtest_setup` (`tests.conftest`)
- `pytest_sessionfinish` (`tests.conftest`)
- `exported` (`tests.conftest`): One named build's exported output, or a skip where it was never written
- `pytest_terminal_summary` (`tests.conftest`): Name every build a test asked for and this checkout does not hold, and say outright when the real corpus was not one of the things checked
- `real_decipherer` (`tests.conftest`): The installed build, deciphered once and annotated against its own sections
- `fake_overrides` (`tests.conftest`): Build a stand-in ``overrides/`` tree under ``root``, folders and all
