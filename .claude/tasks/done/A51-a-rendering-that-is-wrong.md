# Task A51 — A rendering that is wrong, and the check that cannot see it

**Status: ready.** Raised by the maintainer reading
`ArbitraryCode.CardChanceDaily`, 2026-08-30: *"What is going on in this block?"*

**Something worse than ugly. The page describes a loop the game does not run.**

**Worktree: yes** (decision 190). This task writes nothing to `archive/`, so take one and skip the queue. Commit and stop -- you cannot merge from a worktree and must not try.

---

## What the game wrote

```js
if ("CardChanceDaily" == e) {
  if (DNSM.h.CCdal3DN = 0,
      null != AFKtarget && (s = CustomMaps.h.MonsterDrops,
                            _ = AFKtarget,
                            hasOwnProperty.call(s.h, _)))
    for (e = 0,
         s = CustomMaps.h.MonsterDrops,
         _ = AFKtarget,
         t = __cast(s.h[_], Array);      // <- t is the array, bound once
         e < t.length;)
      if (s = t[e], ++e, -1 != ("" + string(s[0])).indexOf("Cards")) {
        DNSM.h.CCdal3DN = s[1]; break
      }
  return DNSM.h.CCdal3DN
}
```

## What the page says

```
cache.DNSM.CCdal3DN = 0
if null != save.AFKtarget
    and s = CustomMaps.MonsterDrops, save.AFKtarget = save.AFKtarget, save.AFKtarget in s:
    e = 0
    s = CustomMaps.MonsterDrops
    while e < len(s[save.AFKtarget]):
        s = s[save.AFKtarget][e]
        e += 1
```

## Three defects, and the second is the serious one

### 1. A temporary assigned to itself

`_ = AFKtarget` renders `save.AFKtarget = save.AFKtarget`. **The inliner
substituted `_`'s value on both sides of `_`'s own assignment.**

Task A29 fixed exactly this — *"a value is substituted where a value is wanted,
and never into an assignment's target"* — but scoped the fix to **statement**
position, deliberately, because in expression position the assignment's value is
what the expression evaluates to. **This is expression position**, inside a comma
sequence in a condition, so the fix does not reach it and the reader gets a
self-assignment that means nothing.

### 2. The loop's bound changes meaning every iteration, and in the game it does not

The game binds **`t` once, before the loop**, to the array. The page **inlines
`t` as `s[save.AFKtarget]`** — and `s` is reassigned on the first line of the
loop body.

| | game | page |
| --- | --- | --- |
| bound | `t.length`, fixed | `len(s[save.AFKtarget])`, where `s` changes |
| item | `s = t[e]` | `s = s[save.AFKtarget][e]` |

**From the second iteration the page is indexing an item where the game indexes
the map.** The substitution is legal at the point it was made and false one line
later, because **the inliner does not check whether the value it is substituting
depends on a name the loop reassigns.**

This is Task A29's family — *"the inliner never refused a value carrying `++`"* —
and a member of it that survived: **a value whose own base is reassigned inside
the loop it is substituted into.**

### 3. The condition still carries its assignments

One of the **21 rules that render an assignment or a comma effect inside a
condition**, already counted in `state/logic.md`'s ceiling. Known, and it is why
the head reads as it does. **Not this task's subject** — but it is why this rule
was where a reader would look.

---

## Why nothing caught it, and this is the part that matters

`ArbitraryCode.CardChanceDaily` is **checked by nothing**:

| Check | Reaches it? |
| --- | --- |
| `against_bare` — every call, read and string survives | **cannot see this**: it is a *drop* check. `t` is a compiler temporary, not a read, so losing it drops nothing it counts. |
| `against_bare_values` — page against bundle | **no.** Effects in a condition; it is among the 97 that cannot run. |
| `rules_against_the_game` — our rule against the game's function | **no.** Its `calls` list is empty; there is no `_customBlock_` counterpart to compare against. |
| the absurdity sweep | no — that judges values, and this produces none to judge. |

**Every check this project has is a drop check or a value check.** A rendering
that keeps every token and changes what they mean is invisible to all of them —
and *"0 missing of each kind across all 1,070 rules"*, the strongest guarantee in
the project, is silent here **by construction**.

## Part A — measure the blind spot before fixing anything

**How many rules are checked by nothing?** That is the number this task exists
to produce, and it is not currently known.

Cross the three lists: the 97 the value check cannot run, the rules
`rules_against_the_game` compared (337 at last count), and the corpus. **A rule
in neither list has no check of any kind**, and every one of them could be
carrying a defect of this shape.

