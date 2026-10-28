# Task W111 — Facts in their places, and the one-fact shapes rewritten as patterns

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: every fact under `idleonwikibot/facts/shapes/one/` is read through the shapes library's patterns and holes, not a hand reader moved into a class. No fact refuses less than it did, no reader looks a fixed number of bytes ahead where the code's structure can place it, and no slot of the game's lists is typed where it can be read.

RULES: [`standards/merge_review.md`](../standards/merge_review.md) (including "How a worker tests"); `.claude/rules/facts.md`; [`context/decisions/declarative-facts.md`](../context/decisions/declarative-facts.md) (W107's record: no exception list); [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md).

## Resuming (the maintainer, 2026-10-28)

Continue on `task-W111` in `../wt-W111`; read `.claude/handoff/W111.md` there first (20 of 29 readers declared and proven; the rest listed). `main` has since gained W114 (rule facts declare their reads, `page_inputs`, `rule_calls`; rules run through `GameRule.at`), the guards (no game code in strings, no hand-fed rules, `round`/`or ""`, `getattr`, `Any`, `cast` outside the allowed modules; per-file counts only shrink; the commit hook runs them; never `--no-verify`) and the `check` command. Three stages, each merged on its own:

1. **Merge `main`, and send READY for the readers already declared.** Settle the conflicts with W114's rule facts; re-prove the 20 against `main`'s facts-only (1.24, 1.22, 1.00) with the listed corrections only.
2. **Facts in their places** (a restructure, merged alone). `facts/` still has the old layout (`world1`…`world7`, `misc`, `enemy`, `item`, `arcade`, `weeklyboss`); none of its 274 fact files declares a place. Each fact declares its `place` (the system whose code it reads, from `overrides/layout/places.toml`; a fact several places read sits in their shared folder), `move-places` moves the files and rewrites every import, and the place check (`tests/test_move_places.py` and the module-at-its-place test) covers `facts/`. `facts/shapes/` stays (the library); `shapes/one/` readers move to their fact's place until rewritten. Proof: facts-only byte-identical on 1.24, 1.22 and 1.00, and every fact name unchanged, so the histories stand.
3. **The rest of this brief**: the 9 readers left, the copied helpers and docstrings, the slot constants, the byte windows, the four long files.

Measured at W107's merge (2026-10-28), to be re-measured before starting:

- **Moved, not declared.** 40 files in `facts/shapes/one/`; 29 are a class whose `__call__` returns `_read(node, source)`, the old hand reader line for line (`anvil_unlocks`, `arcade_ball`, `arcade_grants`, `armory`, `auto_mode`, `boss_rules`, `box_drop`, `class_drop`, `cog_roll`, `crossover`, `darts`, `dialogue`, `dig`, `enemy_rules`, `event_loot`, `forge_card`, `frog_cauldron`, `justice`, `killroy_room`, `killroy_shop`, `lab`, `level_up`, `lore_pages`, `mastery_loot`, `mega`, `minigames`, `monuments`, `summoning_stones`, `talent_books`). Each becomes patterns and holes; a piece two facts share goes into the shapes library (`facts/shapes/`), not `one/`. `one/` ends empty or holds only shapes that take their fact's values as arguments, as `Purchases` does for `alchemy_shop_rewards`.
- **Copied helpers.** `_operator`, `_roll`, `_items` (×3), `_number`, `_branch`, `_drops`, `_whole` (×4), `_tested`, `_step`, `_shown`, `_method` (×3) across `one/`: one shared form each, or gone with the hand reader.
- **Copied docs.** 33 `one/` shapes repeat their fact file's docstring (`level_up` the whole of it). The fact file says what the game does; the shape says what code shape it reads. Neither repeats the other.
- **A condition read too loosely.** `level_up`'s `$n == i` also matches `9==j` (the canonical tree renames locals), so an unknown condition reads as `skill: 9` instead of refusing. `tests/test_alchemy_rules.py::test_a_condition_of_another_kind_is_refused` fails on `main` for this. Find where canonical renaming lets a pattern match another variable, fix it in the library (a hole or pattern that names a local holds to it), and check every pattern naming a local for the same.
- **Typed slots.** `PITY = 344` (`event_state`) and `EVENT_POINTS = 310` (`minigames`, also spliced by hand into a tree-sitter query string at line ~330) are `OptionsListAccount` slots: read them from the code that names them, or keep them with a per-build check and a line in the Hardcoded log.
- **Byte windows.** `QUEST_WITHIN 3000` (`level_up`), `SCENE 25000`, `MARKS_APART 600` (`boss_rules`), `REACH 700`, `LOOP_REACH 120`, `WORLD_REACH 6000`, `RECIPES 200` (`anvil_unlocks`), `REWRITE_WITHIN 2500` (`enemy_rules`), `FORMULA_WITHIN 400` (`justice`), `LAST_WAVE 1000` (`monuments`), `MapDrops(reach=1500)` (`scene_monsters`): placed by the enclosing function, branch or statement instead, where the code allows. One that stays is named in the Hardcoded log with why.
- **The hand-reader count sees them** (the maintainer, 2026-10-28). `health`'s "hand-written fact readers" (`_reads_by_hand`, from W102) counts a facts file whose fact's `read=` is a function or that reads code with no shape or rules fact, and also a shape whose `__call__` hands its work to a private reader of its own (the `shapes/one/` classes); rules-only and types-only modules do not count. The limit starts at the measured number (about 33); lower it in `ratchets.toml` as each reader is rewritten.
- **Sizes.** `boss_rules` 669, `justice` 664, `anvil_unlocks` 645, `minigames` 611 leave `tests/test_file_sizes.py`'s list.
- **W107's own leftovers** (its handoff and log, now in `.claude/logs/README.md`): the `_record` functions of `Join` and `Pieces` facts that compute a value; one `Chain(test=, arm=, last=)` hole for `Values`, `Thresholds`, `Bands`, `Steps`, `Arms`; `Screen(named=)` for the 17 readers calling `behaviour_prototype(..., "scripts.ActorEvents_N")`; `used_slot` for `card_packs`, `event_boxes`, `item_uses`; tagged rows (`into=`, `tag=`) for `msa_bonuses` and `talent_max_routes`. Built where the rewrite needs them.
- `scene_monsters`' drops read through a map guard (`moonman` guarded by `_GenINFO[72]`) are not changed here: that needs the maintainer's ruling (open question).

PROOF: a restructure, proven by identical output. `facts-only` on 1.24, 1.22 and 1.00 from `main` and from the branch, byte-identical (W107 used `--workers 1` for `main`'s 1.24 on Windows), with one exception: the `== i` fix may only change a reading that was wrong, and each such change is listed. Run once per batch of facts, not after every edit.

READ: `.claude/handoff/W107.md` (git history: `git show df4c945a6:.claude/handoff/W107.md`); `context/decisions/declarative-facts.md`; `docs/library.md` (the shapes section); `facts/shapes/` (`holes.py`, `links.py`, `anchors.py`, `gathered.py`, `composite.py`, `dispatch.py`, `drawn.py`); `.claude/logs/README.md`.

TOUCH: `idleonwikibot/facts/**` (and every import of a moved fact), `core/tools/move_places/`, the place tests,, `idleonwikibot/core/logic/canonical*.py` (the renaming fix only), the facts' tests, `tests/test_file_sizes.py` (rows leave), `docs/`.

NOT: subjects, repositories, models (W102); `core/` beyond the canonical fix (W106); the test-file splits (W109).

OPEN QUESTIONS: `scene_monsters`' map-guarded drops (keep the byte window or read by guard?), shown on real rows from 1.24.

DONE WHEN: no `one/` shape delegates to a moved hand reader; the copied helpers and docstrings are gone; the alchemy refusal test passes; the four size rows are gone; facts-only is identical on the three builds apart from the listed corrections; `.claude/logs/W111.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
