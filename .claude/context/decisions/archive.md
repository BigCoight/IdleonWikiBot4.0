# The archive, the store and the blobs

What a capture holds, where it lives, and why. Read for anything touching
`store/`, `archive/` or the pak. Decision numbers are global across this
directory.

**Superseded entries are folded into the rule that replaced them.** Where a
position moved more than once the chain is shown, because the *movement* is the
lesson.

---

## What the archive is

**140. `archive/` is tracked in git** — index, inputs and derived artefacts.
*(Chain: 25 committed it → 50 removed it → 140 restored it.)*
- 50 removed it on the reasoning that *"the package generates all the data"*.
  Decisions 70 and 85 retired that reasoning when the archive became the game's
  own **inputs** — and nobody retired the rule.
- **What it cost:** a junction from a throwaway git worktree pointed at
  `archive/`, and `git worktree remove --force` followed it. Seven captures, both
  bundles, both paks, 16,646 blobs. Only the installed build survived.
- **1.19's bundle is gone permanently** — overwritten before Task A16 archived
  inputs, the exact scenario Task A16 existed to prevent (and did prevent for
  1.20a).
- Cost ~48 MB per capture and git never forgets; ~575 MB/year at a dozen patches.
  **The paks are in Git LFS.**

**Storage measurements that still bind** (from 25/33, kept because a future
proposal to compress would have to beat them):
- Raw JSON beats gzip **in history**: 1.18→1.19 cost 364 KB marginal raw against
  572 KB gzipped. Consecutive builds are near-identical and git deltas them; a
  gzip stream defeats delta compression and costs full size forever.
- `compact()` costs **11 KB per version** over minified. Using a different encoder
  for the archive than for the export it mirrors would make the two diff
  differently, which is the cost that matters.

**26. The full keyed export is archived, not a per-row digest.** A digest can only
say *which* rows changed; the values are the point, and once Steam overwrites the
bundle they cannot be recovered.

**29. Every version is retained.** Pruning discards the one thing that cannot be
regenerated to save an amount that does not matter.

**32. The code is `store/`; the data is `archive/`.** A Python package cannot
share the directory. `archive/` is the path a human opens; the package name is
only typed in imports.

**33. `data.json` is keyed by the category-relative path** — `Worlds/6/JadeUpgradeRepo`,
not `JadeUpgradeRepo`.
- The stem loses the category. The old `diff_exports` derived it as
  `path.parent.name`, which is wrong for a nested one: `Misc/Equinox/…` gave
  `Equinox` and dropped `Misc`.