**Report that number first.** It reframes everything else.

## Part B — the inliner must refuse a value it cannot keep true

**The rule: do not substitute a value whose base is reassigned within the scope
the substitution lands in.** `t = s.h[_]` may not be inlined into a loop whose
body assigns `s`.

**This is a refusal, not a rewrite.** Where the inliner cannot keep the value
true, it leaves the temporary alone and the rule reads `t = …` above the loop —
which is what the game wrote and is honest. **A left-behind temporary is not a
defect; a wrong loop is.**

**And extend Task A29's target rule to expression position.** A self-assignment is
never what the game meant, whatever position it is in. Establish what that costs
before doing it — Task A29 measured that dropping it in expression position
emptied an operand and left a rule ending on a bare `or`, so the fix is *do not
substitute into the target*, not *drop the assignment*.

## Part C — a check that can see a distortion

**A drop check cannot catch this and a value check cannot run it.** What can:

**The rendered loop and the bundle's loop must agree about what the bound is.**
That is narrower than a value check and it needs no environment — it is a
structural comparison between the parse tree and the rendered text, of exactly
the kind `against_bare` already does for calls and reads.

**Scope it to what is provable.** A loop's bound, and a name substituted into a
scope that reassigns its base, are both decidable on the tree. **Do not attempt a
general "does the rendering mean the same thing" check** — that is the value
check, and it already exists and already cannot run these.

---

## Part D — two things `new/` collects and does not say

The maintainer, 2026-08-30: *"does the new part also list the new sections and or
logic blocks that patch?"* **It collects both and shows neither properly.** Same
family as the rest of this task: **output that misleads by omission rather than
by error.**

### Sections are gathered and never printed

`new.json` carries `sections: []`. `index.md` has **no Sections heading at all** —
while sprite sheets, also empty, is answered in full:

> *"**None.** A sheet is one the image export placed under `Enemies/Sprites/`; any
> other new `sprite-*` picture is scenery or furniture and is in the table above."*

**One empty group explains itself and the other is silent.** A reader cannot tell
whether 1.20c added no sections or whether `new/` does not track them — and it
does. That is decision 41's principle exactly: silence leaves no way to tell a
finished pass from one the next patch outgrew.

**A new section is the largest thing a patch can bring** — a table the game did
not ship before, and what `sections-diff` leads with. Print it, and print "none"
when there is none.

### A new logic function is not a list of new rules

`rules: ['Thingies.Have_ban_i']` is flat, and on this patch that is fine because
one rule arrived. **On 1.19 → 1.20 it would not have been:** `RoyalG` arrived as
a whole new function carrying **63 rules**, and a flat list renders that as 63
bullets with nothing saying they are one arrival.

Decision 146 settled this for the changelog and the reasoning transfers:

> *"A repository or function that arrived or vanished whole gets a page too.
> **That is a patch's largest single statement and it was its least informative
> line**."*

So `new/` distinguishes **a function that arrived whole** from **rules added to a
function that already existed**. The changelog already computes that split;
**read it rather than deriving it again** — `new/` is a view over the
comparisons, and its own page says *"if it disagrees with the changelog, the
changelog is right."*

**Every group in `new/` answers, including with "none".**

---

## Part E — the changelog previews things that are not pictures

The maintainer, 2026-08-30, on what the app shows for 1.20b: *"not decodable yet
(archived as gzip -- Task A14)"* — *"that is for the scenes, its the same
thing."*

**Measured on 1.20b → 1.20c.** Of 30 redrawn assets:

| Kind | Count | Queued for an `<img>` preview? |
| --- | ---: | --- |
| IMAGE | 19 | correctly |
| TEXT — `.fnt` fonts | 6 | **yes, and it fails** |
| BINARY — `.mbs` | 5 | **yes, and it fails** |

**Eleven of thirty are not pictures, and all eleven render that message.**

### It is wrong three times over

- **Task A14 does not exist.** Absorbed into Task A16 (decision 86), and the gzip
  problem it names was fixed: decision 66 found every blob was a gzip stream
  under a `.png` name, and 98 seeded `cache/blobs/` with decompressed bytes.
- **The stated reason is not the reason.** `_viewable` decodes the blob and
  returns False when nothing holds a decodable picture. For these eleven it
  returns False because **they are not pictures at all.**
- **"yet" promises a fix that is not coming.** A `.mbs` will never be an image.

### And it is losing real news

