# The archive, the store and the blobs

What a capture holds, where it lives, and why. Read for anything touching `store/`, `archive/` or the pak.

Decision numbers are global across every file
in this directory, so they never collide and never need renumbering.


25. **Superseded in part by 50 -- the archive is no longer committed.** The
    half that stands is that the project is a git repository; the half that
    does not is that `archive/` is in it. Kept in full because the measurements
    are still the ones a future proposal to gzip would have to beat.

    **The archive is committed to git as raw JSON, not gzipped.** This is two
    decisions. First, the project becomes a git repository — it was not one, so
    the `.gitignore` was describing rules nothing enforced and the manifests it
    claims to preserve survived only because nobody deleted them. Second, the
    archive is stored uncompressed. The brief proposed gzip and argued it "keeps
    `git diff --stat` legible"; measured, that reasoning points the other way.
    Committing 1.18 then 1.19 cost 364 KB marginal as raw JSON against 572 KB
    gzipped, because consecutive builds are near-identical and git deltas them,
    while a gzip stream defeats delta compression and costs its full size
    forever. Raw is smaller in history *and* readable in a diff. The price is
    working-tree size — 7.8 MB per version rather than 869 KB — and that is
    accepted.

26. **The full keyed export is archived, not a per-row digest.** A digest halves
    the data artefact and can only say *which* rows changed. The values are the
    point of a changelog, and once Steam has overwritten the bundle they cannot
    be recovered, so the cheaper option is cheap in a way that cannot be undone.

27. **Labels stay manual (`--label 1.20`); `sha256` is the identity and the Steam
    buildid is recorded alongside.** The labels are for humans and match the
    wiki. They are explicitly not an ordering: `sections/` already holds `1.18`
    and `1.19` beside `2.28`, `2.32` and `2.35`, two numbering schemes in one
    directory. Capture order is the only usable ordering, which is what "compare
    to the last" means.

28. **`update` prints the report and writes the changelog page.** The
    comparison can always be re-run from the archive, but a report that only
    reaches the scrollback accumulates nothing. The page is now
    `generated/exported/<label>/changelog.md` and is not committed (decision 116).

29. **Every version is retained.** At 364 KB apiece, pruning would discard the one
    thing that cannot be regenerated to save an amount that does not matter.

30. **Asset images are kept in a content-addressed blob store, seeded with every
    image at the first capture.** The brief proposed archiving "the images that
    changed in this capture", and that does not work. Those bytes come from the
    *current* pak, so they are the *after* image; the *before* belongs to the
    previous version, whose pak Steam has overwritten. It would be present only
    if the previous capture happened to store the same asset, which requires the
    asset to have been redrawn in the patch before as well. The scheme would have
    produced after-only images while appearing to produce a comparison — the
    plausible-looking value the first principle forbids.

    What works instead: store every distinct image once under its content hash,
    which `_assets.json` already records for all 17,936 assets. Any version's
    bytes are then reachable from the hash in that version's manifest, so
    before/after works from the second capture onward. Measured on 1.19: 16,232
    distinct image blobs, 38.6 MB. That is a one-off seed; later captures store
    only blobs not seen before. PNGs are already deflated, so git cannot shrink
    it and the 38.6 MB is permanent. Per-patch churn is **not** measured — only
    one asset manifest has ever been captured — so the "a few hundred KB per
    patch" in the brief is an assumption. Measure it at the second capture and
    record the real figure here.

32. **The code is `store/`; the data is `archive/`.** The brief draws the archive
    at `archive/index.json`, `archive/<label>/` and `archive/blobs/`, and a Python
    package of the same name cannot share the directory. Renaming the data was the
    obvious alternative and was rejected: `archive/` is the path in the acceptance
    criteria and the one a human opens, while the package name is only ever typed
    in imports. `store/archive.py`, `store/blobs.py`, `store/capture.py` reads as
    "the store manages the archive", which is what it does.

33. **`data.json` is written with the project's own `compact()` encoder, and keyed
    by the category-relative path.** Two parts.

    On the encoder: measured by committing 1.18 then 1.19 into a throwaway
    repository and running `git gc --aggressive`, the marginal cost was 369,365
    bytes minified, 377,119 at `indent=1`, and 380,807 with `compact()`. So the
    readable form costs 11 KB per version over the unreadable one, against a
    working tree of 7.07 MB rather than 4.86 MB. `export/json_export.py` already
    argues the case for `compact()` -- "it keeps a version-to-version diff
    readable, which is the whole point of committing this output" -- and decision
    25 committed the archive for exactly that reason. Using a different encoder
    for the archive than for the export it mirrors would mean the two diff
    differently, which is the cost that actually matters.

    On the key: `Worlds/6/JadeUpgradeRepo`, not `JadeUpgradeRepo`. The stem alone
    loses the category, and `RepoDiff.category` wants it. Note that the existing
    `diff_exports` derived the category as `path.parent.name`, which is wrong for
    a nested one: `Misc/Equinox/DreamChallengeRepo.json` gave `Equinox` and
    dropped `Misc`. Nothing reads `RepoDiff.category` yet, so this was latent
    rather than live, but the archive would have baked it in. The relative path
    carries the whole category and splits back into the two fields exactly.

34. **Superseded in part by 50 -- the blobs are not committed.** The sharding
    and the verification stand and are what the code does.

    **Image blobs are committed, sharded two hex characters deep, and verified on
    every write.** 38.6 MiB of already-deflated PNGs that git cannot shrink and
    never releases. Keeping them out of git and gitignored was the alternative;
    it was rejected because the blobs are the one part of the archive that cannot
    be regenerated from anything, and a store that only exists in one working tree
    is one disk away from the loss decision 30 exists to prevent.

    Sharded because 16,232 files in one directory is unpleasant to list and
    nothing is gained by flatness. Verified because the manifest's hash is
    `sha256` truncated to 16 hex characters, and a store keyed on 64 bits that
    silently served the wrong image would be precisely the plausible-looking
    value the first principle forbids. Re-reading a present blob to confirm its
    bytes costs about 38 MB of reads per capture, which is nothing next to
    extraction.

35. **Superseded by 50.** The archive commit was made and then dropped; the
    repository holds one commit, the source.

    **Two commits: the source, then the archive.** The blob seed is 39 MB and the
    codebase is 15,000 lines; landing them together makes the first entry in
    `git log` a single undifferentiated import. No remote, and nothing pushed.

36. **mypy now covers `store`, `logic` and `export` as well.** `coding_style.md`
    claimed mypy ran over `logic`, `export` and `tools`; `pyproject.toml` listed
    only `extract`, `models`, `repos`, `cli.py` and `tests`, so three packages
    were escaping it. Measured: `logic` and `export` already pass, and `tools`
    fails on four errors, all in `tools/port.py`. The first two were added
    because they cost nothing and the standards document was already asserting
    it. `tools/` was left out because `port.py` is a one-off 3.0 port generator
    that MASTER_STATE puts out of scope, and fixing it here would be scope
    bought with someone else's budget.