**97. A capture holds both the inputs and the derived artefacts.**
*(Supersedes 70's storage clause.)*
- 70's *"derived JSON is dropped"* and 90's *"a capture is what our code produced
  at the time"* cannot both hold: an inputs-only capture has **no** at-the-time
  artefact, so every comparison is re-derived — precisely the *normalised* mode 90
  rejected — and 96's `formatVersion` would describe nothing ever written.
- Measured: 1.20's four derived JSONs are **12.3 MB** against **47.9 MB** of
  inputs, so keeping them costs **+25.7%** on a capture already accepted at
  45.6 MB.

**85. The archive keeps the game's raw inputs: every `N.js` and every `default.pak`.**

| | Size |
| --- | ---: |
| `N.js` gzipped | 4.2 MB (5.5:1) |
| `default.pak` | **41.4 MB**; gzip returns 1.03:1, so stored raw |
| Per capture | **~45.6 MB** |

- The pak is inside `app.asar` at `distBuild/static/game/lib/default.pak`.

**87. Every pak is kept, not a rolling window.** A pruned pak cannot be re-fetched
any more than a pruned bundle. Measured: one patch redrew 153 files and added
375, so consecutive paks differ every time and none would be skipped as identical.

**141. `generated/exported/latest/` is committed, and `update` overwrites it.**
- One directory, not one per version. `git diff` on it is exactly what a patch
  changed; history holds every previous state without the tree growing a folder
  per capture.
- 712 files, 54 MB, but JSON and TypeScript delta well. `images/` is excluded —
  15,000 PNGs that delta badly and rebuild from the archived pak.
- **The `.gitignore` spells the contents out** — `generated/*`, `!generated/exported/`,
  `generated/exported/*`, `!generated/exported/latest/` — because **git will not
  descend into an excluded directory to find a re-included child.** Writing
  `generated/` plus a negation silently matches nothing.
- **Not a substitute for 140**: `latest/` holds what the code produced;
  `archive/` holds what the game shipped.

---

## Identity and labels

**27 / 88. `sha256` is the identity; the label is data, stored in a table.**
- Files are named by short hash — `bundles/25daf0ee63c5.js.gz`,
  `paks/<hash>.pak` — and the label lives in `overrides/archive/versions.toml` keyed by
  `sha256`, beside the Steam build id and manifest id.
- **27 was right and the implementation did not honour it.** A capture went to
  `archive/<label>/`, making the label identity in practice, so there was **no way
  to relabel** (`--force` replaced *by label*, leaving two entries for one bundle)
  and **no way to remove** one. Undoing a mislabelled capture meant hand-editing
  `index.json` inside the one directory with no second copy.
- Labels are explicitly **not an ordering**: `1.18`/`1.19` sit beside `2.28`/`2.32`/`2.35`
  — the developer renumbered. Capture order is the only usable ordering.

**93. The table lists only captures that have a hash.** `2.28`, `2.32`, `2.35`
came from 3.0's codefiles; they keep their directories under 71 but get no row.
A table keyed by hash does not get a null key.

**100. `capture` writes the row; the table is hand-maintained from then on.**
- If capture recorded nothing, `update` would produce a changelog headed by a bare
  hash until somebody added a row.
- **The only file in `overrides/` that anything writes**, so its header says so —
  otherwise the next worker assumes the directory's convention and regenerates it.

**101. `archive forget` never deletes an archived input unless asked.**
- A register entry and a derived directory are regenerable from the archived
  bundle (97); `bundles/` and `paks/` are regenerable from **nothing** once Steam
  moves on. `--inputs` is a separate word someone types on purpose.

**A capture's label is `<release>`, then `a`, `b`, `c`.**
- The **shape** is enforced wherever a label is recorded — `1.20A`, `1.20a1`,
  `1.21-hotfix` are refused rather than corrected, because a label is a person's
  word and lower-casing it quietly decides something they may not have meant.
- The **sequence** is offered by `next_label` and **not** enforced: the archive
  once held `1.20a` but not `1.20`, and requiring the un-lettered build first
  would refuse a correct label because the first build was destroyed.

**A build states its own version, and a capture checks it.**
- `RANDOlist` carries the release banner — `Summer_Event_v1.19`,
  `Royal_Guardian_v1.20`. It is the third name a build has, after the hash and the
  Steam build id, and **the only one that can contradict a label somebody typed**.
- Found by the shape `_v<major>.<minor>`, **never by index**: it sits at row 61 of
  115 today and moves whenever the developer adds a row.
- It gives the release and **not** the hotfix, so `1.20a`'s bundle states `v1.20`.
- `capture()` refuses a label the build contradicts. **An absence is not a
  disagreement** — a build naming no version is captured and reported.
- **`PatchNotesInfo` is not the source.** Twenty rows ending at V1.00, a
  historical list not updated per patch. The obvious place, and the wrong one.

**218. The manifest records the directory it was extracted into, under a name
that says so.** *(The field was `version`; it is `extracted_as`.)*
- Measured 2026-08-31 across all 51 captures: **46 held the directory's short
  hash** in a field called `version`, 5 held a real label. The brief read that as
  corruption wanting a backfill. It was not.
- `run_extraction` takes the **name of the output directory** and records it.
  `update` extracts into a directory named for the label, so those five say
  `1.20c`; `capture`, `sweep` and every re-derivation extract under the build's
  short hash, so the other 46 say `05dbc6836ffc`. The field was always the
  directory name and only its key claimed otherwise.
- **So the fix is a rename, not a backfill**: 51 tracked files, one line each, no
  value changed. A build's label now lives in `overrides/archive/versions.toml`
  keyed by `sha256` and in no second place that could disagree with it, which is
  88 finally honoured by the implementation.
- **A backfill was rejected on two costs.** It puts a label in a second home that
  `archive relabel` has to keep in sync forever; and it destroys what the
  provenance guard reads, which is exactly the directory name — `sections/1.20b/`
  having been written by a run that called it something else is a fact only this
  field carries.
- `1.20b` **does** resolve, and its manifest agrees. `logic.md`'s "no capture's
  manifest says 1.20b at all" was true when written and was fixed by the 1.20
  family's re-derivation before this task ran.

**219. The provenance guard also reports one build compared against itself.**
*(Extends the guard at `diff/sections.py`, rather than sitting beside it.)*
- Two manifests carrying the same `sha256` is the strongest provenance failure
  there is and was invisible: every count comes out zero, correctly and
  uselessly, and nothing said why. `sections/1.20a` once held the build the sweep
  renamed to `1.20b`, so a pair spelled by directory name did exactly this.

**220. A renderer version is declared per release, and a changelog spanning one
re-derives without being asked.**
- **The hole 96 left.** `format_version` tracks the *shape of the exported data*
  and is declared by hand. A rewrite rule alters no exported key, so Tasks A33 and
  37 both shipped `format: false` and the warning never fired — it fired on
  1.20b→1.20c only because something unrelated had moved the counter. The report
  then said **247 changed rules against a true 20**, and more than one reader
  carried the 247 forward as the game's.
- `renderer_version` is a second counter in `pyproject.toml`, declared from a
  fragment's `renderer:` field, stamped on every capture. The two are independent
  and a task routinely moves one without the other.
- **The second half is what the report does about it.** The warning was advisory
  and the distorted count printed in full below it, which is how it was read.
  Where the two renderers differ the changelog now re-derives both sides itself
  and says so. *(This reopens 90's rejection of automatic re-derivation, on the
  maintainer's call: "there's no point keeping old, worse, renders." 90's
  archive-is-what-we-saw property is kept — the rebuild goes to `generated/`, and
  no archived byte is touched.)*
- **A shape change still only warns.** An old export is a real record of what we
  exported; an old *rendering* is a record of nothing anybody can reproduce.
- An unstamped capture never matches, because nobody knows what rendered it.
  Where no bundle was archived the pair cannot be rebuilt, and that is not fatal:
  the three comparisons a rendering cannot distort are still made.

**221. The GIF transparency colour is searched for, and varies per frame.**
- Two runs of unmodified code gave **590 GIFs, 0 byte-identical** — same sizes,
  first difference inside the global colour table. `transparent_gif` invented the
  colour with unseeded `randrange` and filled every unused palette slot with it.
  The only unseeded RNG in the package.
- **Three constraints, and the third was found by measuring rather than given.**
  The colour must collide with nothing else in the palette; must be a pure
  function of the frame (module-level `random.seed()` is not acceptable — it
  reaches every other caller); and **must differ between two frames that are
  otherwise identical**. Pillow drops a frame whose bytes match its predecessor
  and does *not* give its duration to the frame it kept, so a colour derived from
  the palette alone collapsed **16 of 590** animations, one from 24 frames to 17.
  The unseeded draw had been satisfying that third constraint by accident.
- A fixed RGB lattice, walked from a point decided by the frame's ordinal.
  Measured after: **590 of 590 byte-identical**, and over 6,768 frames every
  visible pixel and every alpha value identical to the pre-change output with no
  frame count altered.
- **The vendored module's docstring said the algorithm was untouched. It now says
  what changed and why**, with the three constraints written down, so the next
  reader does not restore the unseeded draw as a fidelity fix.

**A build nobody can name with certainty is captured under its hash, with no table row.**
- The table then means exactly one thing: **a person has said what this build is
  called**, and a hash is not a person saying anything. `archive relabel` promotes
  it later.
- A row carrying the hash as its own label was rejected: it puts a hash in the
  field 88 separated from one, and `label_of()` would return hashes to callers
  expecting `1.20`.

---

## At-the-time versus re-derived

**90. A capture is what our code produced at the time. Old ones are re-derived from the archived inputs when a comparison needs it.**
- **The defect behind it:** 1.19→1.20 reported `CardRepo: +1 ~272` with
  `category: null -> Blunder Hills`. The game did not change 272 cards — Task 4
  added `category` and `order` *after* 1.19 was archived. Every model change does
  this to the next changelog.
- Rejected alternative — **normalised**, rewriting old artefacts on every model
  change: clean diffs, but the archive stops recording our own history and every
  rewrite touches the one directory with no second copy.
- **The fix for a poisoned diff is re-derivation, not rewriting.**
- **A report must say which it did.** Two at-the-time artefacts and two re-derived
  ones answer different questions — *"what changed as we saw it"* versus *"what
  changed in the game"* — and a reader who cannot tell will read our model changes
  as the game's. That is the mistake this came from.
- **Re-derivation is explicit**, never automatic on a detected mismatch. A report
  that silently changes what it means is how this was missed.
- **Only `data.json` could be brought forward for 1.19** (export runs from
  `sections/`, needing no bundle). Its `rules.json`, `assets.json` and
  `manifest.json` are frozen as old-code output forever; see
  `archive/1.19/PROVENANCE.md`. Re-deriving `data.json` took **61 repositories →
  68, 23,998 rows → 27,204**, and `CardRepo: +1 ~272` became `CardRepo: +1`.

**96. The format version is a separate counter, stamped into every capture.**
*(Replaces the commit-hash proposal.)*
- A commit hash says the code differed; it cannot say whether it differed **in a
  way that matters**, so it produces mostly false alarms. A format version says
  exactly the thing worth knowing: **did the shape of the exported data change.**
- An integer in `pyproject.toml`, independent of the release version, written into
  each capture's `index.json`. A comparison across differing versions **says so**
  and points at re-derivation.
- **Amended 2026-09-06: the pointing goes, the saying stays.** A comparison that
  needs a re-derived pair now re-derives it, says it did, and carries on.
  Printing the remedy was the whole of the defect it was meant to prevent:
  1.21's changelog named the two formats, said which of the numbers below it
  could not be trusted, and published that document with the numbers in it. The
  caution this decision carried was earned -- a report that silently changed
  meaning is how a patch came to look like it changed 272 cards -- and the half
  of it that was right is the *silently*, which is untouched: every run says
  which of the two questions it answered, and `--at-the-time` still reaches the
  artefacts as each capture recorded them. What changes is that the reader is no
  longer handed a command to run.
- **Measured, not judged.** A worker asked to assess its own blast radius will
  under-call it. Export the same capture with old code and new, compare the keys.
- **Every existing capture is stamped 0** — *provenance unknown*. Including 1.19,
  because stamping it `1` would claim a wholeness it does not have.

**223. The re-derivation cache is keyed on the bundle *and* on the code, and an
entry that records neither is stale.**
- **The hole 220 left.** `generated/cache/rederived/<hash>/` is keyed on the
  bundle hash alone and the hit test asked only whether the four files existed,
  so the first changelog after a renderer bump served the *old* renderer's text
  while printing `already re-derived, reading the cache`. The distortion 220
  removes, reintroduced inside the feature that removes it, and silent.
- **Measured 2026-08-31 on `changelog 1.20b 1.20c`**, whose cache entry was
  written before 4.50.0 moved the renderer counter: **31 of 165 repositories and
  109 changed rules with the entry served, 16 and 20 after deleting it.** 20 is
  the number 220 calls the true one for that pair.
- The entry was already stamped with both counters and nothing read it back. It
  is now written beside the artefacts as `rederived-by.json` and read at the hit
  test, **after** the pipeline, so a run that dies part way leaves no stamp.
- **Both counters gate the hit, not just the renderer.** This does not reopen
  220's rule that a shape change only warns: that rule is about an archived
  capture, which is a real record of what we exported. A cache entry is a record
  of nothing — it claims to be today's code, and serving bytes that match
  neither counter makes the entry beside them false on whichever axis moved.
- **An unstamped entry is stale**, which is the same answer 220 gave for an
  unstamped capture and for the same reason: nobody knows what made it. The
  three entries on disk when this shipped are all unstamped, so each costs one
  rebuild, once. Reading them as current costs a reader the 109 above.
- **A rejected entry says so**, naming what made it and what this is, because
  silence is what made the defect expensive to find. A hit names the stamp it
  matched rather than asserting it checked.

---

## Images and blobs

**30. Asset images are content-addressed, seeded with every image at the first capture.**
- The brief proposed archiving *"the images that changed in this capture"*, which
  **does not work**: those bytes come from the *current* pak, so they are the
  *after* image; the *before* belongs to the previous version, whose pak Steam has
  overwritten. It would produce after-only images **while appearing to produce a
  comparison**.
- Measured on 1.19: 16,232 distinct blobs, 38.6 MB. PNGs are already deflated, so
  git cannot shrink it.
- Per-patch churn, measured later at the second capture: **414 distinct blobs,
  4.6 MB** for 1.19→1.20 — about ten times the "few hundred KB" assumed.

**34. Sharded two hex deep, verified on every write.** The manifest's hash is
`sha256` truncated to 16 hex characters, and a store keyed on 64 bits that
silently served the wrong image is the plausible-looking value the first principle
forbids. Re-reading a present blob costs ~38 MB per capture, nothing next to
extraction.

**66. Every archived blob is a gzip stream saved under a `.png` name.**
- **All 16,232** begin `1f 8b 08`, not `89 50 4e 47`. Nothing was lost, but no
  viewer could open any of them — and side-by-side art was the entire
  justification for the 38.6 MB store.
- `default.pak` stores assets compressed and `Pak.read()` returns what is stored.
  The module already knew this for `resources.mbs` and `scenes.mbs`; the knowledge
  was never applied to images.

**91. Hash the packed bytes *and* the image.**
- The packed hash covers the file, not the picture, so a build that recompresses
  an unchanged image would report a redraw that never happened.
- The packed hash stays the identity, so no archived `_assets.json` changes. The
  image hash goes beside it, and the diff gains the distinction that matters: did
  the **file** change or the **picture**. Neither hash alone can answer that.

**86 → 98. `archive/blobs/` is frozen: not migrated, not deleted, never written again.**
- 86 demoted it to a cache because *"with the paks kept they are recoverable"*.
  **Measured, that was not yet true**: only 1.20's pak was archived, and **76 blobs
  (2.5 MB) are referenced by 1.19 and by nothing else** — the *before* half of
  redrawn art, exactly what 30 built the store for.
- The live cache is `cache/blobs/`, holding **decompressed** bytes, seeded once
  from `archive/blobs/`. The seed is verifiable both ways: the archived filename is
  the packed hash, so packed bytes are checked *before* decompression and the
  picture by decoding its IHDR after.

**92. The store may live anywhere; images are also exported under human-readable names.**
- The **store** is content-addressed, deduplicated, and exists so art a patch has
  redrawn is still readable. The **export** is per-version ordinary `.png` files
  named the way a person would, and is gitignored.
- A hash-named file is unusable by a human and a name-keyed directory cannot
  deduplicate or survive a rename, so neither replaces the other.

**99. The image export is keyed on the display name, disambiguated by the internal name.**
- **A display name is not a unique key**: 352 display names are shared by 1,566
  images (`DONTFILL` alone covers 278, `NPCs` 121). The bare internal filename
  **is** unique — 0 collisions across 17,440.
- Writes `<displayName>.png`, on collision `<displayName> (<internalName>).png`.
  The 76.1% with no display name fall back to the internal name alone.
- **Mirroring the pak path was rejected**: 16,477 of 17,440 live in `assets/data`,
  so the mirror is one flat directory either way, with longer paths.

### The image folder layout, built in four passes

**128 is the final shape**: `images/<repo category>/<row category>/<file>.png`,
everything else under `_other/`.

- **123. One directory per family, threshold two, leftovers in `_loose/`.** The
  obvious reading is wrong: **3,284 families, 2,377 with exactly one member**, so
  a directory per family is a *worse* flat directory. At two, 907 directories hold
  13,118 images. Deliberately **not** `MIN_MEMBERS = 8` — that answers "is this a
  table worth binding?", this answers "is this a useful folder?", and reusing it
  would leave 37% loose.
- **124. A family sits inside a group, clustered automatically, overridable.**
  Families sharing a leading camel-case word are one group: 88 groups over 626
  families with no input from anybody, which is what makes `aBrew` work the day it
  lands. Three splitting rules each measured wrong first: **a run of capitals is
  one word** (`UIAnvil` is not `U`+`I`+`Anvil`), **a lone lowercase letter joins
  the word after it** (or `aBrew`/`bBar`/`cFood`/`dCard` collapse into four
  single-letter folders), and **a one-word family has no group**.
  - **A group name under three characters is discarded.** Twelve of a hundred
    clusters — `2`, `U`, `M`, `B`, `S`, `R`. A folder called `2` is decision 22 in
    a new place: worse than no folder, because it looks like an answer.
  - `overrides/layout/asset_groups.toml` is the **one override file that needs no
    evidence**: a family binding claims the game's data says something and can be
    wrong about the game; a group claims only that you would rather look in one
    place, and can only be wrong about what is useful.
- **125. The repository that accounts for a picture decides its folder.** Three
  routes, read from the archived export: filename **is** an item's internal name
  (2,412 → `Item/`), filename is a monster's registration key (112 → `Enemies/`),
  family has a confirmed binding (1,427). **3,951 of 17,440** — 76% of the game's
  pictures have no repository behind them at all. Item beats monster on the 73
  filenames that are both (117's collision again).
- **128. A row category replaces the family folder rather than nesting above it.**
  `Cards/Blunder Hills/CardsA/` subdivides a set by filename spelling, which is
  what this inverts. Two row categories, both the maintainer's: a card takes its
  **set**; an item takes its own **`Type`** (2,458 carry it, already title-cased
  and already the words a player uses — `Item/` goes from 2,119 files in one
  folder to **111 readable ones**).
  - **Only a binding with a `key` template contributes a row category.** An offset
    binding indexes `as_list`, which includes placeholders the keyed export drops,
    so resolving one from `data.json` would be off by however many placeholders
    precede it. A picture filed under the wrong set is worse than one filed under
    none.
  - Result: `images/` is **8 top-level entries**, down from 309. `_other/` takes
    **11,256 — 75%**, and that ceiling is the point of the naming sweep.

**126. The 1x copies are dropped from the export and stay in the catalogue.**
- 2,244 images; 17,440 exported → **15,196**. They stay in `_assets.json` and
  `AssetRepo` because that is the inventory the asset diff reads to say what a
  patch redrew — dropping a 1x copy there would make a redrawn one invisible.
- **Monster was the missing naming route**: `Boss2A.png` (Efaunt) and 75 more sat
  unnamed while `MonsterRepo` held their names. Measured exhaustively: **78** of
  13,234 unnamed stems are an exact repository key, 77 of them monsters.
- **A name added here reaches the images at the next capture, not now** — `images`
  reads the archived capture's own names, which is right.

**127. The image export writes `_index.json`, and reconciles by file rather than by arithmetic.**
- The brief opened on 631 atlases "catalogued and not exported". **They are
  exported** — 631 carry a Stencyl resource name and are written under it;
  `background-228-0.png` is `Beach.png`.
- So nothing was lost and the report was still wrong. **A count that reconciles
  while a person cannot find a file is measuring the wrong thing:** the export
  renames, and renaming is what an inventory count cannot see.
- `render()` checks `written`/`excluded`/`skipped` cover every catalogued id
  exactly once and **raises if they do not**, rather than printing a total.
  Printing more numbers is what already failed.

---

## Recovering builds from Steam (Task A32)

**85's premise — a lost bundle cannot be re-fetched — is disproved.** 49 builds
came back, 1.00 to 1.20b, every one with bundle and pak.

**The depot cache was not empty, and the brief said it was.** The *library's*
`steamapps/depotcache` is empty; **Steam's own cache beside the client held 667
manifests**, two for depot 1476971.

**`store/recover.py` finds manifest ids; it never fetches one.** The fetch is
`download_depot` in Steam's own console, against the session already logged in
there. A third-party downloader was offered and dropped for that reason.

**Five integers are read out of the manifest positionally**, and a message shaped
differently is skipped rather than guessed at. The alternative was a generated
protobuf dependency for a depot id, a gid, a timestamp, a size and a chunk count.

**The maintainer logs in once; the worker runs the downloads.**
- `steam://open/console` is a tab inside the Steam GUI with no stdin, so driving
  it would mean synthesised keystrokes into somebody's authenticated session for
  an action that writes 300 MB.
- `steamcmd` authenticates separately and **caches the session after one
  interactive login**. No password is ever seen or typed by the worker;
  `steamcmd_argv` has no password argument **and is not to grow one** — a password
  on a command line is a password in the shell history.
- **The cost, stated because it is real:** a cached session means anything running
  as that Windows user can download as that account until it expires.
- The account name comes from `--username` or `$IDLEON_STEAM_USER`, **never from
  the tree** — *"I don't want that in the package anywhere."* No default, because
  an account belonging to somebody else should not be reachable at all.
- DepotDownloader has the better reputation for old manifests; Valve's own tool
  won because it introduces no third-party binary, and the difference is
  untestable from here anyway.

**A sweep, not one build.** *(Overturns the earlier "one build, then report",
written before anybody knew whether Steam still served a pruned manifest. It
does.)*

**The window is the version banner, not a date.** *(Revises "about a year".)*
- Go as far back as `RANDOlist` states a version. A date was always a guess about
  where the banner starts; the banner is not, and the run can ask.
- The fetch runs **newest first** and stops at the first silent build — the
  maintainer's call over probing further, accepting that one broken banner ends a
  run early. **A silent build is not captured**, and is asked before anything is
  exported, so the edge costs a download and an extract rather than four minutes.
- Older builds are a different game: the developer renumbered after 2.52 and the
  changelog has nothing to say across that boundary. `--years` survives as an
  optional bound.

**Naming happens once, at the end, over the whole run.**
- A build states its release and not its hotfix — all three builds of 25 August
  2026 say `v1.20` — so **a label is a fact about an ordered run**, not about the
  build in front of you. A pass that named as it went would guess at builds it had
  not fetched, and the guess is wrong exactly when the run turns out incomplete.
- `within_sweep` sorts rather than trusting its caller, because the order decides
  a name rather than a presentation.
- **A complete sweep outranks the rows already in the table.** The sweep read the
  25 August cluster as 1.20 / 1.20a / 1.20b where the table said 1.20 / 1.20a. The
  existing rows were assigned one build at a time with no view of what came
  before. `VersionTable.assign` reports what it displaced; rows for hashes the
  sweep never fetches are left alone.
- **A pruned manifest does not stop the run.** A gap shifts every letter after it
  and the run cannot know which release it fell in, so every name from a run with
  a gap is **marked as worth checking** rather than trusted.

**The manifest id is recorded wherever a build is written down.** The `sha256`
says *which* build a capture is; only this says **where to get those bytes back**.
It is also what makes a ten-hour run resumable.

**The stated version is kept on the entry.** The naming pass read it from
`generated/`, which is scratch, gets cleaned, and is named after whatever
`--version` somebody typed. A capture stores four files and `RANDOlist` is not one
of them.

**The 157 MB depot is deleted once captured.** The archive keeps bundle and pak,
and the manifest id makes the depot re-fetchable. Peak disk stays near one build.

**The generated tree is named after the build, the archive after the hash.**
- `archive/399de2ced67d/` gains `1.20.md` beside its artefacts, so a directory
  listing answers the question and renaming a build moves a few hundred bytes
  instead of nineteen megabytes. 88 survives intact.
- `sections/` and `exported/` **are** renamed, at the end of the naming pass. A
  build is identified by the `sha256` in its own `_manifest.json` and **never by
  its directory name**: `sections/1.20a` held the build the sweep renamed to
  `1.20b` while the real `1.20a` sat under its hash, so going by names would have
  renamed one build over another. Two passes, because a name one build is leaving
  must be free before the next takes it.
- Never renamed: `exported/latest/` (141), a directory holding a build the archive
  does not know, and the second of two directories holding one build.

---

## Tests

**168. Tests that need a real capture ask the archive for the newest one; none may name a label.**
- Thirty tests across six files called `Version("1.19")`. When 1.19 was destroyed
  all thirty went red at once — **a lost capture and a lost *label* were the same
  event**, because the label was written into the test file rather than asked of
  anything.
- `conftest.newest_capture_label` returns `Archive().entries()[-1].label`, the same
  route `archive list` and the changelog use, so suite and CLI agree by
  construction. `test_export.py:_archived_labels` is a plain function, not a
  fixture, because `parametrize` needs its values at collection time.
- **Every pinned number was re-measured against 1.20a, not adjusted to pass.** All
  held — World 6 did not change between the two captures. No test was weakened.
- Decision 140's loss cost the suite thirty single-capture tests and **zero real
  comparisons**: everything else naming `"1.19"` was argument parsing or synthetic
  fixtures under `tmp_path`.
- **Superseded by the rule below.** The harm 168 named is real and its remedy was
  the wrong half: a lost capture and a lost label were the same event because the
  tests *failed*, not because they named a build.

**A test names the build it is about, and skips when that build is not here.**
2026-09-04, maintainer: *"tests are fine if they pin a specific version, but any
version is a no. these tests should skip if that version isn't on disk."*

- **Asking for whatever is newest makes every assertion a claim about an unknown
  corpus.** `newest_capture_label` served 170 tests across 8 files. The same line
  meant one build today and another after the next capture, and when a build
  moved, the failure read as a bug in the reader rather than as the game having
  changed. It also concealed its own faults: it sorted `1.20d` *below* `1.19b`
  for want of a manifest, so for an unknown period every one of those 170 tests
  was checking a build five older than the one it claimed.
- **Skipping is what makes naming a build safe**, and it answers 168 in full.
  `generated/` is regenerable and routinely incomplete -- a fresh worktree holds
  none of it, and a capture is brought current one command at a time -- so a
  checkout that has not extracted a build has nothing to say about it, which is
  not the same as the code being wrong.
- `conftest.extracted(label)` and `conftest.exported(label)` are session fixtures
  returning a lookup. Named `extracted` rather than `capture` because
  `store.capture` is a different thing that five test files already call.
- **A skip that nobody sees is worse than a failure.** `pytest_terminal_summary`
  names every build a test asked for and the checkout does not hold, with the
  count and the command. It reads the skip *reports* rather than a counter,
  because `-n auto` runs every test in a worker and a module global would be
  filled in the wrong process.
- **Measured 2026-09-04 against `main`'s 51 captures.** With every build present:
  3,026 passed, 2 skipped -- unchanged. With `1.20a` withheld: **0 failed**, 10
  skipped, both named. With `generated/` removed entirely, which is a fresh
  worktree: **0 failed**, 2,898 passed, 80 skipped, `1.20a` and `1.20d` named.
  Before this, that last case was 13 failures and no explanation.

**A report's own hardcoded build was a bug, not just a smell.**
`tools/reports/unread_sections.sections_read()` expanded a repository's declared
*prefix* against `1.20a` no matter which build the caller asked about, so a
report on any other build compared one build's prefix expansion with another
build's tables and called the difference unread. `version` is a required
argument of both functions now. `extracted_sections` also returned an **empty
set** for a build that was not extracted -- read straight into *tables read of
total*, which made a missing capture look like an extractor that wrote nothing --
and it raises instead.

---

## What else is decoded out of a capture (Task A60)

**Unnumbered: Task A57 was running alongside and both branches append here.**

**Two sections are added, and one pass writes both.**
- `_maps.json` holds every one of the 161 map files -- the map's size, its
  layers, its regions, the behaviours attached to it, and every actor with the
  sprite its type draws itself with. `_behaviours.json` holds the 248 behaviour
  scripts with their settings, events and blocks.
- One pass, `extract/mbs_pass.py`, because both need the format's type
  declarations and reading them costs a walk of the 25 MB tree. Each section
  still reports its own status, so a failure in one is not a silence in the
  other. Without a matching `default.pak` both are `failed` with the reason, the
  way the resource and scene tables already are.
- **A map that will not decode is named in the artefact, not left out.**
  `_maps.json` is `{"maps": [...], "problems": {...}}`: a map absent from the
  list with nothing beside it reads as a map the game does not ship. 161 of 161
  decode on 1.20d and `problems` is empty.
- The extraction gains about four seconds: three and a half to read the
  declarations, half to decode 165 files.

**A third section: what the game declares its attributes start as.**
- ``_gameattributes.json`` holds all 254, with the value each starts as and, for
  a list, its ``startingLength``.
- **The field is called ``startingLength`` and not ``length`` for one reason.**
  The game grows these while it runs: ``MonsterRespawnTime`` starts 12 long and
  the bundle indexes slot 468 of it, ``NodeLength`` starts 31 and reaches 113.
  Only 18 of the 192 declared lists have any contents at all. A reader taking one
  for a container's extent would cut the rest off, and the two look identical.
- What it is worth is the universe, not the contents: **all 122 of the 122
  containers the bundle indexes are declared here**, which is that universe
  confirmed outside the JavaScript. It names nothing inside any of them.

**What a map holds is keyed by its own name, and a comparison labels it by that.**
- A comparison labels a **keyed** entry by its key and a **listed** one by its
  position, so a moved actor read as ``Actors [14] -> X: 273 -> 254`` -- which
  says the fifteenth one moved and not which one. Keyed, the same change reads
  ``Actors -> NPCs 18 -> X: 273 -> 254``.
- So a map's layers, actors and regions are mappings rather than lists. All
  three are **unique within every map the game ships**, measured before the
  change; a repeat is reported and the first kept, because losing an actor
  silently means a thing standing on the map the export never mentions.
- **The draw order is not lost with the list**: each actor states its layer and
  its place within it, which is what the order was carrying.
- A behaviour's settings are keyed the same way and its **events are not**: four
  handlers called ``Created`` on one script is ordinary, and keying them would
  drop three of them.
- The alternative was to label a listed entry by a field the model nominates,
  which is the better fix and belongs in the comparison rather than in these
  models. It is not made here: `core/diff/changelog.py` is being rewritten on
  another branch, and this needs nothing from it.

**`words()` leaves a name that already has a space in it alone.**
- It is written for field names -- ``displayName`` and ``display_name`` have to
  come out as one label -- and it splits on case boundaries to do that. Applied
  to a key out of the data it turned ``NPCs 18`` into ``NP cs 18``. No field is
  spelled with a space, so a name that has one is not a field name.

---

## The resource table, read through the declarations (Task A61)

**Unnumbered: another branch is open on this file's neighbours.**

**One reader of `resources.mbs`, and it is the declared one.**
*(Supersedes "two readers are kept". That was the maintainer's call, made
deliberately and revisited deliberately: the older reader's names are what the
archive already holds, so changing them is a change to shipped data. This is
that change, made on purpose.)*

- `extract/resources.py` and `extract/resource_pass.py` are gone.
  `extract/mbs_resources.py` reads the table through the type declarations and
  `mbs_pass` writes `_resources.json` beside the maps, because that pass already
  holds the declarations and reading them again costs a walk of a 25 MB tree.
  **Every one of the 51 archived captures decodes through them**, with record
  counts agreeing with the old reader on all 51, so nothing in the archive loses
  its resource table by the move.
- **The older reader was mostly reading each record's own id back as its name.**
  Of the 140 disagreements, the great majority are an empty string or one
  punctuation character that increments with the id -- `' '`, `'!'`, `'$'` --
  because the id's big-endian bytes read as a length-prefixed string. The rest
  are a sub-record's first text: a sprite comes back as its first animation
  (`mushG` for `Monster`, `TP_Pete` for `NPCs`).
- The 140 split 63 sprites, 40 custom blocks, 14 fonts, 14 music, 8 actor types
  and 1 background. **22 of them reach the export**: 14 sounds, 8 actor types
  (which name a sprite's files), and the background has no file.

**An animation's id is the number in its filename, and the picture proves it.**

- Each animation records the size of the sheet it is drawn on. On 1.20d that
  size is the shipped PNG's own size for **855 of 855**. The same check against
  the ordinal's 534 vouched-for sheets: **459 agree and 75 are contradicted by
  the picture**.
- So the ordinal was wrong in the export, not merely fragile. `sprite-2-214` is
  a pirate captain in a skull hat shipped as *Boomy Mine*; `sprite-2-215` is a
  spiky mine shipped as *Dreadnaught Captain*. `sprite-54-43` is a smelter
  shipped as `BossDoor3`.
- **Two things break an ordinal and only one was known.** A file with no
  animation behind it was known (six of them). The other is that a record may
  list its animations **out of id order**, which no amount of careful counting
  can see.
- `Resource.aligned` is gone and **nothing replaces it**: nothing counts, so
  nothing can lose count. The size check is a test instead, which is the
  stronger guard -- it fails loudly on a build that changes the rule, where
  `aligned` could only ever say how far a scan had got.

**`overrides/sprites/sprite_sheets.toml` is empty, and that is the answer.**

- The declared ids reproduce **57 of its 60** hand-worked bindings and **all 35**
  hand-measured frame counts. The 3 they contradict are exactly the entries
  whose own note says the picture could not be measured, so all three were
  positions inferred from neighbours rather than seen.
- The entries had to go rather than stay: an entry always wins, so keeping the
  3 would put the swap back on top of the right answer.
- The loader and its two refusals stay. A build that broke the id rule would
  need somewhere to say so.

**The sheet route is asked before the resource route.**

- Both are the game's own table. The sheet route says which single picture a
  file is; the actor type's name says what the whole sprite is, and it answers
  for every file of it. Asking the actor first names all 238 of sprite 2's
  files `Monster` and **the sprite export, which cuts what `namedBy: Sprite`
  marks, then finds nothing to cut**.
- Measured on 1.20d: with the order corrected, **159 rows change**; without it,
  376 change and 221 monster sheets lose their names.
- It only bites for sprite 2, because the route is guarded -- it answers only
  where the animation name is a monster's registration key.

**The grid is in the game, and this deliberately did not read it.**

- Every animation declares `across` and `down`, and they reproduce **all 76**
  grids the maintainer counted off the pictures by hand. The claim in
  `sprites/grid.py` that the grid is "absent at every offset" was a search of an
  undecoded record.
- Reading it would retire the detector, the audit and `sprite_grids.toml`
  together. That is a task, and the docstrings that asserted the opposite are
  corrected rather than left standing.

## A capture older than its reader says so (Task A75)

**A section written by an older extractor is refused, named and left alone.**
`_resources` before Task A61 carries no `type` on a row and no `id` on an
animation. It parses perfectly, and answers wrongly: `AssetRepo` fell back to
the typecode beside the row, the typecode is a position in that build's own type
list, and what came back out was each record's own id read as text -- `'f'` where
the answer is `Scenery2`, `'k'` for `GrassMaps`. Nothing raised and no count
moved.

Reading it now raises `StaleSection`, naming the capture, the section and the one
command that brings that capture current:

```
1.19b's _resources section was written before a record stated its type, so the
names it holds for the numbered assets cannot be read.
It is written by:
    python -m idleonwikibot extract --version 1.19b --pak <that build's default.pak>
```

**Why there is no compatibility reader.** The typecode fallback was one, written
in Task A61 to keep old captures naming something, and it is what produced the
wrong names above. Two readers of one section is a standing cost: every later
change to the table has to keep both working, for captures that are brought
current one command at a time, on demand. The maintainer's policy is that a
capture is re-derived when it is needed -- so the answer to an old shape is
*re-derive that one*, not *interpret it forever*. Bulk re-deriving the 46 is
refused for the same reason from the other side: all of them keep their bundle
and pak, so any one of them is a command away whenever it is actually wanted.

**A number cannot make this judgement, and the obvious one is worse than
nothing.** `formatVersion` is stamped when a capture is *taken*, and says
nothing about which extractor wrote a section afterwards. Measured 2026-09-04:
all five captures stamped `11` -- the current number -- held the older
`_resources`, because they were taken hours before the extractor changed. The
46 stamped `3` and the 5 stamped `11` were in exactly the same state, and a
comparison would have called five of them current. The field the reader needs is
what to ask for; its absence is the whole answer.

**A refusal is the loudest form of saying why**, so the export sweep treats it as
one and moves to the next repository rather than skipping the capture. Skipping
the capture would take the other 176 repositories out of the run with it, on 46
of the 51.

**Measured 2026-09-04, on `main`'s captures rather than a worktree's.** On a
capture that can be read at all the export is byte-for-byte what it was: 17,908
`AssetRepo` rows, **0 added, 0 removed, 0 changed**. Re-extracting one capture
with this branch's code reproduces 319 of its 320 section files byte-identically,
including `_manifest.json`; the one that differs is `_resources.json`, which is
Task A61's change and already declared.

## A repository's own problem is read off the problem, never off a count

**`test_every_registered_repository_builds` counted how far the warning list
moved across a `load`, and the count stopped measuring anything.** A repository
is built once per version and cached, and `BonusRepo` -- new in Task A73 -- sweeps
the loader and builds every other repository before the sweep reaches any of
them. By then the work is done and the count stands still.

What it reported next was `CompanionRepo built empty on 1.00b and recorded no
problem saying why`, of a repository that had recorded 49 problems, at warning
index 36, saying exactly why: on builds before 1.20 a `CompanionDB` row has 7
columns where `Companion` needs 12. **A property of the game's rows was deciding
whether the suite was green** -- 46 of 51 captures red, every one of them for a
table that is legitimately shorter than a later build's.

The test now asks whether any recorded problem names one of that repository's own
declared sections. Measured across the archive: every repository that builds
empty -- `CompanionRepo`, `SigilRepo`, `RiftMonsterRepo`, `ArtifactRepo`,
`SushiRepo` -- records at least one problem naming its own section, so the
guarantee is unchanged and only the attribution is.

---

## The fifth comparison

**256. The changelog's fifth comparison is the maps, and it reads the merged
export rather than an artefact of its own.**
2026-09-08, wiring the scene renderer in once the placement error was a pixel.

- **A map is a place, and a coordinate cannot answer the question a reader has.**
  The data comparison already reports `Actors -> NPCs 18 -> X: 273 -> 254`, which
  is exact and is hard to picture. The maps comparison says the same fact as a
  town, drawn twice with a third pane marking every pixel that moved -- and a
  person reading those finds a shop that moved without being told where to look.
- **It comes last.** Order is most consequential to least, and this is the one
  comparison whose facts are all in another one already.
- **No fifth artefact.** A capture holds four files and the map rows are in the
  merged export, keyed as `MapLayoutRepo` -- so a comparison keyed to a fifth
  artefact would answer for no capture ever taken. The extracted section is not
  an option either: re-derivation collects the four artefacts and drops the
  sections, so half of any pair would have none.
  The repository is found by the **last segment** of its key, because the leading
  folders are where this project files the model rather than anything the game
  says, and a repository that moves folder has not changed a map.
- **The words always, the pictures only when asked for.** Drawing reads both
  captures' bundles, resource tables and packed art, so ``build_changelog``
  draws nothing unless it is given somewhere to draw: a comparison that writes
  files nobody asked for cannot be run to answer a question. The command passes
  the directory when it is writing a report, and ``--no-map-pictures`` is the way
  out. A pair one side of which was archived without its inputs gets the words.
- **A patch that changed no map prints "No map changed between these two
  builds."** A comparison that found nothing and one that could not be made are
  different answers and only one of them is good news, which is what this whole
  package exists to keep apart.
- **Its body is markdown and is not fenced**, unlike the other four, whose bodies
  are laid out in columns. Fencing it would print the link to every picture
  instead of showing it, which is the whole reason it exists.
- Measured, 1.20d against 1.21: **1 of 161 maps changed** -- `uAquaaTown` gained
  `NPCs 18` -- and the difference pane counts 7,050 pixels.

## The full catalogue (Task 12)

*Unnumbered: other workers were live when these were taken. Taken with the
maintainer, 2026-10-01.*

**The sweep walks the whole list and no longer stops at a silent build.**
*(Overturns "the window is the version banner" and closed item 37 / 71's
"old bundles should not be archived": the maintainer asked for every build
Steam still serves.)*
- Measured on three probe fetches: April 2021 (`113d25085e4c`) and January 2023
  (`71b1ec87fe57`) state no version in `RANDOlist`; October 2023
  (`8ad50093590d`) states `1.91`; July 2025 (`1a45d0b87905`) states `2.41`.

**Builds published before the renumbering take an `O` prefix: `O1.91`, `O2.41`.**
- The whole old series, 1.x and 2.x alike, rather than only the numbers that
  clash today. One rule, and the new series reaches 2.x eventually.
- The boundary is the first new-series build: manifest `4140020007360806173`,
  published 6 November 2025 18:01:35 UTC. Anything published earlier is old.
- The three rows from the 3.0 codefiles become `O2.28`, `O2.32`, `O2.35`.
- `O1.91` agrees with a stated `1.91`; the prefix is not a disagreement.

**A build that states no version is named by its publication date: `2021-04-02`,
then `2021-04-02a`, `2021-04-02b` for later builds the same day.**
- The date is SteamDB's UTC publish date from `docs/steam-manifests.md`, the same
  date that orders the run. The letters are the release letters, reused.
- Measured: the April 2021 build's patch notes end at `V1.13` and the January 2023
  build's at `V1.70`. Patch notes list major updates only, so they were not
  used as a version.

**Every pak and every bundle is kept.**
- The archive is the only copy. Measured: the 53 paks hold 34 distinct files,
  and LFS stores identical content once; the April 2021 and January 2023 builds
  have no pak at all; the 53 capture directories pack to 474 MB of git.

**Betas are out.** Not fetched; the verdict record lists them as betas.

**The manifest list stays the 28 August paste.** 1.21 and 1.22 are held by
Steam build id; a later paste adds rows at the top and a rerun skips what is held.

**A recipe that is its own ingredient ends the expansion, in `_totals` as in
`_expand`.** *(Outside the brief's files; the maintainer approved it in Task 12.)*
- The July 2025 build lists `FillerMaterial` as an ingredient of
  `FillerMaterial`. `_totals` checked only the top recipe's chain, so the queue
  grew without end: `export` never returned, and the 28 August sweep was
  stopped inside it -- before `capture` and before the depot was removed. That is
  why `1a45d0b87905` was extracted and never archived.

**The version table is re-ordered by publication date after a sweep names its
run.** `versions.toml`'s file order is the build order `in_build_order` reads,
and `assign` appends. A row the run did not name keeps its place after the row
it followed; rows before every named row stay first.

**Export tolerates a build older than its data.** *(The maintainer, 2026-10-01.)*
- A repository is absent when a section it reads, **or one a required dependency
  reads**, is missing; export records which section and goes on. Before this, a
  repository whose own sections existed raised through its dependency and ended
  the whole export: 2.36 (`6872332a1a15`) has no `EquipmentSets`, and
  `ItemRepo` depends on set membership.
- A dependency annotated `SomeRepo | None` is **optional**: built when its
  sections exist, `None` when not. `ItemRepo`'s set membership is optional, so
  an item exists before sets do.
- Measured on `6872332a1a15`: 275 repositories built, 60 absent (`Spelunky` 18,
  `Research` 11, `SpelunkUpg` 3, `EquipmentSets` 2, ...), `ItemRepo` built.
- The sweep was stopped after its 17th build and restarted on this code; the 8
  captures it took without repositories are rebuilt from their archived bundles.

**The bundle is `N.js` or `Z.js`.** *(The maintainer: "Old builds are Z.js", from
a different Stencyl exporter.)*
- Measured: the April 2021 and January 2023 asars hold only `Z.js`; October 2023
  holds `N.js`. The lookup tries `N.js` then `Z.js`, and an asar holding neither
  is refused. It used to be hashed whole as the bundle, which is what the
  question round's probe did to those two builds; read properly they are
  `5ed9f38993a6` and `155b0924eed0`, and still state no version.
- The extractor reads part of a `Z.js`: 129 sections (April 2021) and 186
  (January 2023) against 1.00's 297. The custom lists come through
  (`ItemToCraftNAME`, `CardStuff`, `RANDOlist`); the script definitions do not
  (`scripts.ItemDefinitions`, `MonsterDrops`).

**The older exporter is read beside the new one, and an `N.js` is untouched.**
*(The maintainer: "build the extractor for Z, it cannot interfere with the N
extractor".)*
- A `Z.js` guards every map write with Haxe's `__map_reserved`, an empty object
  renamed per build: `null != d.k ? m.setReserved("k", v) : m.h.k = v`. The
  object is found by that shape (`extract/old_exporter.py`) and bound to one
  whose every member is null, so the guard takes the plain write. Found by
  shape rather than by file name: the archive keeps the bundle's bytes, not
  what the asar called it.
- An `N.js` has no guard, binds nothing, and reads exactly as before: 1.22
  extracted with old and new code is byte-identical, 316 files.
- Measured: January 2023 extracts 224 sections (185 before), April 2021 157
  (128); both carry `scripts.ItemDefinitions` and `MonsterDrops`.
- **The sweep exports tolerantly.** `export_all(tolerant=True)` records a
  repository that raises and goes on; every other export still raises. January
  2023 exports 195 repositories (0 failed), April 2021 139 (2 failed:
  `RandoListRepo` lacks `vip_membership_star_talent`). `ItemRepo` is absent on
  both: its dependencies read `MapMainNPC` (2023) and `DungMobs` (2021).

**Builds before 1.00 are a local copy, never committed and never tested.**
*(The maintainer, 2026-10-02: "I don't think we should commit files pre 1.00,
this is just for my local copy"; a test over them "will take forever and never
change".)*
- They live in `archive-old/`, gitignored, an archive of their own: its
  `index.json` and `versions.toml` sit beside it, which `Archive` already gives
  any root other than the default. `archive/` keeps the 53 new-series captures.
- No archive test reads `archive-old/`; the tests that iterate captures read
  `archive/`.
- Measured: `archive/` 3.1 GB, 53 captures; `archive-old/` 6.8 GB, 167.
- **The sweep files each build itself**, by publication date against
  `RENUMBERED`: before it into `--old-archive-root` (default `archive-old/`),
  otherwise into `--archive-root`. A manifest either archive holds is not
  fetched again, and each archive is named in its own table. Measured: a dry
  run against both finds 3 to fetch -- the 2 Steam refuses and the 4 April 2021
  duplicate, whose bundle is recorded under 2 April's manifest.

**An item is built without the side tables its build predates.** *(The
maintainer: "Try both".)* `ItemSourceRepo`'s NPC quests, weekly boss, Flurbo and
skull shops, `SpecificItemRepo`'s card drop chances and keychain bonuses,
`ItemRepo`'s Slab order and `MapRepo`'s scenes are optional dependencies.
Measured: `ItemRepo` builds 1,770 items on January 2023 and 930 on April 2021,
where it was absent; 1.21 exports identically to `main`.

**A sweep counts a manifest as held when either the register or the version
table records it.** Measured: the table records 49 manifests, `index.json` 28 --
a re-capture without `--manifest` wrote `manifest: null` over the old value.
`capture` now keeps a recorded manifest and Steam build id when it is not given
new ones.

---

## archive-old/ read in place (Task 13)

Unnumbered: other workers are live, and the architect numbers at merge.

**`OLD_ARCHIVE_ROOT` is the main checkout's `archive-old/` from every checkout.**
The main checkout is found from a worktree's `.git` file (`gitdir: ...`) and that
directory's `commondir`, in plain Python. `IDLEON_OLD_ARCHIVE` overrides it,
named like `IDLEON_STEAM_USER`. Every other root stays with its own checkout.
No link and no copy: a junction followed by `git worktree remove --force`
destroyed the archive once, and `git worktree remove` deletes ignored files
without asking.

**A label's shape says which archive holds it; neither falls back to the
other.** *(The maintainer: "O will always map to archive-old"; dated labels
too.)* `O1.81` and a date before the renumbering's day, `2021-04-02`, are looked
up in `archive-old/` only; every other label in `archive/` only. A date on
2025-11-06 itself goes to `archive/`: the label cannot say which side of 18:01
the build fell. A scratch `--archive-root` has no old counterpart and is the
only archive asked.

**`extract` reads the capture's own pak where the archive holds one, for every
label.** *(The maintainer chose this over old builds only.)* The installed pak
names another build's assets. A capture with no pak (53 of `archive-old/`'s 167,
every dated build from 2021-04-02 to 2023-01-30) reads the installed one, said
on a line.

**`sweep` refuses to run from a worktree except as `--dry-run`.** `--names-only`
is refused: it rewrites `archive-old/versions.toml`. A dry run in a worktree with
nothing to fetch skips the naming pass, which writes.

**`export` of an old label is tolerant unless `--strict`.** The rule
`export_all`'s `tolerant` already states: a build years older than the
repositories records a repository that raises and writes the rest. Measured:
strict, 2021-04-02 exported nothing, stopped by `TalentLibraryVipRepo`.

---

## Closed, do not reopen

**37 / 71. The 93 historical bundles in the 3.0 tree are not back-filled.**
- Maintainer: *"All old bundles that before the current should not be archived."*
  Declined deliberately, not deferred. None of the 93 has a `default.pak`, so none
  could ever carry assets or hashes — which is why the Steam sweep, which gets
  both, replaced this route entirely.
- The four captures already present stay; nothing is deleted.

**36. mypy covers `store`, `logic` and `export`.** `tools/` is out because
`port.py` is a one-off generator MASTER_STATE puts out of scope.
