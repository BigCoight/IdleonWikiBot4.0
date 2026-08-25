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