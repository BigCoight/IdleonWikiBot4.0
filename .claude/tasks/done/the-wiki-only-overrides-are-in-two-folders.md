# The wiki-only override files are in two folders

**Seen 2026-09-07 while doing task A113, and half caused by it.**

`overrides/` gained a sixth folder, `wiki/`, holding `number_templates.toml` --
which template a published number goes through. The claim a file there makes is
*this is how the wiki writes something we already hold*: a claim about the wiki
rather than about the game, wrong only on a published page, and needing evidence
about the wiki's own templates rather than about the bundle.

**Three files already making that claim are still in `tables/`.**

* `tables/wiki_pages.toml`
* `tables/wiki_prose.toml` -- rewritten wholesale by `wiki-prose` from the live
  wiki, so nothing typed into it survives
* `tables/wiki_bonus_tabs.toml`

`tables/` says *the game ships no data for this, so a person wrote it down*, and
none of the three is about the game. So the folder rule the README states is
already inconsistent, and adding a sixth folder that only holds one of the four
makes it more so rather than less.

## Why this was not done here

Moving a file between folders is one edit in `FOLDER_OF` and nothing else --
that is what addressing by stem buys. But `wiki_prose.toml` is written by a
command, `wiki_pages.toml` is read by the upload path, and both are the subject
of work this task did not touch. A worker moving three files another task is
editing is a merge conflict for no gain in the same commit.

## What settles it

One of two, and it is the architect's call rather than a worker's:

* **Move the other three into `wiki/`**, and the README's table gains a row that
  is true of all four.
* **Move `number_templates.toml` back into `tables/`** and drop `wiki/`, on the
  grounds that `tables/` has always meant "hand-written data a person worked
  out" rather than "data about the game".

The first is what the maintainer asked for when they chose the folder --
*"it should be overrides/wiki/number_templates since it's ONLY related to the
wiki"* -- and the three files above are the rest of that sentence.
