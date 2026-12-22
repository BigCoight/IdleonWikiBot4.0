# A new Steam build, end to end

What to run when the game patches, what each step leaves behind, and how to
look again at a build captured long ago. Each command is described in full in
[guide.md](guide.md).

## 1. Is it a new build?

```bash
python -m idleonwikibot game
```

It prints where Steam installed the game, the bundle's sha256, and whether that
bundle is already captured. A bundle is identified by its hash, never by its
file date: Steam rewrites files it did not change.

## 2. Capture it

```bash
python -m idleonwikibot update
```

`update` is the whole of patch day in one command. For the newest Steam build
(or `--version` naming a build already captured) it runs these steps in order
and sends nothing to the wiki:

| Step | What it writes |
| --- | --- |
| `server` | a server snapshot taken against the new bundle (only for a build the install has and the archive does not) |
| `extract` | one JSON file per data section, server sections included, under `generated/sections/<label>/` |
| `facts` | the code facts (`_customblocks.json`); done by `extract` on a first run |
| `export` | every repository as JSON and TypeScript under `generated/exported/<label>/` ([export.md](export.md)) |
| `logic` | the game's rules as readable formulas |
| `archive` | the capture, with the bundle and the pack file |
| `checks` | what the checklist's checks of the build alone found (`exported/<label>/_run/checks.json`) |
| `images` | the images, sprites, NPC and scenery animations |
| `not yet read` | the not-yet-read lists |
| `changelog` | `changelog.md`, `new/` and the changelog data page, both builds re-derived with today's code |
| `report` | `update_report.json` |
| `pictures` | the picture index (reads the wiki: only with `--wiki-reads`) |
| `wiki data` | the data pages under `exported/<label>/wiki/` |
| `wiki changelog` | the wiki changelog and History (`wiki-changes`, offline unless `--wiki-reads`) |
| `checklist` | `.claude/context/updates/<label>-checklist.md`, copied beside the build as `checklist.md` |
| `latest` | `exported/latest/` from the build, when it is the newest and clean |

**A failed step does not end the run.** The steps that read it are skipped and
say so; every other step runs, and the run ends with one summary of every step.
Each step's output goes to `exported/<label>/_run/<step>.log`.

**The run resumes.** `exported/<label>/_run.json` records each step finished
with the digest of its code. Running `update` again skips what stands and
starts at the first step that does not: after a fix to a fact merges, only the
facts and the steps after them run. `--redo facts,report` runs named steps
again, and every step reading them follows. A step moves its output aside while
it runs and puts it back if it fails, so a crash leaves the last good output.

**`latest/` takes only a clean build**: every step through the report finished,
no fact refused, no repository failed or held by the changelog. Otherwise the
summary names each reason and `latest/` stays as it was.

The summary starts with any event server key no edition in
`overrides/wiki/event_editions.toml` files, with the patch notes' lines that
name an event: the entry is written before any send.

### What a capture is

A capture is one build, filed in `archive/` under its bundle hash: the bundle,
the pack file, and what this project made of them -- the section inventory, the
data, the rules, the asset list. **The archive is the only copy there will ever
be.** Steam overwrites the bundle in place, so a build not captured on the day it
is installed can only be fetched again from Steam's depot history, if at all
(see [steam-manifests.md](steam-manifests.md)). Everything under `generated/`,
by contrast, can be deleted at any time: it rebuilds from the archive.

**An archived capture is never rewritten.** What it holds is what the build
looked like to this project on the day it was captured.

### Labels

A capture's name -- `1.22`, `1.22a` -- is a **label**, and a label is data: one
line of `overrides/archive/versions.toml`, keyed by the bundle hash. `update`
chooses it: every build states its own base version, and a hotfix of a version
already captured takes the next unused letter. Where that is wrong:

```bash
python -m idleonwikibot archive relabel 1.22a 1.22b
```

