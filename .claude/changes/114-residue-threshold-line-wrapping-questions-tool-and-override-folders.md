---
task: 114
bump: patch
format: false
renderer: false
---
- The engine-namespace residue bound is 22 rather than 6, and every one of the
  22 rules is accounted for. The whole increase is two functions that had no
  rules at all until the dispatch key became the parameter the branches test:
  `GrowImgInstREAL` went 0 to 24 and `mapToList` 0 to 1. The receiver is the
  function's own parameter in 20 of them, a variable the rule assigns in one,
  and the array `mapToList` declares above the branch in the last -- none is a
  receiver bound to nothing, which is what the category was made for. A second
  check names the seven functions, so a receiver in a function nobody has read
  fails even when the count does not.
- A wrapped rule line keeps its indent. `logic --function X --key Y` folded a
  long line and put the first piece back at column zero with the continuations
  indented, so a statement inside a loop read as one that had left it. Console
  view only -- the stored formula and the markdown pages fold elsewhere and are
  unchanged.
- The developer question list is three modules instead of one file of 1,643
  lines: the ten sweeps, the sections that put each finding into the game
  author's own words, and the document itself. `check_vocabulary` -- the one
  rule that refuses the whole document -- now sits at the top of the sections
  rather than 1,400 lines from most of what it guards. **Both generated
  documents are byte-identical across the split.**
- The four override files that are about the wiki rather than about the game
  are in one folder. `wiki_pages.toml`, `wiki_prose.toml` and
  `wiki_bonus_tabs.toml` join `number_templates.toml` in `overrides/wiki/`, and
  `tables/` is again only what its line claims. Which of the two a file goes in
  is settled by what could contradict it: the bundle can contradict a table of
  cauldron bonuses and has no opinion about what the wiki's own pages say.

`format` measured **false**: `export --version 1.21` run with this branch's code
and with `main`'s, 362 files each, byte-identical. `renderer` measured
**false**: the deciphered corpus is 1,578 rules and 736,173 characters either
side, identical -- `_wrap` is called only from `Deciphered.render()`, and
`_rules.json` holds the unwrapped formula.

Test count 3,461 -> 3,466, by `--collect-only` on `main`'s code and on this
branch. The one failure in a full run is `test_wiki_titles`, on the untracked
`wiki/Template_SlabGrid_cell.wiki` the brief names as belonging to whoever left
it there.