37. **The five already-extracted versions are back-filled; the 93 historical
    bundles are not.** `archive capture` imports a version that is already in
    `sections/` and `exported/`, which is what puts 2.28, 2.32, 2.35, 1.18 and
    1.19 into the archive and gives `changelog` two entries to compare on the
    day it is written.

    What turned up while checking this: the "old bundles cannot be re-fetched"
    constraint is about *future* patches. `IdleonWikiBot3.0/codefiles/` and the
    `-master` copy hold **93 historical bundles** between them, from
    `idleon120.txt` dated May 2021 through `idleon2.52.txt` and on to
    `idleon1.04` .. `idleon1.19`. Bundle size is monotonic across them
    (2.52 at 44.6 MB, 1.04 at 45.0 MB, 1.19 at 47.75 MB), which both dates the
    renumber -- it happened after 2.52 -- and confirms that capture order for the
    five is 2.28, 2.32, 2.35, 1.18, 1.19, running backwards from label order.
    Back-filling all 93 is possible and will never be cheaper than now, but it is
    hours of pipeline, roughly 650 MB of working tree, and many old bundles will
    fail to build repositories against today's models. That is its own task, not
    a clause in this one. None of the 93 has a `default.pak`, so none of them can
    ever carry assets or hashes.

50. **The archive is local: `archive/` is gitignored.** the maintainer's decision, taken on
    2026-08-24 after the archive had been built, seeded and committed, and it
    reverses the storage half of 25, all of 34's first clause, and 35. The
    repository holds the code that captures a version and reads one back; the
    captures live on disk and nowhere else.

    **The reason, given 2026-08-25:** *"I dont think it belongs to be committed
    since the package generates all the data."* That is the argument the entry
    was missing, and it holds -- the repository is the thing that makes captures,
    so committing its output is committing a derived artefact.

    It also has a consequence the decision did not anticipate. If the reason to
    keep captures out of git is that they are generated, then what genuinely
    deserves keeping is the *input* they are generated from -- the bundle. See
    decision 71. What can be recorded is what the choice costs, measured rather
    than guessed:

    - The repository drops from 41.13 MiB packed to 300.79 KiB. All of that
      difference is the archive, and 38.6 MiB of it is the blob seed.
    - Each further version would have cost about 381 KB of history, because
      consecutive builds are near-identical and git deltas them.
    - `archive/` is now the only thing in the project with no second copy.
      `sections/` and `exported/` are gitignored too, but those rebuild from the
      installed game with two commands. A capture does not rebuild from
      anything: Steam overwrites the bundle in place, and `archive/blobs/` holds
      the only surviving copy of any art a later patch redraws. Losing the
      working tree loses the one thing the whole task exists to preserve, so the
      directory wants a backup that is not this machine.

    Two things fell out with it. `.gitattributes` is gone -- it existed only to
    stop `core.autocrlf` rewriting the archive's line endings on checkout, and
    nothing checks the archive out any more. The changelog pages stayed
    committed at the time -- small, human-readable, decision 28 untouched -- and
    stopped being so under decision 116.

66. **Every image blob in the archive is a gzip stream saved under a `.png`
    name.** Found 2026-08-25 after the maintainer reported that no PNG would open.

    Measured: **all 16,232 blobs** begin `1f 8b 08`, which is gzip, not
    `89 50 4e 47`. Decompressing one yields a valid 525x152 PNG, so nothing is
    lost -- but no image viewer can open any of them, and side-by-side art was
    the entire justification for the 38.6 MB store (decision 30).

    The cause is that `default.pak` stores its assets compressed and
    `Pak.read()` returns what is stored. The module already knew this for two
    files -- its docstrings say `resources.mbs` and `scenes.mbs` come back
    "still gzipped" -- and the knowledge was never applied to images.

    A second question falls out and is genuinely open: `extract/runner.py`
    hashes `pak.read(asset)`, so the content hash covers the *compressed* bytes.
    A future build that recompresses an unchanged image at a different setting
    would then report it as redrawn. Task 14 owns both.

70. **The archive stores the bundle, not what the bundle generates.** Settled
    2026-08-25, following straight from decision 50's reasoning -- if captures
    are kept out of git because the package generates them, then the thing worth
    keeping is the *input*.

    Measured, the input is also cheaper than its outputs. `N.js` is 23.5 MB and
    gzips **5.5:1 to 4.2 MB**; the manifest, rules and data it generates are
    7.8 MB raw per version. So a bundle is smaller than the artefacts it
    produces, and it produces them -- the reverse is impossible.

    What a capture holds from now on:

    - `bundles/<label>.js.gz` -- 4.2 MB, regenerates the manifest, the rules and
      the data whenever they are wanted
    - `blobs/` -- images, kept because a bundle **cannot** regenerate them. They
      need `default.pak`, which is 41 MB, does not compress, and is only ever
      available for the currently installed build.

    The derived JSON is dropped for new captures. `changelog` extracts from the
    archived bundle when it needs artefacts that are not on disk.

    **The four existing historical captures are grandfathered.** 2.28, 2.32, 2.35
    and 1.18 came from codefiles and have no bundle archived, so they keep their
    derived JSON -- it is all they have. The archive is therefore mixed by
    design, which is exactly the case decision 36's "a capture records what it
    lacks" was written for.

71. **Only archive from here forward. The 93 historical bundles are not
    back-filled, and Task 13 is cancelled.** The maintainer, 2026-08-25: *"All
    old bundles that before the current should not be archived. We should only
    archive from now on."*

    The four captures already in the archive stay -- they cost about 30 MB, they
    are already there, and 1.18 is the only thing 1.19 can currently be compared
    against. Nothing is deleted; nothing more is added.

    This closes decision 37's "possible and never cheaper than now" as
    deliberately declined rather than deferred. The bundles remain on disk in the
    3.0 tree if that is ever revisited, and decision 70 makes revisiting cheap --
    it would be a copy-and-compress rather than 93 pipeline runs.

85. **The archive keeps the game's raw inputs: every `N.js` and every
    `default.pak`.** The maintainer, 2026-08-26: *"we need to save all n.js files
    and all pak files to disk somewhere so we can reference back to them."*

    This completes decision 70, which kept the bundle and reasoned that images
    had to stay as blobs because *"a bundle cannot regenerate them -- they need
    `default.pak`"*. Keeping the pak removes that exception: with both inputs
    archived, everything the game ships is reproducible.

    Measured on build 24933264:

    | | Size |
    | --- | ---: |
    | `N.js` gzipped | 4.2 MB (5.5:1) |
    | `default.pak` | **41.4 MB**, and gzip returns 1.03:1 -- its contents are already compressed, so it is stored raw |
    | Per capture | **~45.6 MB** |

    Roughly 550 MB a year at a dozen patches. Both live under `archive/`, as
    `bundles/` and `paks/`, so one directory holds everything irreplaceable.
    `default.pak` is not a loose file -- it is inside `app.asar` at
    `distBuild/static/game/lib/default.pak`, and `extract/pak.py` already reads
    it from there.

