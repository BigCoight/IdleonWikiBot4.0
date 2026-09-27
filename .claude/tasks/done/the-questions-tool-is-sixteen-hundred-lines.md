# The developer question list is one file of sixteen hundred lines

**Seen 2026-09-07 while doing task A113, which added 138 of them.**

`core/tools/reports/questions.py` is **1,643 lines**, against a stated cap of
400. It was 1,505 before this task and the cap has been over for a long time,
so this is not new -- but it is now four times the limit and the file is still
the natural place for the next kind of question to go.

## Why it is one file, and why that is not the answer any more

It is one document, and the module docstring is the specification of that
document: eleven kinds of question, one rule about vocabulary that outranks all
of them, and two renderings. Everything in the file serves that. So it does not
split the way an oversized module usually does, into unrelated halves.

But it has a shape that would split cleanly, and it is the one the file already
has:

* **the finders** -- `save_containers`, `ragged_indexes`, `unreached_rows`,
  `unnamed_rows`, `unwritten_keys`, `unnamed_spans`, `striped_blocks`,
  `actor_pictures`, `unread_curves`, `written_questions`. Each sweeps one thing
  and returns a list of dataclasses. Together they are most of the file.
* **the renderers** -- one `_*_question` per section, plus the two preambles and
  `check_vocabulary`. These are the document.
* **`main`**, which is the order of the eleven sections and nothing else.

The docstring belongs with the renderers, because it is about the document. The
finders' own paragraphs are already on the finders.

## What makes it worth doing rather than shrugging at

**The vocabulary check is the file's one hard rule** -- the document is refused
outright rather than shipped using words only this project uses -- and it sits
1,400 lines away from most of what it guards. A reader adding a twelfth question
has to find it.

## Two things found while adding to it, both fixed here

Worth knowing because they are what a split would have to preserve:

* `_rows_of` split on an empty string for a row path with no delimiter, which
  raised, so **the whole document could not be regenerated on any build**. That
  is why its header still said `1.20d`.
* Three `Version(...)` calls took their own default root while the rest of the
  run read the module's `SECTIONS`, so a run pointed at a fixture tree read two
  different builds at once.
