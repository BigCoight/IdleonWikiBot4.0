# Dispatch prompt - Task A49

| | |
| --- | --- |
| **Task** | 49 - Make the logic output easier to read |
| **Brief** | [`.claude/tasks/A49-colour-the-pseudocode.md`](../../tasks/done/A49-colour-the-pseudocode.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Overlaps Task A48 only in living under `core/`; not at once, either order. |

**Four things are settled** (maintainer, 2026-08-30): the engine is ours and
**there is no `python` fence anywhere**, because these pages are read locally;
**`save.`, `cache.` and the shipped tables are three colours**; **`is not set`
is fixed into one phrase**; and **the comment lines and the index annotation both
stay as they are** -- the annotation renders as number, marker and words because
those are three different things, and that reads correctly. **Nothing else about
the palette is open**: a cache read and a cache write are the same colour. One
new surface is asked for: **table reads are clickable in the app**.

**The colour engine is ours.** It
is smaller than it sounds: `core/logic/tokens.py` already tokenises a rendered
rule, six modules import it, and its docstring says it was left self-contained so
that *"a term-level view of a single rule, in a rule browser"* could use it. The
work is a **kind per token**, not a tokeniser.

**Why this model.** The conflict a careless fix resolves the wrong way: **Task A45
put the changelog in a `<pre>` precisely because a fence renders no emphasis**,
and a ` ```python ` fence would colour the code while silently destroying every
mark it just built. A worker who has not read why that `<pre>` is there will "add
syntax highlighting", the page will look better, and the thing the page exists to
show will be gone.

**Why this effort.** Two halves. Part One: the rule pages are a word, the app is
a template, the changelog is the decision. Part Two is a pass in `simplify.py`
with two guards that must survive it, and it moves `_rules.json`.

**The measurement that scopes it.** 541 of 1,069 rules parse as Python -- **and
that is not the bar**, because highlighters are lexers and none of them needs the
input to parse. About **530 lines in 5,971 carry a non-Python construct**, while
**24% of identifier tokens are Python keywords or builtins**. `then` is the one
visible gap, on 354 lines, and it is deliberate.

**The three risks worth naming at dispatch.**

1. **Trading the marking for colour.** A reader who cannot see what changed has
   lost more than one who cannot see that `if` is blue.
2. **Changing the pseudocode to suit the highlighter.** `then`, `is not set` and
   the index annotations are settled by decisions 62, 65 and 21, each chosen for
   the reader. **That would invert which of the two is being served.**
3. **Reaching for a dependency.** Not without asking.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 49 - Make the logic output easier to read
BRIEF: .claude/tasks/A49-colour-the-pseudocode.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/logic.md -- decision 39 for the Python-like
     target, 62 for why the inline ternary stays, 65 for `is not set`, 21 for the
     index annotations. **Each was chosen for the reader; none is negotiable to
     suit a highlighter.**
   - .claude/context/decisions/app.md -- Task A45's marking, and **why the
     changelog uses a `<pre>` and not a fence.** Read that before touching it.
   - core/logic/markdown.py, core/diff/changelog_render.py,
     core/app/templates/rules.html -- Part One's three surfaces.
   - **core/logic/tokens.py -- the tokeniser the colour engine classifies.** Six
     modules already import it; read them before changing `TOKEN`, because a
     change there reaches the diff, the canonicaliser and the layout.
   - core/logic/simplify.py:_name_repeats, _repeated_reads, _repeatable and
     _LONG_READ -- Part Two's mechanism. **Read its docstring before changing
     anything**: it already explains why it refuses a read inside a loop, and
     that reasoning is correct about lifting *above* a loop.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, on the real output.
   - Re-run the construct counts; the brief's are from 1.20c and move.
   - Re-measure the link coverage: distinct `CustomLists`/`CustomMaps` names,
     how many reach a repository, and how many reference sites that is. The
     brief has 84, 76 and 553 of 571 on 1.20c.
   - **List every section read by more than one repository.** That set is the
     size of the destination question, and `Research` and `RANDOlist` are in it.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** The changelog question is the
     task: render **the real `Sailing.md` changelog page** each way under
     consideration -- marking only as now, both hand-rolled in `<pre>`, and the
     marked block plus a highlighted copy below -- and put them side by side. A
     description of a colour scheme cannot be judged; a rendered page can.
   - Say what a hand-written tokeniser would cost, and **whether one piece of
     work answers both the changelog and the app**. If it does, that changes the
     arithmetic and the maintainer should see it.
   - **A name this project invented is its own kind** -- `*_entry` and `index`,
     691 sites, currently the same colour as the game's own `i` and `s`.
   - **A hoisted local may take a confirmed `[N = Name]` from the read it
     replaces, and never a `?proposal`.** 2 of 20 qualify. Naming a local after
     a proposal launders it into something that looks confirmed, and the `?` has
     nowhere to go -- decision 22 in a new place.
   - **The palette is closed.** Three data roots, `is not set` as one phrase,
     comments and annotations as they are, no read/write distinction on the
     cache. **The destination of a click is the open question**, not the colours.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md` for the rendering,
     `logic.md` if anything about the language itself comes up.
   - Another worker live? Report decisions, do not number them.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree.** Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-49-<short-slug> 2>/dev/null || git switch task-49-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **Part Two: hoist into the loop body, never above it.** The existing
     refusal is right that a name lifted above a loop is one value standing for
     many; inside the body `index` is fixed and the read is the same read. **The
     two guards stay** -- no lift across a write to the read's container, and
     none across an assignment to any name it mentions, tested in the scope the
     hoist lands in.
   - **Part Two's threshold is characters saved, not read length.**
     `save.UserInfo[0]` is 17 characters and spends 799 of them. The existing 40
     was measured against one occurrence.
   - **Name a read after what it is made of, never what it means** -- decision 22,
     and Task A33 settled the wording.
   - **One classifier, three renderers.** Markdown spans, the app's HTML and
     ANSI consume the same kinds. Decision 150 learned this already: two
     implementations of one judgement disagree, and the disagreement is
     invisible. **Do not write a highlighter per surface.**
   - **A kind it cannot name renders plain, never guessed at** -- decision 22
     applied to a colour.
   - **Nothing may depend on hue alone.** A colour-blind reader never had it, and
     the emphasis has to carry the meaning without it. **Three data roots in
     three hues makes this sharper, not looser** -- check that save, cache and
     table are still tellable apart with colour removed, and say how.
   - **A clicked token must land somewhere always correct.** A section read by
     three repositories has no single destination, and picking one is decision 22
     wearing a hyperlink. **Read the mapping off `app/crossref.py`** -- it already
     links a repository to the rules that read its section, and this is that
     mapping backwards. Do not build a second one.
   - **The 8 names no repository reads get no link.** A dead link is worse than
     none.
   - **The rule that governs Part One: the marking is not negotiable.** Colour
     is an improvement; the marks are the content. If an option costs the marks,
     it loses whatever it gains.
   - **Do not change the rendered pseudocode to make it valid Python.** `then` is
     354 lines and stays. If the highlighter mistreats it, that is the
     highlighter's problem to work around or to accept, not the language's.
   - **Do not colour by regular expression where a token type is what you mean.**
     If a tokeniser is written, it is a tokeniser, and the standards' no-regex
     rule is about exactly this.
   - **No dependency without asking**, a highlighter included.
   - **`_rules.json` does not change.** It is archived and `logic-diff` compares
     it; this is presentation.
   - **Commit as you go**, a surface at a time.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`_rules.json` is byte-identical** and the archived copies are untouched.
   - Paste a rule page before and after, and say what happens to `then`, to
     `[71 = Dungeon XP]` and to a span.
   - Paste a changelog page under the chosen option and **show all three marks
     still present in a renderer with no colour.**
   - The app view renders and agrees with the markdown about what kinds exist.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/logic.md`.

9. FINISH: write `.claude/changes/A49-<slug>.md`, then commit, merge and release.
   - `bump: patch` unless a surface gained something it did not have, which
     `new/`-style additions would be. **`format: false`** -- this is
     presentation, and `_rules.json` proves it.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-49-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what the highlighter gets wrong, in the same detail as what it gets right.
A page a reader can scan, still saying what changed, is the deliverable.
```