86. **`blobs/` is demoted from archive to cache.** It held images because they
    were otherwise unrecoverable. With the paks kept they are recoverable, so the
    38.6 MB store is no longer the only copy of anything and storing the art
    twice buys nothing.

    It stays as a *cache* rather than being deleted: a changelog showing tens of
    redrawn images should not open a 41 MB pak and seek for each one. But it is
    now regenerable, may be deleted freely, and belongs outside `archive/` with
    the other derived data.

    **This retires most of Task 14.** That task existed to migrate 16,232 blobs
    that were gzip streams saved as `.png`. A cache is not migrated, it is
    rebuilt -- and a rebuild is correct by construction. What survives is the
    decompression itself, and the open question of whether the content hash
    should cover the packed bytes or the image, which the asset diff still
    depends on. Both fold into Task 16.

87. **Every pak is kept.** Not a rolling window. The point is being able to refer
    back, and a pruned pak cannot be re-fetched any more than a pruned bundle
    can. Pruning was also measured to save little in practice: this patch redrew
    153 files and added 375, so consecutive paks differ every time and none would
    be skipped as identical.

88. **The label is data, not a filename. Store by hash; keep a hash-to-version
    table.** The maintainer, 2026-08-26: *"we should have a table of its hash to
    version number since that may change, the developer is inconsistent."*

    Decision 27 already said `sha256` is the identity and the label is an
    annotation. **The implementation did not honour it.** A capture goes to
    `archive/<label>/`, so the label became a directory name -- which makes it
    identity in practice. The consequences showed up the first time a label
    needed changing:

    - There is **no way to relabel a capture**. `--force` replaces *by label*
      (`store/capture.py:146`), so re-running under a new name leaves two entries
      for one bundle rather than renaming one.
    - There is **no way to remove a capture** either. Undoing a mislabelled
      capture on 2026-08-26 meant editing `index.json` by hand and deleting a
      directory inside the one place with no second copy.

    So: name stored files by short hash -- `bundles/25daf0ee63c5.js.gz`,
    `paks/25daf0ee63c5.pak` -- and keep the label in a hand-maintained
    `overrides/versions.toml` keyed by `sha256`, beside the Steam build id.
    Relabelling then edits one line and touches no archived bytes, which is what
    decision 27 always implied.

    The table is also the record of the game's own inconsistency, which is why
    the maintainer asked for it: `1.19` and `1.20` sit beside `2.28`, `2.32` and
    `2.35` in the same archive, and the numbering ran forwards then restarted.
    A hash never has that problem.

    `archive` also needs `relabel` and `forget` commands, so neither operation is
    a hand-edit again. Both fold into Task 16.


90. **A capture is what our code produced at the time. Old ones are re-derived
    from the archived inputs when a comparison needs it.** The maintainer,
    2026-08-26: *"should be at the time, we can regenerate old ones via the
    stored Ns and paks."*

    The question came from a real defect. Comparing 1.19 to 1.20 reported
    `CardRepo: +1 ~272` with `category: null -> Blunder Hills`. The game did not
    change 272 cards; Task 09 added `category` and `order` to the card model
    *after* 1.19 was archived, so the diff compared an artefact built by old
    models against one built by new ones. Every model change we make will do this
    to the next changelog. Decision 52 named this shape once for the logic
    output, as a one-time boundary; for data it recurs on every model change.

    Two answers were possible and the maintainer chose the first:

    - **At-the-time** — an archived artefact is a historical record and is never
      rewritten. Honest about what we knew when. Poisons cross-code-change diffs
      until the older side is re-derived.
    - **Normalised** — rewrite old artefacts whenever the models change. Clean
      diffs, but the archive stops recording anything about our own history and
      every rewrite touches the one directory with no second copy.

    So the archived artefact is immutable, and **the fix for a poisoned diff is
    re-derivation, not rewriting**: extract the older capture's archived bundle
    and pak with today's code, into the cache outside `archive/`, and compare
    that. This is the same extract-on-demand path Task 16 already builds for
    inputs-only captures -- it gains a second reason to run and an explicit
    trigger, rather than only firing when an artefact is absent.

    **A report must say which it did.** A diff of two at-the-time artefacts and a
    diff of two re-derived ones answer different questions -- "what changed
    between these two builds as we saw them" versus "what changed in the game" --
    and a reader who cannot tell which they are holding will read our own model
    changes as the game's. That is exactly the mistake this decision came from.

    **This only works forwards.** Measured 2026-08-26: no bundle or pak is
    archived for any capture. Steam has overwritten 1.19, so 1.19 can never be
    re-derived -- only re-exported from the surviving `sections/1.19/`, which is
    itself old-code output for the extraction half. 1.20's bundle is still
    installed and can be back-filled the moment Task 16 lands. Every patch until
    then is another capture that can never be re-derived, which is the argument
    for running Task 16 next.

    **Settled 2026-08-26, with the maintainer:**

    - **Re-derivation is explicit**, never automatic on a detected mismatch. A
      report that silently changes what it means is how this defect was missed.
    - **Inputs are archived on every capture**, without asking. Re-deriving an
      old capture is the maintainer's call, made when a comparison needs it.
    - **1.19's `data.json` was re-derived by hand**, before the machinery to do
      it properly exists, because the maintainer asked and the comparison it
      poisons is the current one. Recorded in `archive/1.19/PROVENANCE.md`.

      Measured: **61 repositories → 68**, **23,998 rows → 27,204**, and
      `CardRepo: +1 ~272` became `CardRepo: +1`. The whole data report went from
      an unreadable wall to *"15 of 68 repositories changed"*, which is what a
      patch actually looks like.

      **Only `data.json` could be brought forward.** Export runs from
      `sections/`, so it needs no bundle. Deciphering and extraction both read
      the bundle, which Steam has overwritten -- so 1.19's `rules.json`,
      `assets.json` and `manifest.json` are frozen as old-code output forever.
      1.19 is the last capture that will have that problem.

91. **Hash the packed bytes *and* the image.** The maintainer, 2026-08-26:
    *"hash both"*. Task 16's third option.

    `extract/assets_pass.py` hashes what `Pak.read()` returns, which is the
    stored, compressed bytes -- so the content hash covers the file, not the
    picture. A build that recompresses an unchanged image at a different setting
    would report a redraw that never happened.

    The packed hash stays the identity, so no archived `_assets.json` changes and
    decision 52's one-time boundary is not triggered. The image hash goes beside
    it, and the asset diff gains the distinction that matters to a reader: did
    the **file** change, or did the **picture** change. Neither hash alone can
    answer that.

