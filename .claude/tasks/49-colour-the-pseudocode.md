# Task 49 — Colour the pseudocode

**Status: ready.** Touches `core/logic/markdown.py`,
`core/diff/changelog_render.py` and `core/app/templates/`. Overlaps Task 48 only
in living under `core/`; they must not run at once, but either order is fine.

The maintainer, 2026-08-30: *"I think we also need colour/syntax highlighting in
the logic output. Since its pythonlike surely that would work?"*

**Mostly, yes — and the one word that buys most of it costs nothing.**

---

## Measured on 1.20c, 1,069 rules and 5,971 rendered lines

| | |
| --- | ---: |
| rules that parse as real Python | **541 of 1,069** |
| rules that do not | 528 |

**That number is not the bar, and it is worth being clear why.** A syntax
highlighter is a **lexer**, not a parser — Pygments, highlight.js and GitHub's
Linguist all tokenise and none of them requires the input to parse. So the
question is not "is it Python" but "how much of it lexes like Python", and that
is much better:

| Construct that is not Python | Lines of 5,971 |
| --- | ---: |
| `then` — decision 62's inline ternary | **354** |
| `[71 ?Dungeon XP]` — a proposal, `--with-proposals` only | 151 |
| `[71 = Dungeon XP]` — a confirmed index annotation | 93 |
| `is set` / `is not set` — decision 65's cache probe | 80 |
| `save.TowerInfo[9..17]` — a resolved span | 12 |
| `…` — a collapsed run | 7 |

**About 530 lines in 5,971 carry one, and the proposals are not in default
output at all.** Meanwhile **24% of identifier tokens are Python keywords or
builtins** — `if`, `elif`, `else`, `for`, `in`, `return`, `and`, `or`, `not`,
`while`, `break`, `len`, `max`, `min`, `round`, `floor`, `pow`, `str`.

A Python lexer colours all of those, plus every string, number and comment,
correctly, everywhere. **`then` is the one visible gap**, and it is deliberate:
decision 62 keeps the inline ternary because *"it reads left to right in the
order a person thinks it"* and **the audience is wiki readers, not Python
programmers**.

> **Do not change the rendered language to suit a highlighter.** That inverts
> which of the two is serving the reader.

---

## Three surfaces, three different answers

### 1. The rule pages — one word, no code

`exported/<v>/logic/*.md` fences its rules with a bare ` ``` ` and **no language
tag**. Making it ` ```python ` gives syntax highlighting on GitHub and in every
markdown viewer, for free, with no dependency and no renderer.

**Check what it does to the constructs above before committing to it.** A
highlighter meeting `[71 = Dungeon XP]` will do *something*; establish that the
something is harmless rather than assuming it.

### 2. The changelog pages — highlighting and marking are in conflict

**This is the real question in the task.**

Task 45 moved these to `<pre>` **specifically because a fence renders no
emphasis** — and the emphasis is the whole point there: removed struck through,
new bold, changed italic, with colour on top. A ` ```python ` fence would colour
the code and **silently destroy every mark**.

So a changelog page can have one or the other from markdown alone. Three ways
out, and the maintainer picks with real pages in front of them:

- **Marking only, as now.** Costs the colour on the page where the code is most
  worth reading.
- **Both, hand-rolled**: tokenise inside the `<pre>` and emit spans that carry
  the highlight *and* the mark. No fence, no dependency, and it is the only
  option that gives both — at the cost of a tokeniser this project would own.
- **Both, side by side**: the marked block as now, plus the full rule fenced and
  highlighted below it. Simple, and it prints the rule twice.

**Whatever wins, the marking is not negotiable.** A reader who cannot see what
changed has lost more than a reader who cannot see that `if` is blue.

### 3. The app — it can have both, and it has neither

`templates/rules.html` renders `<pre>${esc(r.formula)}</pre>`: escaped plain
text. HTML can carry highlighting and marking together, so the app is where the
answer is least constrained and currently the least done.

**No dependency without asking.** If a hand-written tokeniser serves both this
and the changelog's second option, that is one piece of work answering two
surfaces — say so, and say what it costs.

---

## Do not

- **Do not change the rendered pseudocode to make it valid Python.** `then`,
  `is not set` and the index annotations are settled by decisions 62, 65 and 21,
  and each was chosen for the reader.
- **Do not lose the changelog's marking to gain colour.**
- Do not add a dependency without asking — including a highlighter.
- Do not change `_rules.json`. It is archived, `logic-diff` compares it, and this
  is presentation.
- Do not colour by regular expression over rendered text where a token type is
  what you mean. If a tokeniser is written, it is a tokeniser.

## Verification

- **`_rules.json` is byte-identical**, and the archived copies are untouched.
- Paste a rule page rendered before and after, and say what the highlighter does
  to `then`, to `[71 = Dungeon XP]` and to a span.
- Paste a changelog page under whichever option won, and **show the marking still
  present** — all three states, in a renderer with no colour.
- The app view renders and matches whichever the markdown does about kinds.
- Tests, `ruff`, `mypy --strict` clean.

## If you need more

`context/decisions/logic.md` — decision 39 for the Python-like target and 62 for
why the ternary stays; 65 for `is not set`; 21 for the index annotations;
`context/decisions/app.md` for Task 45's marking and why a `<pre>` rather than a
fence; `core/logic/markdown.py`, `core/diff/changelog_render.py` and
`core/app/templates/rules.html` for the three surfaces.
