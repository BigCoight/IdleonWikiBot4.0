# Two members of the question tool are read by nothing

**Seen 2026-09-07 while doing task A114**, which split the file three ways. Both
predate the split; cutting the file into three is what made them visible, since
each is now the only unreferenced name in a module small enough to see.

* `question_renderers._section_block` -- renders one section's unnamed columns
  as a block. Nothing calls it. `unnamed_column_question` builds the same block
  inline, so this is either a draft that was superseded or a helper whose caller
  was rewritten.
* `question_finders.ROOT` -- `paths.REPO_ROOT` under another name. Nothing reads
  it. `REPORTS`, `SECTIONS` and `EXPORTED` are each read by several sweeps; this
  one is read by the comment above `SECTIONS`, which says the other two are "not
  under `ROOT`", and by `tests/test_questions.py`, which points it at a fixture
  tree that nothing then consults.

## Why they were not removed here

The task's own check was that the two generated documents come out
byte-identical across the split, and both do. Deleting a function and a
constant in the same commit would have made that check answer a different
question -- one where a difference could be either the split or the deletion,
with no way to tell which from the artefact.

## What to do

Read `_section_block` against `unnamed_column_question` first: if it is the
older of the two spellings, it goes, and if it is the better one, the inline
block becomes a call to it. `ROOT` goes with the line of the fixture that sets
it. Both are one commit, and the same byte-identical check settles it.