92. **The blob store is a cache and may live anywhere; images are also exported
    under their human-readable names.** The maintainer, 2026-08-26: *"blobs can
    live anywhere, but should be exported. We also need to export them in their
    human readable names, it should be git ignored."*

    Two separate things, and the distinction is the point:

    - The **store** is content-addressed by hash, deduplicated across versions,
      and exists so that art a patch has since redrawn is still readable. It is a
      cache once the paks are archived (decision 86), so its location is free.
    - The **export** is a per-version directory of ordinary `.png` files named
      the way a person would name them, for looking at and for the wiki. It is
      derived, so it is gitignored like the rest of `exported/`.

    A hash-named file is unusable by a human and a name-keyed directory cannot
    deduplicate or survive a rename, so neither replaces the other.

    Open, and for the worker to answer with evidence: **only 27.3% of assets are
    named.** What the other 72.7% are called in the export is a real question --
    their pak path is the obvious fallback and it is at least unique.

93. **The hash-to-version table lists only captures that have a hash.** The
    maintainer, 2026-08-26: *"ignore the ones without a hash"*. `2.28`, `2.32`
    and `2.35` came from 3.0's codefiles; they keep their directories and their
    derived JSON under decision 71, but they get no row in
    `overrides/versions.toml`. A table keyed by hash does not get a null key.

96. **The format version is a separate counter, stamped into every capture.**
    This replaces the commit-hash proposal the maintainer was unsure about on
    2026-08-26, and closes that question.

    A commit hash says the code differed. It cannot say whether it differed *in a
    way that matters*, and most commits do not touch models -- so it produces
    mostly false alarms. A format version says exactly the thing worth knowing:
    **did the shape of the exported data change.**

    - It is an integer in `pyproject.toml`, bumped by any task whose export
      changes shape, independently of the release version (decision 95). A patch
      release can bump it; most minor releases will not.
    - It is written into each capture's `index.json` entry at capture time.
    - **A comparison between two captures with different format versions says so**
      and points at re-derivation (decision 90), instead of reporting our own
      models as the game's.

    Task 09 would have bumped it, and that is the case this exists for: adding
    `category` and `order` to the card model turned the 1.19 -> 1.20 report into
    `CardRepo: +1 ~272` when the game had changed one card.

    **Measured, not judged.** A worker asked to assess its own blast radius will
    under-call it. The check is mechanical: export the same capture with the old
    code and the new, compare the keys present. Different keys, bump.

    **Every existing capture is stamped 0**, meaning *provenance unknown,
    re-derive before comparing across the boundary*. That includes 1.19, whose
    `data.json` was re-derived by hand but whose other three artefacts never can
    be -- stamping it `1` would claim a wholeness it does not have, and
    `archive/1.19/PROVENANCE.md` remains the precise record.

    The first capture stamped `1` is the next one taken. That comparison is both
    the first the tool will flag and the first that can actually be fixed,
    because 1.20's bundle and pak are archived.

97. **A capture holds both the inputs and the derived artefacts.** The
    maintainer, 2026-08-26, answering the contradiction Task 16 found between
    decision 70's *"the derived JSON is dropped for new captures"* and decision
    90's *"a capture is what our code produced at the time"*.

    Those two cannot both hold. An inputs-only capture has **no** at-the-time
    artefact, so every comparison touching it is re-derived by today's code --
    which is precisely the *normalised* mode decision 90 rejected -- and
    decision 96's `formatVersion`, stamped at capture, would describe nothing
    that was ever written.

    Measured, the honest option is also the cheap one: 1.20's four derived JSONs
    are **12,343,765 bytes** against **47,938,144** of inputs, so keeping them
    costs **+25.7%** on a capture that was already accepted at 45.6 MB. Decision
    70's arithmetic -- *"a bundle is smaller than the artefacts it produces"* --
    was right and is not the question; the question is whether the artefacts are
    worth their 26%, and the answer is that they are the only record of what we
    saw at the time.

    So decision 70's storage clause is superseded: a capture stores
    `bundles/<hash>.js.gz`, `paks/<hash>.pak`, **and** the four derived JSONs.
    The inputs are what make re-derivation possible; the artefacts are what make
    "at-the-time" mean anything.