**`scene-3.mbs` and `scene-78.mbs` changed in 1.20c** — two maps changed, which
is a patch fact worth reading, and the changelog rendered it as two broken image
slots. Same for `resources.mbs`, `behaviors.mbs` and `scenes.mbs`: **a change in
`resources.mbs` is how a monster's sheet mapping moves**, shown as a failed
picture.

### What to show instead, and the answer is different for each kind

**The maintainer, 2026-08-30: *"Fonts can be rendered as images, but how should
we render that a scene has changed?"*** Measured, and each kind already has an
answer this project holds and is not using.

**A font has a picture, and whether it moved is the news.** Every changed `.fnt`
has a `.png` beside it, and on 1.20b → 1.20c the two do not always move together:

| | metrics `.fnt` | glyphs `.png` | what happened |
| --- | --- | --- | --- |
| `font-101`, `font-107` | changed | **changed** | the letters were redrawn |
| `font-106`, `font-109`, `font-259` | changed | **unchanged** | **only the spacing moved** |

So a font renders **as its companion picture**, and says which of the two
changed. *"The font was redrawn"* and *"the font was respaced"* are different
patch facts, and both currently render as a broken image slot.

**A scene has a name, and we already parsed it.** `_scenes.json` holds 161
`id → name` entries, verified three ways (decision 74). So:

| Shown today | Known |
| --- | --- |
| `scene-3.mbs` | **`GrasslandaTown`** |
| `scene-78.mbs` | **`xSpaceaaTown`** |

**That is the whole answer to the maintainer's question.** A scene cannot be
rendered — 26 to 1,591 bytes of binary, and no parser — but *"`xSpaceaaTown`
changed"* is news a reader can act on, and `scene-78.mbs` is not. **The changelog
is printing a raw filename while the project holds the name**, which is decision
167's `TalentRepo` printing `**225**` over a row that said `Castle Convene`
underneath.

**A table says which report would show what moved.** `resources.mbs`,
`scenes.mbs` and `behaviors.mbs` are the tables the sprite and scene names come
out of. A change in `resources.mbs` is how a monster's sheet mapping moves —
point at the sprite report rather than showing a failed picture.

**So the rule: a non-image is a changed file, and the report says everything
already known about it** — its name where we have one, its kind, and what
changed that can be established without parsing it. **Only an IMAGE gets a
side-by-side.**

**Where a picture genuinely cannot be shown**, give the true reason and the
remedy: no decodable copy on this machine, and `images --version <label>` unpacks
it from the archived pak. **Never a task number.**

## Part F — click a redrawn image to see it large

*"I want to click on the images to see them zoomed in"* — **on the app.**

The side-by-side is small by design; the art is often a few dozen pixels.
Clicking either half opens it large.

**No lightbox library.** stdlib and jinja2, and the tokens and focus states are
already there from Task A42. **Both halves reachable**, since the point is old
against new, and **the keyboard closes it.**

Same template as Part E, which is why it is here: **one worker in
`changelog.html`.**

## Do not

- **Do not fix the condition rendering.** The 21 comma-effect conditions are a
  separate, counted subject; touching them here mixes two changes in one report.
- **Do not make the inliner more aggressive to tidy the output.** Its job is to
  be right, and a left-behind temporary is the correct answer where it cannot be.
- **Do not change `_rules.json` without saying by how many rules.** It is
  archived, `logic-diff` compares it, and this moves the baseline.
- Do not report the blind-spot count as an estimate. Cross the real lists.
- **Do not preview a non-image as an image**, and never blame a task number for
  a failure. Say what changed and what kind it is.
- Do not add a dependency for Part F.

## Verification

- **The number of rules checked by nothing**, stated first, with how it was
  derived.
- `ArbitraryCode.CardChanceDaily` renders a loop whose bound is fixed, and you
  paste it beside the bundle's source.
- The self-assignment is gone, corpus-wide; say how many sites.
- The new check runs over all 1,070 rules and reports what it found — **including
  zero, which is a real result.**
- How many rules changed in `_rules.json`, and `against_bare` still reporting
  **0 missing** of each kind.
- Tests, `ruff`, `mypy --strict` clean.

## If you need more

`context/decisions/logic.md` — the inline-map entry for what Task A29 fixed and
why it stopped at statement position; decision 46 for the seam it stopped at;
`context/state/logic.md` for the 97 that cannot run and the four checks' current
numbers; `core/logic/rewrite.py` for the inliner; `core/tools/checks/against_bare.py`
for the shape a structural check takes here.
