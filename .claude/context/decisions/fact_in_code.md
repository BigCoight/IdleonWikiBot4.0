# Showing a fact on the code it reads

Decided with the maintainer, 2026-10-07, on real input (`tiny_cog_roll` on
1.22, 1.10 and 1.20a; `anvil_point_costs` on 1.22).

- **Pieces are outlined and numbered; holes are filled and labelled
  `name = value`.** **Why:** a piece can lie inside another (on 1.22 piece 1
  is inside piece 2); a fill would hide the inner one.
- **A threshold chain: each threshold literal is labelled `below N -> value`,
  and the chain is outlined with what it gives from the last threshold up.**
  **Why:** a band's value is an arm's result, not always one node; marking
  only some arms looks like a hole in the match.
- **A refusing build: the nearest candidate is marked whole, the pieces that
  matched are marked, and the differing parts are printed in the refusal text,
  not marked in the code.** **Why:** the difference is usually code the build
  lacks (on 1.10 the `JellyOperation` term), so there is no node to mark.
  Marking differing child nodes would widen `pattern.nearest`; not done.
- **A new page, `/facts/code`**, linked from `/facts?fact=` and the catalogue;
  it reads the build live (a parse is kept, as the capture view keeps one) and
  does not depend on the history files, which are not written on every disk.
- **The default build is the newest build the history says the fact read on;
  the newest build where no history is written.** The picker marks `read` and
  `refused` where the history has them.
- **Fills and keyed chains are marked by arm** (key and value read).
- **A hand reader shows the function it is pointed at, says it is read by
  hand and names the reader's file** as a repository path, not a link; a hand
  reader pointed at the whole bundle shows no function.

## Every reader marks its spans

Decided with the maintainer, 2026-10-14, on real input (`jade_emporium_prices`
and `scene_spawns` on 1.22). Supersedes the last point above.

- **A reading context surrounds every read, as `remembering()` does; the reader
  is not handed it.** The facts pass and the fact view open it; the shared
  helpers (`literal`, `text_of`, `matches`, `threshold_chain`, `branch_value`,
  `pushed_lists`, the outermost evaluator call) log each node with the value it
  gave. **Why:** no hand reader is rewritten to gain spans; an argument passed
  through every helper call would rewrite all 122.
- **A record's value is placed by equal value: its path holds every logged span
  that gave that value.** Where more than one does, all are kept and the view
  says the value is ambiguous; one is never picked. **Why:** values carrying
  their span (subclasses of `str`, `int`, `float`) are lost when a reader
  rebuilds a number: on 1.22, `jade_emporium_prices` placed 0 of its 47 values
  that way, and 47 of 47, none ambiguous, by equal value.
- **A rule fact outlines each branch it captures, labelled as a formula run as
  code.**
- **A reader over the whole bundle is drawn one function at a time**: a picker
  lists every function holding a mark, with its mark count, in bundle order,
  and the page opens on the first. **Why:** `scene_spawns` marks 197 monsters
  in 136 scene classes on 1.22; drawn together, that is 136 functions on one
  page.

## Regex over the bundle's source

Decided with the maintainer, 2026-10-14.

- **Regex is the last resort, kept only where walking the syntax tree truly
  cannot read the value.** A test parses every module under `facts/`, and every
  `core/extract` helper a fact module imports, and fails on any `re` call not on
  its allow-list. **Each entry is keyed by module and function and names why the
  tree cannot**; an entry matching no call fails too, so the list cannot go
  stale. Regex on a value the tree already isolated (a string literal's
  contents) is such an entry.
- **A tree-sitter query's `#match?` predicate counts as regex**, and the test
  fails on one. **Why:** it is a regex over a node's text, and every one of the
  40 found could be read by walking the tree. A term a reader names by how it
  is written is named by runs of leaves (`code_literals.written`), found from
  where its longest name is written.
- **A reader that, on a build where the old one read, now reads a value the old
  one missed is kept, and reported**: `arcade_grants` on 1.00 to 1.04c reads the
  draw thresholds every later build has, which the old regex lost to the
  minifier's receiver letter. **Why:** the old value was an omission, not the
  game's; reproducing it would publish less than the game says.

## The new shapes

- **Their declarations are settled in a second question round**, after the 122
  hand readers are classified: each proposed shape shown as its declaration on
  one real fact, before any shape is built or reader migrated.