98. **`archive/blobs/` is frozen, not migrated and not deleted. The cache is a
    separate store holding decompressed images.** The maintainer, 2026-08-26.

    Decision 86 demoted the blob store to a cache on the grounds that *"with the
    paks kept they are recoverable"*. Measured while implementing Task 16, that
    is not yet true. Only 1.20's pak is archived -- Steam overwrote 1.19's before
    the task ran -- and **76 blobs totalling 2,531,807 bytes are referenced by
    1.19 and by nothing else.** They are the *before* half of redrawn art, which
    is the exact thing decision 30 built the store for. Deleting the directory
    would destroy them permanently.

    So `archive/blobs/` keeps the treatment decision 71 gives 2.28's derived
    JSON: grandfathered. Nothing writes to it again, nothing is removed from it,
    and it is the image store for every capture up to and including 1.20.

    The new cache lives at `cache/blobs/`, holds **decompressed** bytes, and is
    seeded once by decompressing what `archive/blobs/` already has. That seeding
    is lossless and fully verifiable: the archived filename is the packed hash,
    so the packed bytes are checked *before* decompression and the picture is
    checked by decoding its IHDR after. Rebuilding rather than migrating (the
    brief's instruction) still holds for everything from 1.21 on, where a pak
    exists; the seed is what covers the captures where one does not.

99. **The image export is keyed on the display name, disambiguated by the
    internal name.** The maintainer, 2026-08-26, closing the question decision 92
    left to the worker.

    Measured on 1.20, which is what settled it: a display name is **not** a
    unique key. **352 display names are shared by 1,566 images**; `DONTFILL`
    alone covers 278 and `NPCs` 121. The bare internal filename *is* unique --
    **0 collisions across all 17,440 images** -- and every image is a `.png`.

    So the export writes `<displayName>.png`, and on collision
    `<displayName> (<internalName>).png`, which is unique by construction because
    the internal name is. The **76.1% with no display name fall back to the
    internal name alone** -- it is unique, it is what the game's own code calls
    the file, and it is the honest answer where decision 22 forbids inventing a
    better-looking one.

    Mirroring the pak path was the obvious alternative and was rejected for
    being no more readable than today: **16,477 of 17,440 images live in
    `assets/data`**, so the mirror is one flat directory either way, just with
    longer paths.

100. **`capture` writes the version table's row; the table is hand-maintained
     from then on.** The maintainer, 2026-08-26.

     Decision 88 called `overrides/versions.toml` hand-maintained, which sits
     awkwardly with `capture --label 1.21` already being handed the label. If
     capture recorded nothing, patch day would stop being one command: `update`
     would produce a changelog headed by a bare hash until somebody added a row.

     So capture appends the row when the hash has none, `archive relabel`
     rewrites it, and a human edits it freely thereafter. This is the only file
     in `overrides/` that anything writes, so its header comment says so --
     otherwise the next worker reads the directory's convention and assumes the
     file is safe to regenerate.

101. **`archive forget` never deletes an archived input unless asked.** Taken
     while implementing Task 16, and recorded because the asymmetry is the whole
     point of the command.

     `forget` exists so that undoing a mislabelled capture is not a hand-edit
     inside the one directory with no second copy. But a register entry and a
     derived directory are both regenerable -- from the archived bundle, which
     is what decision 97 keeps them for -- while `bundles/<hash>.js.gz` and
     `paks/<hash>.pak` are regenerable from nothing at all once Steam has moved
     on.

     So `forget` removes the entry and the derived directory, prints where the
     inputs are, and leaves them. `--inputs` deletes those too, and is a
     separate word someone has to type on purpose.

123. **The image export is one directory per family, threshold two, leftovers in
     `_loose/`.** The maintainer, 2026-08-26, on the fly. Extends decision 99,
     which settled what a file is *called* and left 17,440 of them in one
     directory.

     Measured on 1.20a first, because the obvious reading is wrong: there are
     **3,284 families and 2,377 of them have exactly one member**, so a directory
     per family would be 2,377 folders holding one picture -- a worse flat
     directory, not a better one. At two, 907 directories hold 13,118 images.

     **Deliberately not `MIN_MEMBERS = 8`**, which the family tool uses. That
     number answers "is this family a rendered table worth binding?"; this one
     answers "is this a useful folder?". Reusing it would look like consistency
     and would leave 6,441 images -- 37% -- still loose.

     `_loose/` takes the 1,945 with no trailing number and every family of one.
     Underscored like `_assets.json`: not one of the game's own names. It keeps
     `images/` to directories only rather than mixing 4,322 files among 907
     folders; measured after, the top level is 908 entries and no loose files.

     **Filenames are unchanged and uniqueness stays global.** Per-directory
     uniqueness would drop most of the 1,572 disambiguating suffixes and read
     better, but a picture's name would then depend on how many siblings it
     happens to have. Verified: 17,440 written, 0 skipped, 17,440 distinct
     basenames.

     A family whose every picture fails to read leaves no directory. An empty
     folder named for a family reads as "exported, nothing in it", which is
     indistinguishable from a family the game does not ship.

     The rule splitting `Ccards27` into a family and an index was written out
     three times -- repository, family tool, and nearly a third time here. It is
     now `models/misc/asset.py:split_family`, beside the two fields it fills in.

124. **A family sits inside a group, clustered automatically and overridable by
     hand.** The maintainer, 2026-08-26, immediately after decision 123: the 907
     family directories should themselves be grouped, "all the cards in one
     subfolder, the aBrew as well".

     ``images/<group>/<family>/<file>.png``. Top level goes **907 -> 362**, and
     no files sit among the folders.

     **Clustering** gives the default: families sharing a leading camel-case word
     are one group. 88 groups over 626 families, with no input from anybody --
     which is what makes ``aBrew`` work on the day it lands. Three splitting
     rules were each measured wrong first: a run of capitals is one word
     (``UIAnvil`` is not ``U``+``I``+``Anvil``), a lone lowercase letter joins the
     word after it (or the game's whole ``aBrew``/``bBar``/``cFood``/``dCard``
     vocabulary collapses into four single-letter folders), and a one-word family
     has no group.

     **A group whose name comes out under three characters is discarded**, and
     its families stay at the top level. Twelve of a hundred clusters go this way
     -- ``2``, ``U``, ``M``, ``B``, ``S``, ``R``. A folder called ``2`` is
     decision 22 in a new place: worse than no folder, because it looks like an
     answer.

     **An override wins wherever one is written**, not merely where clustering
     had no opinion -- the entries worth writing are the ones the automatic
     answer gets wrong. `overrides/asset_groups.toml` is what reaches the cards:
     ``CardsA``-``CardsZ``, ``2CardsA``-``2CardsZ`` and ``Ccards`` are one thing
     to a reader and *nothing in those names says so*, so no rule that grouped
     them would avoid grouping everything else beginning with a digit.

     That file is the one override here that **needs no evidence**, and the
     reason is worth keeping: a family binding claims the game's data says
     something and can be wrong about the game; a group claims only that you
     would rather look for these pictures in one place, and can only be wrong
     about what is useful.

     Eight directories are a group *and* a family -- ``Dung/`` holds ``Dung0.png``
     beside ``Dung/DungCredits/``. That is the reading a person wants and it
     cannot collide, since a family is a directory and a picture keeps its
     extension, but it arises from two rules meeting and neither mentions it, so
     it is pinned by a test.

     Verified on 1.20a: 17,440 written, 0 skipped, 17,440 distinct basenames, max
     depth 3. Filenames are untouched -- the layout moves files, it never
     renames one.

125. **The repository that accounts for a picture decides its folder.** The
     maintainer, 2026-08-26: *"I want all items in one folder... same with
     enemies. Use the repo to determine the folders."* Sits above decision 124's
     clustering, which now only decides for pictures no repository accounts for.

     `VersionEntry.asset_categories()`, three routes, all read from the archived
     export so it answers for a capture whose sections are long gone:

     | Route | Images | Folder |
     | --- | ---: | --- |
     | the filename **is** an item's internal name | 2,412 | `Item/` |
     | the filename is a **monster's** registration key | 112 | `Enemies/` |
     | the family has a confirmed binding | 1,427 | that repo's category |

     **3,951 of 17,440**, and that ceiling is the thing to know: 76% of the
     game's pictures have no repository behind them at all. It ships far more art
     than it ships data about, and a category invented for the rest would be a
     guess.

     Item beats monster where both apply -- 73 filenames are both, which is
     decision 117's 52 ids again -- and it is a priority rather than a tiebreak:
     it is the order `AssetRepo` already names in, and the picture the item route
     named is the item's icon.

     A categorised picture with no family is no longer loose: `Copper.png` goes to
     `Item/`, not `_loose/`. Top level 907 -> 362 -> **309**.

126. **Two naming routes added to `AssetRepo`, and the 1x copies are dropped from
     the export.** The maintainer, 2026-08-26: *"there are a bunch of unnamed
     files that are 100% in repos"*, then *"we can ignore the 1x, we only care
     about the standard"*.

     **Monster is the missing route.** `AssetRepo` had four, and none of them was
     the other half of the game's two id namespaces -- so `Boss2A.png`,
     `Bandit_Bob.png` and 75 more sat unnamed while `MonsterRepo` held their
     names all along. `Boss2A` is Efaunt. Measured exhaustively first: **78** of
     the 13,234 unnamed image stems are an exact key in any repository, and 77 of
     them are monsters. Naming: 4,978 -> **5,055**.

     **The 1x copies are 2,244 images and stay unnamed**, because they are not
     wanted. A `Scale` route naming `Copper_x1` after `Copper` was built and
     removed on the maintainer's word; the export skips them instead, which is
     the larger win -- 17,440 files exported becomes **15,196**.

     They stay in the **catalogue**, and that split is the point. `_assets.json`
     and `AssetRepo` are the complete inventory the asset diff reads to say what
     a patch redrew, so dropping a 1x copy there would make a redrawn one
     invisible; dropping it from the export only means nobody scrolls past a
     second copy of every picture. The count is printed, never silent.

     **A name added here reaches the images at the next capture, not now.**
     `images` reads the archived capture's own names, which is right -- it is
     exporting that capture's art -- but it means the 77 monster names show as
     internal names until 1.20a is captured again.

127. **The image export writes `_index.json`, and reconciles by file rather than
     by arithmetic.** Task 18, 2026-08-26.

     The brief opened on 631 sprite atlases "catalogued and not exported".
     Measured: they *are* exported. `assets/graphics/1x/` holds 962 images on
     1.20a, 631 of them carry a Stencyl resource name, and those 631 are written
     under it -- `background-228-0.png` is `Beach.png`. 630 of the 631 were found
     on disk by hand; the last is a name that sanitises.

     So nothing was lost and the report was still wrong. `written 15,196,
     skipped 0` reconciles against `17,440 - 2,244` by arithmetic, and a count
     that reconciles while a person cannot find a file is measuring the wrong
     thing: the export renames, and renaming is exactly what an inventory count
     cannot see.

     `images/_index.json` records, per catalogued image, where it went or why it
     did not -- `written`, `excluded` (the 1x copies), `skipped` (with the
     reason). `ImageExport.render()` then checks the three cover every
     catalogued id exactly once and **raises if they do not**, rather than
     printing a total. Underscored like `_loose/`: not one of the game's names.

     1.5 MB of JSON in a gitignored tree, against the question "where did this
     picture go" being unanswerable. The alternative -- printing more numbers --
     is what already failed.

128. **A repository row's own category is a folder, and everything with no
     repository behind it goes to `_other/`.** The maintainer, 2026-08-26:
     *"the repo based categories in the images/ folder then an `_other/`
     subfolder to contain all the other images, as the images we really care
     about are tied to repos."* Extends decision 125, which put the repository
     above the family but left the other 73% at the top level.

     `images/Cards/Blunder Hills/Green Mushroom Card.png`,
     `images/Item/CardsA/CardsA0.png`, `images/_other/aBrew/aBrewBar/...`,
     `images/_other/_loose/Beach.png`.

     **A row category replaces the family folder rather than nesting above it.**
     The card sets are the grouping a reader wants; `Cards/Blunder Hills/CardsA/`
     subdivides a set by the spelling of the filename, which is the thing this
     whole task is inverting. Where no row category applies, the family folder
     stays exactly as decisions 123-124 left it.

     Only a binding with a `key` template can be resolved to a row from the
     archived keyed export, so only those contribute a row category. An offset
     binding indexes `as_list`, which includes placeholders the keyed export
     drops -- resolving one from `data.json` would be off by however many
     placeholders precede it, and a picture filed under the wrong set is worse
     than one filed under none.

     Measured after building: `images/` is **8 top-level entries**, down from
     309. 3,658 of 14,914 exported pictures sit in a repository-derived folder,
     so `_other/` takes **11,256 -- 75%**. That ceiling is the point of the
     naming sweep, not a defect to hide.

     Two row categories are live, both the maintainer's, both mid-task:

     * a card takes its **set** -- `Cards/Blunder Hills/`;
     * an item takes its own **`Type`** -- `Item/Helmet/`, `Item/Boost Food/`,
       `Item/Monster Drop/`. *"Item categories should be by their nice type
       field, if it exists."* It is nice: 2,458 items carry it, already
       title-cased and already the words a player uses, and it turns `Item/`
       from 2,119 files in one folder into **111 readable ones with nothing
       loose among them**. An item with no `Type` stays in `Item/` itself
       rather than being given an invented folder.

140. **The archive is committed.** The maintainer, 2026-08-28, after it was
     destroyed. Decision 50 kept it out of git on the reasoning that *"the
     package generates all the data"*. Decisions 70 and 85 retired that reasoning
     when the archive became the game's own **inputs** — and nobody retired the
     rule.

     What it cost: a junction from a throwaway git worktree pointed at
     `archive/`, and `git worktree remove --force` followed it. Seven captures,
     both archived bundles, both paks, and 16,646 blobs. Only the installed build
     survived, because Steam still had it.

     **1.19 is gone permanently** — its bundle was overwritten before Task 16
     archived inputs, which is precisely the scenario Task 16 existed to prevent,
     and did prevent for 1.20a.

     So: `archive/` is tracked — index, inputs and derived artefacts.
     `archive/blobs/` stays ignored, being a cache (86) that is frozen (98) and
     rebuildable from the paks now committed beside it.

     **Cost: about 48 MB per capture, and git never forgets.** Roughly 575 MB a
     year at a dozen patches; the pak does not compress. Git LFS is the
     conventional answer if that becomes uncomfortable, and the time to decide is
     before there are ten of them.

141. **`generated/exported/latest/` is committed, and `update` overwrites it.**
     The maintainer, 2026-08-28.

     One directory rather than one per version. A `git diff` on it is exactly
     what a patch changed to the game's data, and history holds every previous
     state without the working tree growing a folder per capture.

     **It is cheaper than it looks.** 712 files, 54 MB — `ts/` 24, `repo/` 15,
     `list/` 14, `logic/` 1.4 — but it is JSON and TypeScript, which git deltas
     well between builds. A patch costs roughly what it changed, unlike
     `archive/paks/`, which does not compress at all and costs 43 MB every time.

     `images/` is excluded: 15,000 PNGs that delta badly and rebuild from the
     archived pak on demand.

     The `.gitignore` spells the contents out rather than the directory —
     `generated/*` then `!generated/exported/` then `generated/exported/*` then
     `!generated/exported/latest/` — because git will not descend into an
     excluded directory to find a re-included child. Writing `generated/` and a
     negation below it silently matches nothing.

     **This is not a substitute for decision 140.** `latest/` holds what the
     code produced; `archive/` holds what the game shipped. Only the second is
     unrecoverable when Steam overwrites a build.

168. **Tests that need a real capture ask the archive for the newest one; none
     is allowed to name a label.** Task 31, 2026-08-28, the direct fallout of
     decision 140's loss.

     Thirty tests across six files called `Version("1.19")` -- or a module
     constant `VERSION = "1.19"` -- reading the real, installed corpus rather
     than a fixture. When 1.19 was destroyed, all thirty went red at once,
     with the identical `FileNotFoundError`: a lost capture and a lost
     *label* were the same event, because the label was written into the
     test file rather than asked of anything.

     `tests/conftest.py:newest_capture_label` is a session-scoped fixture
     returning `Archive().entries()[-1].label` -- the same route `archive
     list` and the changelog use to find the latest capture, so the suite and
     the CLI agree on what "newest" means by construction rather than by two
     people remembering the same rule. `tests/test_export.py:_archived_labels`
     does the equivalent for the one test that parametrizes over every
     capture rather than just the newest -- a plain function, not a fixture,
     because `pytest.mark.parametrize` needs its values at collection time.

     **Every pinned number was re-measured against 1.20a, not adjusted to
     pass.** All of them still held: 1.20a's World 6 tables (`JadeUpgradeRepo`
     50, `MarketInfoRepo` 16, `NinjaUpgradeRepo` 29, `SeedInfoRepo` 7,
     `SummonUnitRepo` 8, `SummonUpgradeRepo` 82) and the specific field values
     tested alongside them (`seed_id`, `cost_exponent`, "Another Slot"
     appearing twice, and the rest) are unchanged from 1.19 -- World 6 itself
     did not change between the two captures. No test needed a new number,
     and none was weakened to get there.

     **No test needed the two-capture skip.** Everything that named `"1.19"`
     alongside `"1.20"` elsewhere in the suite turned out to be either
     argument-parsing checks (`build_parser().parse_args(...)`, never touching
     a real capture) or synthetic fixtures building their own scratch
     `Archive`/`Version` under `tmp_path` -- decision 140's loss cost the
     suite thirty single-capture tests and zero real comparisons.

     The suite went from 4 failed / 1652 passed / 26 errors to **1681 passed,
     17 skipped** (pre-existing, unrelated to this task) -- one fewer test
     than the prior green baseline's 1698, because
     `test_every_registered_repository_builds` now parametrizes over the
     archive's one capture instead of two hard-coded labels, and will grow
     back to two the day a second capture is archived.

