# Task W105 — Every subject publishes typed rows, and Any is ratcheted out

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: every subject has its own model for each table it publishes, so a row's fields are declared, checked by the type checker, and visible to the next worker; `Any` and bare `object` go from the package layer by layer, and cannot come back.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md), [`standards/merge_review.md`](../standards/merge_review.md). The maintainer, 2026-10-27: "Subjects should have their own model." The repository layer holds game data only, with no wiki words (the standing rule): a subject's row model is the wiki's, so it lives with its subject, never in `models/`.

Measured on `main` (2026-10-27): 3,948 `Any` / `object` annotations: `dict[str, Any]` 1,160, `list[dict[str, Any]]` 787, `: Any` / `-> Any` 778, `[Any]` / `Repository[Any]` 288, `Mapping[str, Any]` 87, `object` 78. By layer: subjects 1,206, repos 597, facts 528, core/wiki 430, the rest in core.

- **A row model per published table**, beside its subject in the subject's place (`subjects/<area>/<system>/`), built from the columns the table already declares (`core/wiki/subject_declare.py`, `Table`): one source for the columns, the row model and the data page's keys, not three. The subject fills the model; the data page is written from it. A misspelled field is a type error.
- **The Lua side checked against it.** A test reads each subject module's field reads (the `one.<field>` a module draws) and fails where a module reads a field the row model does not have.
- **Repositories typed by their model** (`Repository[Model]`, never `Repository[Any]`); **facts return their declared model** (`Fact(gives=…)`), not raw records; text and number helpers take the types they handle (`GameText | str`, `float`), not `object`.
- **Long signatures go with the dicts.** The 47 functions taking more than 6 parameters take one typed object instead (a row model, a context), and a test keeps new ones out.
- **The ratchet.** A test counts `Any` and bare `object` per layer and fails when a layer's count rises; the counts only shrink. Legitimate uses (the wiki API's JSON, the game code's parse tree, the JSON writer) are named in one list with why. `models/` and `repos/` reach zero first.
- One subject (or area) per commit, each proven with `output-compare`: every data page byte-identical.

READ: `docs/library.md` (W104); `idleonwikibot/core/wiki/subject_declare.py`; `idleonwikibot/core/wiki/subject.py`; `idleonwikibot/models/base.py`; one finished subject as the pattern once the first is done.

TOUCH: `idleonwikibot/**`, `tests/**`.

NOT: changing what a page shows (identical output); hardcoding (W102, merged first).

OPEN QUESTIONS: ask the maintainer, shown on two real subjects (one table-heavy, one bonus list), whether a row model is generated from the `Table` declaration or the declaration is generated from the model. Recommend one.

HANDOFF: several sessions. At low context, stop at a green commit and write `.claude/handoff/W105.md` on the branch (subjects done, the ratchet's counts per layer, the next subject, the baseline), commit, push, send `W105 HANDOFF task-W105 <head>`.

DONE WHEN: every subject publishes through row models; the Lua field test and the `Any` ratchet run in the suite; `models/` and `repos/` hold no `Any` outside the named list; each commit names its `output-compare`; `.claude/logs/W105.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
