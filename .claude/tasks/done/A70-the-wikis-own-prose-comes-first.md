# Task A70 — The wiki's own prose comes first

Task A66 preserved the wiki's hand-written prose rather than blowing it away, and
its own file header says where it came from:

> *"That prose was written by people on the wiki, **scraped once into 3.0's
> cache**, and survives nowhere else."*

**Once, into a cache, by a bot that has not run in a long time.** The wiki has
kept moving. Uploading what we hold would replace what people have written since
with what they had written before, which is worse than not uploading at all.

The maintainer, 2026-09-01: *"we need to pull the current notes repos… to not
overwrite them. We need to make a few temporary repos to do this though."*

**Everything below was measured on 2026-09-01. Re-take it.**

## What we hold, and where it came from

`overrides/tables/wiki_pages.toml`, 7,292 lines:

| section | rows | |
| --- | ---: | --- |
| `npc` | 85 | 3.0's `NpcNoteRepo` had 76 |
| `item` | 747 | 3.0's `ItemNoteRepo` had 748 |
| `set` | 686 | |

**And nothing for enemies.** 3.0's `EnemyNoteRepo` holds 37 rows; our
`EnemyRepo` pages emit no `|notes=` at all. The prose for 37 enemy pages exists
on the wiki and in 3.0's cache and reaches our export from neither.

## What to build

**Phase 1 — read the live wiki.** `core/wiki/client.py` already does this and
needs no account: *"Reading needs no account. The dry run, which is the default,
only reads."* Use it. Fetch the current wikitext of the pages we generate, pull
the prose out of the template calls, and record it.

- **Be a good citizen.** One request at a time, a real user agent, and no
  hammering — this wiki is somebody's server. **Do not drive it with a browser;**
  the API is what the client speaks, and a browser session against these pages
  has already taken an application down once.
- **Cache what you fetch**, so a second run costs nothing and a failure halfway
  does not start over.

**Phase 2 — the wiki wins, and the difference is reported.** For every page,
compare the prose it has now against the prose we hold.

- **Where they differ, the wiki's is right.** That is the whole point of the
  task: our copy is older by construction.
- **Report every difference** rather than silently taking the newer one. A
  paragraph that changed is somebody's edit and worth seeing.
- **A page we generate that does not exist yet is not a difference**, it is a
  page to create, and it is counted separately.

**Phase 3 — the kinds we do not carry.** Enemy prose at minimum, in whatever
shape `wiki_pages.toml` already uses. If a repository we export pages for has
prose on the wiki and no section here, it gets one.

## What must survive

- **Absent and empty are different answers.** `prose.py` is explicit: a single
  space means *the page has a note and nobody wrote it*, an absent key means
  *somebody looked and had nothing to say*. A scrape that flattens the two
  quietly claims every unwritten note was checked.
- **The scrape must not corrupt what it reads.** `wiki_pages.toml`'s header
  records the last one that did: the reader called `str.strip("$$NEWLINE$$")`,
  and `str.strip` treats its argument as a **set of characters**, so any value
  beginning with `$`, `N`, `E`, `W`, `L` or `I` lost its first letter. **It cost
  37 repairs.** Check the first character of every value you write.

## Already decided

Decisions 22 and 94 stand. **This task never writes to the wiki.** The client can
log in and edit; that path belongs to 66's uploader and to the maintainer's
decision, and nothing here touches it. **Reading is the whole of it.**

These repositories are temporary in the same sense 66 is: the JSON uploader is
the destination, and this exists so that nothing is lost before it arrives.

## Acceptance

- **Every page we generate has had its live prose read**, or is listed as not
  existing on the wiki yet. Paste both counts.
- **Every difference between the wiki's prose and ours is reported**, with a
  count by kind, and the wiki's version is the one kept.
- **Enemy prose is carried** — 37 rows in 3.0's cache, and however many the live
  wiki has now.
- **Absent and empty still mean different things**, proven by a test.
- **No value lost its first character.** State how you checked; the last scrape
  cost 37 repairs.
- **Nothing edited the wiki.** A test proves the write path is not reached.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/wiki/client.py` for the API client and why it is `urllib` and not a
dependency; `core/wiki/prose.py` for the absent/empty rule; the header of
`overrides/tables/wiki_pages.toml` for the shape and for the `str.strip` story;
`../IdleonWikiBot3.0-master/exported/repo/Enemy/EnemyNoteRepo.json` for the 37
enemy notes as 3.0 last saw them.
