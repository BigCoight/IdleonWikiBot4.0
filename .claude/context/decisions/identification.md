# Naming things the game does not name

Read for asset families, section indices, or the developer question list.

Decision numbers are global across every file
in this directory, so they never collide and never need renumbering.


67. **Findings that cannot be settled from the bundle go to
    `docs/questions-for-the-developer.md`.** the maintainer, 2026-08-25: the developer holds
    the master documentation, so a cohesive list can be asked in one go rather
    than a question at a time.

    This is a working agreement, not a task. Anything a worker cannot resolve
    from the game's own data -- a slot with no name, a family with no evidence,
    a container whose nature is undecidable -- is written there with what is
    already known and what specifically is being asked. The bar is the same as
    `overrides/`: a question carries its evidence, so the developer is asked to
    confirm or correct something rather than to explain from scratch.


## Task 10 — the identification backlog

Settled with the maintainer on 2026-08-25, during Task 10's question round. Written under a
heading rather than as numbered entries because Task 09 was appending to this
file at the same time and both would have reached for the next number, which is
the collision that already happened once at 46. **The architect should number
these A–D as 59–62 or wherever they land.**

74. **The scene table is read into `_scenes.json`, and `AssetRepo` gains a fourth
naming route.** `extract/scenes.py` mirrors `extract/resources.py`: a pass in the
runner writes `sections/<v>/_scenes.json`, and the repository reads it through the
ordinary section mechanism. Rejected: a `SceneRepo` exporting the map list as data
in its own right, and binding the `scene-` family through
`overrides/asset_families.toml`. Both were offered and both are more than the
brief asked for -- the second in particular would put a hand-written binding in
front of a table the game itself ships, which inverts the evidence order the
override file exists to record. The route sits *ahead* of the family route in
`AssetRepo.build` for that reason: `scene-15` also splits into the family
`scene-` at index 15, and the game's own answer must win.

75. **Twenty proposals per review round, and a short round beats a padded one.**
`tools/asset_families.py` now opens `docs/asset-families.md` with a "This round"
section of the twenty best-evidenced candidates, each with its evidence and a
ready-to-paste TOML stub, above the full ranked table. A candidate only enters a
round if the bundle builds its filename by name somewhere; padding the twenty out
with the next-best size matches would fill the round with exactly the coincidences
decision 24 exists to keep out. 53 of the 325 qualify today, so the rounds run out
of evidence before they run out of families -- which is the honest shape and is
why the tool says so rather than always printing twenty.

76. **The 372 numbered save-state slots are recorded as a dead end.** Written up in
`docs/architecture.md` as a settled limit rather than left as a backlog item that
might one day close. The measurement that decides it: three of the 55 attributes
share a name with a shipped section, and in those three the slots the logic
actually uses fall *inside* the shipped table's row count 13 times out of 14. So
the obvious method -- match the attribute to the same-named table and take its row
names -- produces confident wrong labels on well-behaved-looking data and trips a
bounds check only once. Naming these needs the game's *writes*, which is a
different analysis over a different part of the bundle, and that is where any
future attempt starts.

77. **The three suspected off-by-ones stay as they are, and stay open.** the maintainer:
"leave them for now, lets come back to it". `Spelunky[34] = SmokeMeat_Multi`,
`Spelunky[37] = CharismaBonus` and `HolesInfo[52] = MeasurementBonusTOTAL` keep
their bindings and their `evidence = "rule"`, and the note stays on the board.
Recorded so the next worker knows this was deferred deliberately and does not
re-derive it as a fresh finding.


## Task 15 — the generated question list

Settled with the maintainer on 2026-08-25, during Task 15's question round.
Written under a heading rather than as numbered entries for the same reason as
Task 10's: another worker was appending to this file at the same time. **The
architect should number these wherever they land.**

- **`tools/questions.py` generates only the numbered-save-slot and
  ragged-index sections**, not the asset-family section (that has its own
  generator and its own document) and not the hand-written "small
  confirmations" section (nothing measures those mechanically). The old
  hand-written five-section document is replaced by a two-section generated
  one; asset naming stays exactly where it already lived.

- **A save container's verdict persists in a new `overrides/save_containers.toml`**,
  same shape as the other override files: `name`, `verdict` (`save` | `cache`),
  `evidence`. A container recorded there drops out of the generated list
  entirely -- a confirmed cache has nothing wiki-relevant to name, and a
  confirmed save attribute has had its one open question (what kind of data it
  holds) answered. `repos/overrides.py` gained `SaveVerdict` and
  `save_verdicts()` alongside the existing `FamilyBinding`/`asset_families()`
  pair, the same loader pattern.

- **A ragged index's answer persists the way it already did**: dropped once
  `overrides/section_indexes.toml` names the (section, index) pair. The
  generator checks that file live rather than trusting
  `docs/unknown-indexes.md` to be freshly regenerated, because that report
  needs the 3.0 fork and the installed bundle to rebuild and this generator
  has neither -- so a name added to the override since the report was last run
  still takes effect.

- **The brief's instruction to drop answered entries against
  `overrides/section_indexes.toml` is applied only to the ragged-index
  section, not the numbered-save-slot one**, even though the three
  shipped-name containers (`Research`, `TowerInfo`, `DungItems`) could
  superficially be "answered" from their own section's bindings.
  `docs/architecture.md`'s settled finding is explicit that this route
  produces confident wrong labels on well-behaved-looking data -- `save.
  Research[12]` is the player's own research levels, nothing to do with entry
  12 of the shipped `Research` table -- so the shared name is reported as a
  caveat (row count, how many slots land inside it) and never used to silently
  resolve or drop a question.

- **A second, project-only file, `docs/questions-internal.md`, shares the same
  analysis pass.** It names the outstanding repositories an answer to each
  question would affect, read from the port tracker -- exactly what the public
  document must never say. Regenerating one always regenerates the other, so
  they cannot drift apart.

- **The public document is checked for this project's own vocabulary before
  being written, and the check is pinned as a test** (`check_vocabulary` in
  `tools/questions.py`, exercised by `render_public_never_contains_project_
  vocabulary` in `tests/test_questions.py`). This was the maintainer's stated bar for the whole
  document, so it is enforced at generation time rather than left to a human
  proofread.

- **Measured against build `1.19`**: 55 containers read a numbered save slot,
  52 of them not a shipped section (1,794 call sites in those 52), and 24
  ragged indices remain unidentified after filtering against the current
  overrides -- all three numbers match the brief's own measurement table
  exactly, which is the check that the extraction logic is sound.