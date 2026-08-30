---
task: 48
bump: patch
format: false
---
- The depth problem was a measurement artefact and nothing was changed for it.
  An `elif` parses as an `if` inside the previous `else`, so a flat dispatch
  table measures as deep nesting: `app/server.py:_route`, recorded as nested
  twelve deep and unholdable in a reader's head, measures 13 naively and 1 in
  fact. Across the package 83 functions look four or more deep and 29 are, none
  over five, and 23 of those 29 are 10-27 line methods in `repos/` whose nesting
  is the shape of the game's data.
- Function length is now counted in lines of code, with the docstring excluded.
  60 of 2,285 functions exceed 40 lines that way and 142 do counting the
  docstring; the 82 in between are functions that were documented rather than
  long. `sprites/animate.py:split` is 59 lines and 11 of code.
- Seven modules split, each proved against real data rather than assumed:
  `store/sprites.py:write_report` from 162 lines of code into one function per
  document section; `checks/value_bundle.py:_call` into one per call form the
  engine has a convention for; five of the seven `naming/subjects` collectors
  into one function per outcome; `export/images.py:export_images` and
  `_folders`; `checks/against_bare_values.py:main`; `store/new.py:gather` into
  four readings of one report.
- `logic/simplify.py`, 1,415 lines and 58 small functions, becomes three modules
  along the boundaries its own section markers already drew:
  `simplify_scaffolding.py` (the five peephole passes), `simplify_hoists.py`
  (naming a repeated read), and `simplify.py`, which keeps the three public
  names and the pass order that is the hardest thing in it to get right.
- `Pictures` names the four values that say where a capture's art can be found
  on this machine, taking `picture_source` from six parameters to three,
  `export_version_images` from ten to seven and `export_version_sprites` from
  eight to five.
- `standards/coding_style.md` describes the codebase that exists. It had claimed
  to describe 14,800 lines against 62,799, and every figure in it was stale:
  197 model files and 173 repo files rather than 92 and 82, 683 files
  type-checked rather than 626, 2,409 tests in 41 seconds rather than 2,182 in
  about a minute.
- Files over 400 lines went 34 to 35. Splitting a function makes a file longer,
  because each part takes a signature and a docstring.

The export is byte-identical: 1.20c exported from `main` and from this branch
gives 771 files -- 165 `repo/`, 165 `list/`, 381 `ts/`, 60 logic pages -- with
the same SHA-256 manifest, `32e6612b`. That is what `format: false` rests on, and
it was measured rather than judged.

Each split was also proved on its own, because the suite moves with the code and
cannot be the check: `_call` over all 403,691 call expressions in 1.20c's bundle
comparing both the result and the exception raised, 0 differ; `write_report`
over all 16 combinations of the branches the page has, identical bytes; the five
collectors against the whole 955-line `naming --report`, identical; `export_images`
against 14,989 written files, identical; the value check's full run over 1,069
rules, identical; `simplify` against 60 logic pages and `_rules.json`, identical.

Found in passing and deliberately not fixed here: the sprite GIF export is not
byte-reproducible -- two runs of unmodified code produce 590 GIFs of which none
match. Fixing it moves every output byte, which this task may not do. It is
Task 53.
