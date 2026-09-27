# Task A90 — Two gates before the wiki work

**Written by the wiki agent as a finding; numbered 90 by the architect, 2026-09-06.**
Its measurements are the wiki agent's -- re-take them. The
maintainer, 2026-09-06, on the wiki agent doing the work itself: *"Dont write the
task, leave a fragment and the master architect will do it. You are the wiki guy
so youll be the ones to actually do the changes, the fragments should just be to
get you able to do that."*

It says what is in the way and what each gate should become. **It deliberately
does not say how**, and the acceptance below is the architect's, not the wiki
agent's.

## What changed

The bot may now write to the wiki. The agreed scope, 2026-09-06, is **three
kinds**:

1. `Module:X/data.json` — the bot's rows, rewritten every run.
2. `Module:X`, `Data:X`, `Template:XStore`, `Template:XTable` (+ `/Row`) — the
   presentation pages, created on a first setup.
3. **An article** — a **one-off** edit, and only to swap a hand-written table
   for a call to the new Cargo-backed template.

Credentials are configured and were verified present without being opened.
`wiki-upload` already asks twice: `--upload` says it is not a dry run, and
`_confirmed` asks again once the plan and the count are on screen. That part
needs nothing.

**Only the first kind is reachable today.** The other two are refused by
guards that are working exactly as designed, and both refusals are correct for
the case they were written for.

## Gate one — `only_data` admits no presentation page

`core/wiki/data_pages.only_data` raises `NotOurs` for anything that is not a
`Module:*/data.json` under the `json` model. Its docstring gives the reason, and
the reason is still right: *"a module, a store template, a display template and a
notes page are all written once by a person and then belong to whoever maintains
the wiki; a run that overwrote one would undo an editor's work with no record
that it had."*

**The rule that satisfies both is create-once.** The bot may **create** a
presentation page that does not exist. It may never **edit** one that does. That
keeps the whole of the docstring's reasoning — nothing an editor has touched is
ever overwritten — while removing the paste step from a first setup.

The consequence worth deciding deliberately: a presentation page the bot creates
**must not carry the marker comment**. Carrying it would make the bot own the
page forever, which is the opposite of create-once and contradicts the
arrangement in `wiki/README.md`, where those pages are a person's. `Action.CREATE`
and `Action.EDIT` are already distinguished in `upload.py`, so the distinction
has somewhere to live.

## Gate two — a one-off article edit has no mode

`core/wiki/upload.py` knows two states, and neither is the third kind:

- a page carrying `MARKER` on its first line, which is rewritten every run;
- a page without it, which is refused. `is_ours` decides on exactly this.

`--adopt` is the only override and it does the wrong thing here: it stamps the
marker and takes the page over. Pointing it at `Spelunking` would put *"this page
is generated. Edits here are overwritten."* at the top of **69 KB** of somebody's
prose, mechanics explanation and lore, in order to change the tables inside it.

What the third kind needs is a **single-page edit that writes no marker and
records no ownership** — one page named explicitly, its diff shown before it
goes, applied once, and not reachable in bulk. The article stays the editors';
the bot has swapped one table for a template call and has no further claim on it.

`--adopt` should stay as it is. It is the right tool for taking over a page the
bot really should own, and it is not this.

## Why it is worth doing before the wiki work rather than alongside

The sweep in `.claude/notes/wiki-tables-we-could-generate.md` found **58
repositories kept by hand across 37 articles, 1,923 rows, 50 of them on pages
running no Cargo query at all.** Every one of those needs all three kinds:
data, presentation, and one article edit.

`Spelunking` is the agreed first subject — 14 hand-written wikitables, no Cargo
query, four repositories already built (`TunnelRepo` 15, `DiscoveryRepo` 115,
`UpgradeRepo` 68, `ChapterRepo` 6), and **31 rows of live content absent from the
page**, verified twice. Without these two gates it can only be done by pasting by
hand or by adopting the article, so the gates come first.

## Not in this

- **`--adopt` is untouched**, and no article is adopted.
- **The two-step confirmation stays.** The maintainer asked to see the plan and
  say go, so nothing here should make a run quieter.
- **The marker guard itself is not weakened.** Both gates work by adding a
  narrower action beside it, not by loosening what it refuses.

## One small thing found on the way

`upload.credentials_home()` returns a **file** path, not a directory — the name
reads as a folder and I appended `CREDENTIALS` to it, getting
`...\credentials.toml\credentials.toml`. It will catch somebody else. Either the
name or the docstring's first line wants to say which it is.

---

## Acceptance — the architect's, added at numbering

- **Gate one: create-once.** The bot creates a presentation page that does not
  exist and **refuses to edit one that does**, with the refusal saying which
  page and why. Shown both ways: a create that works, an edit that is refused.
- **A page the bot creates carries no marker.** Proven by reading back what was
  written. Carrying it would make the bot own the page forever, which is the
  opposite of create-once and contradicts `wiki/README.md`.
- **Gate two: one page, named, diffed, once.** A single-page edit that writes no
  marker and records no ownership. **It must not be reachable in bulk** — a test
  that tries to pass it a list, and fails.
- **The diff is shown before the edit goes**, and the run still asks. The
  maintainer asked to see the plan and say go; nothing here makes a run quieter.
- **`--adopt` is byte-identical afterwards**, and no article is adopted. It is
  the right tool for a page the bot should own and it is not this one.
- **`is_ours` and the marker guard still refuse what they refused.** Both gates
  work by adding a narrower action beside the guard, never by loosening it.
- **`credentials_home()` says whether it is a file or a directory.** It returns
  a file and reads as a folder, which already cost the wiki agent a
  `credentials.toml\credentials.toml`. Name or docstring — either, not neither.
- **Nothing is uploaded by this task.** It builds the ability; the maintainer
  decides when it is used, and the wiki agent does the wiki work.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## Why this comes before the wiki work

`.claude/notes/wiki-tables-we-could-generate.md` measured **58 repositories kept
by hand across 37 articles, 1,923 rows, 50 of them on pages running no Cargo
query at all.** Every one needs all three kinds — data, presentation, and one
article edit. Today only the first is reachable, so without these gates the work
can only proceed by pasting by hand or by adopting somebody's article.

`Spelunking` is the agreed first subject: **69 KB, 14 wikitables, no Cargo
query**, four repositories already built, and **31 rows of live content absent
from the page**, verified twice.
