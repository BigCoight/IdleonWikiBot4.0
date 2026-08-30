# Task 49 — Make the logic output easier to read

**Status: ready.** Touches `core/logic/markdown.py`,
`core/diff/changelog_render.py`, `core/app/templates/` and
`core/logic/simplify.py`. Overlaps Task 48 only in living under `core/`; they
must not run at once, but either order is fine.

The maintainer, 2026-08-30: *"I think we also need colour/syntax highlighting in
the logic output. Since its pythonlike surely that would work?"*

And, reading `AFKcode.md`: *"`floor(save.AnvilPAselect[index])` appears so many
times. Lets try refactor out a variable."*

**Mostly yes on the first, and the second is a mechanism that already exists and
refuses this case for a reason that is half right.**

---

# Part One — colour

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

# Part Two — a read spelled thirteen times

`AFKcode.AnvilPA` spells `floor(save.AnvilPAselect[index])` **13 times**, all
inside one loop body. It is the slot selector — *which anvil production is in
slot `index`* — and it is constant for the iteration.

## Checked across all 57 logic files, not one

| | |
| --- | ---: |
| units repeated 3+ times in one rule | **250** |
| logic files affected | **40 of 57** |
| characters spent on repetition | **39,500** |
| of those units, in a rule containing a loop | **86** |

Worst by characters spent, every one of them below today's threshold:

| Chars | | Read | Rule |
| ---: | --- | --- | --- |
| 799 | 17 × 47 | `save.UserInfo[0]` | `ArbitraryCode.AddChatMessage` |
| 759 | 33 × 23 | `cache.DNSM.SailzArtiBonusL[index]` | `Sailing.ArtifactBonus` |
| 663 | 17 × 39 | `save.DummyList[2]` | `ArbitraryCode.ChangeExistingPlayer` |
| 512 | 32 × 16 | `floor(save.AnvilPAselect[index])` | `AFKcode.AnvilPA` |
| 500 | 20 × 25 | `save.AnvilPAstats[2]` | `RunCodeOfType.Costs2TypeAnvilPA` |

## The mechanism exists. Three things stop it firing.

`logic/simplify.py:_name_repeats` already does this — Task 33 built it, and
`WeeklyBoss.TaskQTY` gets `PlayerDATABASE_entry` out of it.

**1. The threshold is on the read's length, not on what repeating it costs.**

```python
_LONG_READ = 40   # "below 40 characters the read is shorter than most names for it"
_REPEATS = 3
```

That reasoning is true of **one** occurrence and false of forty-seven.
`save.UserInfo[0]` is 17 characters and spends 799. **197 of the 233 repeated
reads in the corpus are below the threshold**, and they are where the repetition
actually is. The rule wants to be about **characters saved** — length × repeats,
less the name — not length alone.

**2. It will only lift to the top of the rule, and the code says so.**

> *"Two of the rules that look like candidates are inside loops —
> `save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` is a different slot every
> time round — so a name lifted above the loop would be one value standing for
> many."*

**That reasoning is correct and the conclusion is too narrow.** Lifting *above*
the loop would indeed be wrong. Lifting into the **loop body** is not: within one
iteration `index` is fixed, and the read is the same read every time it is
spelled. The pass only ever considered the top of the rule, so **86 of the 250
are refused by a guard that was never asked the right question.**

**3. The unit it counts is the read, not the read plus its pure call.**
`_container_reads` finds `save.AnvilPAselect[index]` and never
`floor(save.AnvilPAselect[index])` — so even if it fired, it would hoist the
inner 24 characters and leave `floor(...)` spelled 13 times. `floor`, `round`,
`str` are already in `PURE_CALLS`; the unit should be able to include one.

## What must not change

**The two guards are why this is safe, and they stay:**

- **Nothing may be lifted across a write to its container.** A container written
  at or above the read means the read before and the read after are different
  values.
- **Nothing may be lifted across an assignment to any name it mentions.** This is
  what a loop-body hoist has to satisfy *within the body*, not merely at the top
  of the rule — and if the body assigns `index`, it is refused there too.

**The name is what the read is made of, never what it means.** Task 33 settled
this: `PlayerDATABASE_entry`, not `chosen` or `this_player`, because those are
guesses about meaning — decision 22. And **not the last container the subscript
consults on the way**, which names something else entirely.

**A hoist changes `_rules.json`**, so unlike Part One this half moves the logic
diff's baseline. Say by how many rules, and confirm the change is a rewrite and
not a value change — `tools/checks/against_bare` reports 0 missing of each kind
across all 1,070 rules, and it must still.

---

## Do not

- **Do not hoist across a container write or an assignment to a name the read
  mentions.** Those two guards are the whole of why this is safe.
- **Do not name a read after what it means.** After what it is made of.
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

- **Part One changes no rule text.** `_rules.json` byte-identical for the
  highlighting half, and the archived copies untouched throughout.
- **Part Two does change it**: say how many rules, and paste
  `tools/checks/against_bare` still reporting **0 missing** of each kind across
  all 1,070.
- Paste `AFKcode.AnvilPA` before and after, and the corpus totals: units still
  repeated 3+ times, and characters spent, against 250 and 39,500.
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