## Task 32's decisions, awaiting numbers

Task 32, 2026-08-28. Decision 85 said a lost bundle cannot be re-fetched. This
is the task that tested it, after the archive was destroyed and left holding one
capture.

**The depot cache was not empty, and the brief said it was.** The brief reported
"the local depot cache is empty, so nothing is recoverable without asking
Steam". Measured: the *library's* `steamapps/depotcache` is empty, and **Steam's
own cache, beside the client, held 667 manifests -- two of them for depot
1476971.** One is the installed build; the other,
`1658369253347520411`, is a build this machine no longer has, and its manifest
id is what a download is asked for by.

| | gid | created | size | chunks |
| --- | --- | --- | ---: | ---: |
| older | `1658369253347520411` | 2026-08-25 17:10 UTC | 321,593,008 | 462 |
| installed | `7476548045608738099` | 2026-08-25 23:28 UTC | 321,593,379 | 463 |

Six hours and nineteen minutes apart, 371 bytes and one chunk different: two
builds, certainly. **Which build the older one is cannot be read from the
manifest** -- it carries no version -- so it is reported as a manifest id and
nothing more. The hash decides, after a download.

**`store/recover.py` finds manifest ids; it never fetches one.** The fetch is
`download_depot` in the Steam client's own console, against the session already
logged in there: nothing installed, no credential typed anywhere new. A
third-party downloader was offered and dropped for that reason. So the command
is stated and never run, which is decision 153's shape applied where the risk is
somebody's Steam account rather than the archive.

