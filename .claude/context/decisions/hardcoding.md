# Hardcoding: constants by place, the guard's kinds, the pilot subjects

The maintainer, 2026-10-27: "I want all overrides and constants only there if they must be there." The survey these rest on: [`review/W102-survey.md`](../review/W102-survey.md).

## Answers

| Question | Answer | Reason |
| --- | --- | --- |
| The constants files' form | **Python per place**: `overrides/constants/<area>/<system>.py`, each constant a typed declaration (`game_claim(value, check=…, why=…)`, `bot_parameter(value, why=…)`, `wiki_choice(value, why=…)`) returning the plain value. Code imports it by name. One loader enumerates the declarations for the guard. Replaces `overrides/tables/constants.toml`. | A misspelled name is a type error; a check is a function reference, not a string that can stop importing; values stay typed, outside the `Any` count. |
| Which inline literals the guard asks an entry for | **Kinds by position.** A literal inside a `facts/shapes` call is a *code anchor*; a model's `at(n)` is a *section column*, checked by `update_day.width_changes`. Neither takes an entry. Every other number in a value position (an argument, a comparison, a return, an arithmetic operand, a default, an index) outside 0, 1, -1, 2 and 100 is read, or named once: a game value in its place's constants file, a bot parameter or wiki choice declared in its own module with why. Pending ends at zero. | One entry per anchor or column restates the code it sits in; the guard still counts each kind per layer. |
| The pilot subjects | **Arcade** (with `arcade_beyond`), **the Caverns page** (17 tables, 24 of the 28 ported rules), **`subjects/all_systems/bonus_list.py`**. Built first and shown before and after for sign-off; then one subject per commit. | Together they carry rules facts in place of copied formulas, row models, an override join and the scaling-curve fold. |
| A save slot a rule's step varies | **Named in `overrides/names/save_indexes/<container>.toml`** with its evidence, and bound by name when the repository runs the rule. A rule that stops reading the slot leaves the binding unused and the run is refused, which holds the page. | One home for what a save slot holds, shared with the save reader; no slot path typed in a repository. |
| A row's own `of` | **A subject may write one where it makes sense** (a page-only column: a calculator formula, a note). A pattern that recurs across subjects becomes a library ingredient instead (a price's `Currency`). | The maintainer, 2026-10-27. Common ingredients are listed in `.claude/logs/W102.md` as subjects are rebuilt. |