Relabelling edits that one line and touches no archived file. A build nobody can
name with certainty -- a recovered one, usually -- is captured with
`archive capture --no-label` and keeps its hash until somebody can.

`archive list` shows every capture, oldest first, with its label, hash, Steam
build, format version and contents. **Capture order is not version order**: a
build recovered today is captured after newer ones.

## 3. Read what changed

The report `update` printed is four comparisons, in the order they matter:

1. **Sections** -- what the bundle gained, lost, or stopped evaluating. A new
   section is data the project is not reading yet, and outranks any number
   moving.
2. **Data** -- which rows and fields moved, repository by repository.
3. **Rules** -- which of the game's formulas changed, with the changed parts
   marked.
4. **Art** -- which pictures were added, removed or redrawn.

To see it again, or between any two captures:

```bash
python -m idleonwikibot changelog 1.21 1.22
```

The app shows the same report page by page (`python -m idleonwikibot app`, then
`/changelog`); see [app.md](app.md).

### Re-deriving an old build

A capture keeps what the code of its day made of the build. When this project's
models or its rewriting of the rules change afterwards, an old capture and a new
one no longer describe the game the same way, and comparing them as stored would
report the project's own changes as the game's.

So **`changelog` re-derives both builds** from their archived bundles with
today's code before it compares them, and says that it did. A re-derivation is
the whole pipeline over the bundle -- a couple of minutes per build -- and is
cached under `generated/cache/`, so the same pair afterwards is immediate.

- `--at-the-time` compares the captures exactly as they were stored instead.
  Faster, and it reports the project's own changes as though the game made them.
- `--rebuild` ignores the cache and re-derives anyway.
- `archive rederived --prune` removes cached re-derivations this code can no
  longer use.

A repository or field renamed since a capture was stored is read under its
current name (`overrides/names/renamed.toml`), so a rename never reads as one
thing removed and another added.

### Refreshing the facts in the game's code

A few values the game keeps in its code rather than in a table -- odds, costs,
pools -- are read into one section, `_customblocks`. After a change to how those
are read, refresh just that section of an existing extraction:

```bash
python -m idleonwikibot extract --version 1.22 --facts-only
```

or just one fact, merged into the file that is there:

```bash
python -m idleonwikibot extract --version 1.22 --facts-only --only tiny_cog_roll
```

## 4. The server's values

Some values the game fetches from its server when it starts, rather than
shipping them in the bundle: the server variables and the companion tournament.

```bash
python -m idleonwikibot server fetch
```

keeps a snapshot of them in `archive-server/`, and the next extraction reads the
newest snapshot into two sections, `_server_vars` and `_server_tournament`. It
needs the bot's own server account (below). `server fetch --anonymous` reads the
variables without it; the tournament is refused without an account.

## 5. Publish

The wiki receives three kinds of page, each with its own command. Every one
prints its plan and sends nothing without `--upload`.

| What | Write | Send |
| --- | --- | --- |
| Entity pages -- one per repository | `wiki --version 1.22` | `wiki-upload --tree repo --upload` |
| The changelog: `Module:Changelog/<build>/data.json`, then `Changelog/<build>` (last on every update) | `wiki-changes 1.22 1.23` | `wiki-upload --tree changes --upload` |
| Data pages (`Module:*/data.json`) | -- | `wiki-update --upload` |

**A build pair is compared once.** `wiki-changes` stores the comparison under
`generated/history/changes/<old>__<new>.json` (`core/wiki/changelog_store.py`)
and draws the page from it. A re-derived capture is served only to the code that
derived it, so no `--rebuild` is needed. `wiki-changes --backfill` compares every
archive pair with no stored change and draws every build's page and the History;
after a restructure (places, joins, labels, hidden fields, holds)
`wiki-changes --redraw` redraws them all from the stored changes in seconds,
comparing nothing. A stored change stands until it is compared again on purpose
(`--backfill --recompare`, after a change to a model or the comparison): only the pairs
holding a repository whose code moved are read again, and only what moved is compared;
`--recompare <Repository>` compares that one alone, as after a change to a fact it reads,
which its code does not show.

