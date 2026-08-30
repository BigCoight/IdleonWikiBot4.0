# Task 44 — The code tells its own history, and it should state its own behaviour

**Status: ready, ordered after 43.** That task captures a build and re-measures
the counters; this one touches almost every file. Running them the other way
round would make a patch report unreadable.

The maintainer, 2026-08-30: *"remove the narrative from the package. I think it
should be formal and independent of previous code unless its important."*

---

## Measured, 2026-08-30 at 4.43.1

**6,808 comment and docstring lines across 55,271 lines of Python.** Inside them:

| Marker | Occurrences |
| --- | ---: |
| `decision N` | **292** |
| "our" | 232 |
| "once" | 100 |
| "nobody" | 98 |
| `Task N` | 51 |
| a `2026-` date | 40 |
| "the maintainer" | 34 |
| "used to" | 27 |

The heaviest modules are `core/store/archive.py` (17 references),
`core/export/images.py` (9), `repos/overrides.py`, `core/store/entry.py` (7 each).

## What the problem actually is

A docstring in this codebase currently answers *"how did this come to be?"*.
It should answer **"what does this do, what does it guarantee, and what does it
refuse?"**

`core/store/stated_version.py` is the specimen. It opens:

> *"A build has three names, and until now only two of them were used… (decision
> 27)… That matters most for a build recovered from Steam…"*

A reader who wants to know what the module does has to read a paragraph of how
the project arrived at it, and then fetch decision 27 to finish the sentence.
**The module is not independently readable**, which is the maintainer's word for
it.

But the same docstring later says:

> *"Found by pattern, never by index. Today it sits at row 61 of 115."*
>
> *"`PatchNotesInfo` is not the source. Twenty rows ending at V1.00… It is the
> obvious place to look and it is the wrong one."*

**Those are not narrative. They are the specification** — one is the rule the
function implements, the other is the trap the next reader will otherwise walk
into. They stay, restated as rules rather than as discoveries.

**That is the whole judgement in this task**, and it is why it is not a
find-and-replace.

## The rule

A module or function docstring states, in **present tense, about the code as it
is**:

- what it does;
- what it guarantees, and what it refuses to do;
- the constraint a caller must respect;
- **the wrong answer that is still tempting today**, as a rule.

It does **not** state:

- who asked for it, or when;
- what it used to do, or what a previous version got wrong;
- a decision or task number;
- what was rejected, unless the rejected option is what a reader would reach for
  now.

**"Independent of previous code"** is the test: a reader who has never seen this
project's history should be able to read the module and use it correctly.

### The transformation, on the specimen

| From | To |
| --- | --- |
| *"A build has three names, and until now only two of them were used… (decision 27)"* | *"Reads the release version the game states in `RANDOlist`."* |
| *"That matters most for a build recovered from Steam, where the only other evidence is a filename"* | *"This is the only route that answers when the hash is unknown, and the only one that can contradict a label."* |
| *"Today it sits at row 61 of 115. It moves whenever the developer adds a row"* | **kept** — *"Matched by the shape `_v<major>.<minor>`, never by row position: the row moves between builds."* |
| *"`PatchNotesInfo` is not the source… the obvious place to look and it is the wrong one"* | **kept** — *"`PatchNotesInfo` is a historical list, not updated per patch, and is not the source."* |

Shorter, formal, and it loses nothing a caller needs.

---

## The rule that produced this has to change too

`standards/coding_style.md` currently says:

> *"The codebase's comments explain **why**, and specifically why *this* rather
> than the obvious alternative… a comment that records a rejected option is worth
> its lines."*

**That is the instruction that wrote all 292 references.** Rewriting the code
without rewriting the standard means the next worker puts it back, and the one
after that cites this task as precedent for taking it out again.

So the standard changes in the same task, and the new wording must draw the line
this brief draws: **the rule that still binds stays; the story of how it was
found goes.**

---

## Nothing is deleted until it exists somewhere else

**This is the constraint that makes the task safe, and it is not negotiable.**

Decision 108 says a recorded decision keeps *"the rule, the why, and the
measurement that proved it"*, and that **the reasoning is what stops a question
being reopened.** Several of the facts buried in these docstrings exist
**nowhere else** — a measurement taken during a task that never made it into
`.claude/context/`.

So for every piece of history you remove:

1. **Check whether `.claude/context/decisions/` or `state/` already holds it.**
   Most do — the 292 `decision N` references are pointers to text that exists.
2. **If it does, delete the narrative from the code.** The decision file is the
   record; the code does not need to cite it.
3. **If it does not, move it there first**, then delete it from the code.
4. **A tried-and-failed fact is the highest-value thing in this codebase.**
   `PatchNotesInfo`, column-major frame order, connectedness as a grid signal,
   `HeightOfMonster` as frame height — these stop somebody spending a day. If one
   is only in a docstring, it goes to `state/` before the docstring loses it.

**Report the count of things you moved rather than deleted.** If that number is
zero, you have almost certainly deleted something that mattered.

## What stays exactly as it is

- **`Args:` / `Returns:` / `Raises:` blocks.** These are the interface.
- **`#:` field documentation** on dataclasses and module constants.
- **A comment on a test saying what would go wrong if the assertion changed.**
  That is a live constraint, not history.
- **Docstrings that are already specification.** Most of the codebase is fine;
  the markers cluster in about forty files.
- **The override files' headers.** They tell a human how to add an entry, and
  `overrides/` is edited by hand.

## Do not

- **Do not delete a fact that exists only in the code.** Move it, then delete it.
- **Do not touch behaviour.** This task changes comments, docstrings and one
  standards document. A single character outside a string or comment is out of
  scope, and the export must be byte-identical.
- Do not remove a comment because it is long. Length is not the test; **whether a
  reader needs it to use the code correctly** is the test.
- Do not rewrite the module docstrings into one-liners. A module that does
  something subtle needs a paragraph — a formal one.
- Do not renumber or restructure `.claude/context/decisions/`. Append where a
  fact is missing.

## Verification

- **The export is byte-identical.** Export the newest capture before and after
  and diff the trees. Anything else means behaviour moved.
- `grep -rniE "decision [0-9]|Task [0-9]|the maintainer|2026-" idleonwikibot --include=*.py`
  returns close to nothing, and you name every survivor and why it survived.
- Tests, `ruff`, `mypy --strict` clean. **`mypy` matters here** — a docstring
  edit that clips a line continuation is the way this task breaks something.
- `standards/coding_style.md` states the new rule, and the old wording is gone.
- **The count of facts moved into `.claude/context/` rather than deleted**, with
  the list.
- Pick three of the heaviest modules and paste their docstrings before and after.

## If you need more

`standards/coding_style.md` for the rule being changed;
`context/decisions/foundations.md` decision 108 for what a recorded decision
keeps and why the reasoning stays; `context/state/findings.md`'s
*"The patterns that keep repeating"* for the kind of fact that must survive.