**Five integers are read out of the manifest positionally, and a message shaped
differently is skipped rather than guessed at.** The alternative is a generated
protobuf dependency for a depot id, a gid, a timestamp, a size and a chunk
count.

**A build states its own version, and a capture checks it.** `RANDOlist` carries
the release banner and the banner names the version -- `Summer_Event_v1.19`,
`Royal_Guardian_v1.20`. Nobody had looked. It is the third name a build has,
after the hash that identifies it and the Steam build id that finds it in the
store, and the only one that can contradict a label somebody typed -- which is
what a recovered build needs, having nothing but a filename otherwise.

Found by the shape `_v<major>.<minor>`, **never by index**: it sits at row 61 of
115 today and moves whenever the developer adds a row. Verified on the installed
build, where exactly one row matches. It gives the release and not the hotfix,
so `1.20a`'s bundle states `v1.20` and correctly.

`capture()` refuses a label the build contradicts, because the archive is
committed and has no second copy. A build whose data names no version is
captured and reported: an absence is not a disagreement.

**`PatchNotesInfo` is not the source.** Twenty rows ending at V1.00, a
historical list not updated per patch. It is the obvious place to look and it is
the wrong one.

**A capture's label is `<release>`, then `a`, `b`, `c`.** The maintainer,
2026-08-28: the first build of a release carries no letter and every one after
takes the next. All seven labels the table held already fit, and `1.20` already
had exactly `['', 'a']`, so this writes down what was being done.

The **shape** is enforced wherever a label is recorded -- `1.20A`, `1.20a1` and
`1.21-hotfix` are refused, and refused rather than corrected, because a label is
a person's word for a build and lower-casing it quietly decides something they
may not have meant. The **sequence** is offered by `next_label` and *not*
enforced: the archive lost six of seven captures, so `1.20a` is held while
`1.20` is not, and requiring the un-lettered build to exist first would refuse a
correct label on the grounds that the first build was destroyed.

**A build nobody can name with certainty is captured under its hash, and the
version table gets no row.** The maintainer, 2026-08-28, sweeping the recovered
builds. `capture(label=None)` writes the capture under its short hash and adds
nothing to `versions.toml`; `VersionEntry.from_json` already fell back to the
short hash, so the reading side needed no change and an unlabelled capture shows
as `25daf0ee63c5`.

The table then means exactly one thing -- **a person has said what this build is
called** -- and a hash is not a person saying anything. `archive relabel`
promotes it once the name is known. A row carrying the hash as its own label was
rejected for putting a hash in the field decision 88 separated from one, and
`label_of()` would have started returning hashes to callers expecting `1.20`.

The stated version is still read and reported for an unlabelled capture, because
it is the evidence that decides what to relabel it to. There is simply no label
for it to contradict.