**Entries editors add** are `{{Changelog}}` calls on `Data:Changelog <year> Notes`. The
changelog page draws them as soon as the notes page is saved; an article's History has them
after the next `wiki-changes`, or `wiki-changes --notes`, which writes the newest build's
History again and compares nothing. An `--offline` run takes them as last read
(`generated/history/changelog_notes.json`). An entry on no History is printed as
`ENTRY NOT ON A HISTORY`, with its line and the reason.

A changelog row shows only what a player reads: a field
named as bookkeeping (index, position, id, slot, source, …) is hidden unless
its model shows it (`Meta.show`), and every model holding one confirms it.

**The changelog is one page per build**, drawn by `Module:Changelog` from the
build's data page: area, system, the changed and new rows side by side, every
field. A repository publishes unless its place is plumbing (the `Plumbing`
area, or `plumbing=True`; `overrides/layout/places.toml`); areas and systems
are its place's, and a new repository needs a place before anything reads it
(a test refuses one without). A gameplay repository
that builds no rows, or reads a fact or value the build lacks, is held back:
`wiki-changes` prints it as `HELD` and `update-checklist` lists it under 3c.
A row's name, hidden fields and renames are that file's `[readable.<Repo>]`;
a chance field `number_templates.toml` does not answer is printed as
`UNDECIDED` and published as written until it is answered. The changelog goes
last, after every fix is merged and the facts regenerated.

Pictures go up with `wiki-files`. What the bot may write and what it leaves to
the wiki's editors is in [publishing-to-the-wiki.md](publishing-to-the-wiki.md).

## Credentials

Two accounts, each in a TOML file of its own. **Both files live beside the
checkout, never inside it**: a file inside a git working tree is refused,
because a password there is one `git add` from being published. One file serves
the checkout and every worktree beside it.

### The wiki

`wiki-credentials.toml`, in the directory that holds the checkout:

```toml
username = "TheBot@upload"
password = "..."
```

Use a **bot password** from the wiki's `Special:BotPasswords`, not the
account's own password: it is limited to editing, and it can be revoked without
touching the account. Instead of the file:

- `$IDLEON_WIKI_CREDENTIALS` names another file;
- `$IDLEON_WIKI_USER` and `$IDLEON_WIKI_PASSWORD` give the account directly;
- `--credentials` names a file for one run.

No argument carries a password, and nothing prints or stores one.
`$IDLEON_WIKI_API` points the wiki commands at a different wiki.

### The game server

`idleon-server-credentials.toml`, beside the wiki's:

```toml
email = "..."
password = "..."
```

The bot's own email-and-password account for the game. `server fetch` signs it
in once per run and keeps no token. `$IDLEON_SERVER_CREDENTIALS` or
`--credentials` names another file.

### The daily tournament record

`.github/workflows/tournament-record.yml` runs `server record` every six hours
and by hand, never on a pull request, and commits
`archive-server/tournament-history.jsonl` when a new shop day was added, and
`archive-server/leaderboard-history.jsonl` when a top three changed. To set
it up, once:

1. Take the refresh token as `server fetch` describes (`docs/commands.md`).
2. In the repository's Settings, Secrets and variables, Actions, add a secret
   `IDLEON_REFRESH_TOKEN` holding it.
3. Push the workflow, then run it once from the Actions tab (Run workflow).

A run that fails with a refused sign-in means the token was revoked or expired:
take a fresh one and replace the secret. A missed day stays absent from the
history. The workflow cannot save a rotated token back to the secret, so a token
the server rotates must be replaced by hand.

### Steam

`recover --run` and `sweep` fetch old builds with steamcmd, which must have been
logged in once by hand; neither command ever types a password.
`$IDLEON_STEAM_USER` names the account.