**The sweep runs oldest to newest, and that order is what names the builds.**
The maintainer's insight, and it closes a gap `RANDOlist` alone cannot: a build
states its *release* and not its hotfix, so `1.20` and `1.20a` both say `v1.20`.
Going in order supplies the rest -- the first build stating a release **is** that
release, and the next one stating it is its `a`. That is `labels.next_label`
applied to what is already held, and `within_sweep` sorts rather than trusting
its caller, because the order decides a name rather than a presentation.

Sound only while the sweep is complete. A build Steam has pruned is a gap, and
the build after it would take the missing one's letter -- so a run that cannot
fetch something says so, and what is labelled after that is a person's call.

**A sweep goes back about a year.** Older builds are a different game: the
developer renumbered after 2.52, and the changelog has nothing to say across that
boundary. `--days` moves it for anyone who disagrees on a given run.

**The maintainer logs in once; the worker runs the downloads.** The maintainer,
2026-08-28, asking whether logging into Steam would let a worker run the fetches.
It would not: `steam://open/console` is a tab inside the Steam GUI, with no stdin
to write to, and driving it would mean synthesised keystrokes into somebody's
authenticated session for an action that writes 300 MB.

`steamcmd` -- Valve's own command-line client -- authenticates separately and
**caches the session after one interactive login**. So the split is: the
maintainer installs it and performs that login, answering the password and Steam
Guard prompts; every download after that runs unattended. No password is ever
seen or typed by the worker, and `steamcmd_argv` has no password argument and is
not meant to grow one -- a password on a command line is a password in the shell
history.

`recover --run` refuses rather than improvises: it will not install steamcmd, and
without a username it says so instead of guessing one. **The cost, stated because
it is real:** a cached session means anything running as that Windows user can
download as that account until it expires.

DepotDownloader was the alternative and has the better reputation for old
manifests. Valve's own tool won because it introduces no third-party binary, and
the reliability difference is untestable from here anyway -- whether a pruned
manifest is served is the very question, and no tool choice changes the answer.

**One build, then report.** Not a sweep. Nobody has established that Steam still
serves a pruned manifest, and a campaign built on that guess is what the brief
warned against; one result settles it, and a sweep interrupted partway would give
the build after the gap a missing build's letter anyway.

**A sweep, after all — and the manifest id is what makes one possible.** The
maintainer, 2026-08-28: sweep the last two years. That overturns "one build, then
report" above, which was written before anybody knew whether Steam still served a
pruned manifest. It does; three builds came back. Two years of the depot's history
is 99 of its 225 manifests, about fifteen gigabytes and hours of work.

**The manifest id is recorded wherever a build is written down** — the register
line in `index.json` and the row in `versions.toml`. The `sha256` says *which*
build a capture is; only this says where to get those bytes back. It is also what
makes a ten-hour run resumable: a second run skips every manifest the archive
already holds, without re-fetching to find out.

**Naming happens once, at the end, over the whole run.** A build states its
release and not its hotfix — all three builds of 25 August 2026 say `v1.20` — so
a label is a fact about an ordered run rather than about the build in front of
you. A pass that named as it went would guess at builds it had not fetched, and
the guess is wrong exactly when the run turns out to be incomplete. So the sweep
captures everything under its hash first and names in a second pass, which
`--names-only` can also run on its own.

**The stated version is kept on the entry.** The naming pass read it from
`generated/`, which is scratch, gets cleaned, and is named after whatever
`--version` somebody typed. A capture stores four files and `RANDOlist` is not
one of them, so there was no copy that outlived the run that made it.

**A complete sweep outranks the rows already in the table.** The maintainer,
2026-08-28, shown the real conflict: the sweep reads the 25 August cluster as
1.20 / 1.20a / 1.20b where the table says the second is 1.20 and the third is
1.20a. The existing rows were assigned one build at a time with no view of what
came before; an ordered sweep knows better and wins. `VersionTable.assign` is the
primitive that lets it, and it reports what it displaced. Rows for hashes the
sweep never fetches are left alone.

**A pruned manifest does not stop the run.** The maintainer, 2026-08-28: label
anyway and record the gap. A gap shifts every letter after it and the run cannot
know which release it fell in, so every name from a run with a gap is marked as
worth checking rather than trusted.

**The 157 MB depot is deleted once captured.** The maintainer, 2026-08-28. The
archive keeps the bundle and the pak, which is everything the pipeline reads, and
the manifest id makes the depot re-fetchable. Peak disk stays near one build
instead of accumulating fifteen gigabytes.

**The window is the version banner, not a date.** The maintainer, 2026-08-28,
revising the two-year bound: go as far back as `RANDOlist` states a version, and
ignore a build that states nothing. A date was always a guess about where the
banner starts; the banner itself is not, and the run can simply ask.

So the fetch runs **newest first** and stops at the first build whose `RANDOlist`
says nothing — the maintainer's call over probing further, which costs one
fetch at the edge instead of three and accepts that one build with a broken
banner would end a run early. Fetching backwards is free because naming is
already a separate pass that sorts by publication date; the two orders were
decoupled before this needed them to be.

A silent build is **not captured**. It is asked before anything is exported or
deciphered for it, so the edge costs a download and an extract rather than the
full four minutes. A build that cannot say what it is has nothing to be named by,
and the alternative — a hash-only capture — would fill the archive with a long
tail nobody can ever name.

`--years` survives as an optional bound for a run somebody wants to keep short.

**The Steam account name is read from the environment, never from the tree.**
The maintainer, 2026-08-28, supplying it: "I don't want that in the package
anywhere." It is not a secret the way a password is, but it is theirs and not the
project's, and a value baked into a file is one somebody else picks up by
cloning. `recover --run` and `sweep` take `--username` first and fall back to
`$IDLEON_STEAM_USER`; there is no default, because an account that belongs to
somebody else should not be reachable at all. The password rule is unchanged and
stricter: `steamcmd_argv` has no password argument and is not to grow one.

**The generated tree is named after the build, the archive after the hash.** The
maintainer, 2026-08-28, on the archive's hash-named directories: keep the hash
and improve the view, but leave a stub in the directory that says the version.
So `archive/399de2ced67d/` gains `1.20.md` beside its artefacts -- the *name* is
the point, since a directory listing then answers the question -- and renaming a
build renames a few hundred bytes instead of moving nineteen megabytes. Decision
88 survives intact: no archived byte moves when a build is renamed.

`generated/sections/` and `generated/exported/` do get renamed, at the end of the
naming pass, because that is when the names exist. A build is identified by the
`sha256` in its own `_manifest.json` and **never by what its directory is
called**: `sections/1.20a` held the build that the sweep renamed to `1.20b` while
the real `1.20a` sat under its hash, so going by names would have renamed one
build over another. The moves run in two passes for the same reason -- a name one
build is leaving has to be free before the next takes it.

Three things are never renamed: `exported/latest/` (decision 141), a directory
holding a build the archive does not know, and the second of two directories
holding one build -- that one keeps its old name and is reported rather than
deleted.
