# Task A117 — Decide whether the 683 side-effect functions are rendered

**A question for the maintainer, with an example rendered.** Task A115 took the
value-returning functions and left these deliberately; nothing here is work until
the question is answered.

## What is left

Measured on 1.21 (`47a60ba994e6`), after 115:

| | distinct | rendered | left |
| --- | ---: | ---: | ---: |
| `_customBlock_*` that return nothing | 66 | 14 | **52** |
| `_event_*` | 463 | 0 | **463** |
| `_customEvent_*` | 168 | 0 | **168** |
| **total** | **697** | **14** | **683** |

The 14 already in the corpus are there because they have a string chain in them,
which is the corpus's own test and has never been about whether a rule returns
anything. **So the line "a rule returns a value" is not one the corpus already
draws** -- 115 drew it for the whole-function mode only.

The 683 are **6,200,986 characters of source** -- 5,613,626 of it the event
handlers. The whole rendered corpus, all 1,678 rules of it, is cut from
**1,298,372**.

## What one looks like

`_customBlock_ResourceGather`, 514 characters, one of the smaller ones:

```python
if save.PixelHelperActor[3].ActorEvents_201._GenINFO[29] != 0
        and save.PixelHelperActor[3].ActorEvents_201._GenINFO[35] > 0:
    ColosseumAction(0.1, "multi", "ShowBonus")
if "Fish" in e and save.QuestComplete.Walupiggy3 == 0
        and save.QuestStatus.Walupiggy3[0] == 2:
    save.QuestStatus.Walupiggy3[0] = 3

calls: ColosseumAction
reads: PixelHelperActor, QuestComplete, QuestStatus
```

And `_event_TreeNode`, a handler, which is what all 631 of them look like:

```python
if this.wrapper.enabled and e == 5 and MovementBlocker() == 1:
    Engine.engine.gameAttributes.MenuType2 = 92

calls: MovementBlocker
```

The larger ones are runs of engine calls and nothing else: `MonsterKill` renders
to **21,662 characters** of drops, sounds, spawns and counters, and
`initialize3` is 84,747 characters of source.

## The question

**Is a run of side effects the same document as a rule?**

Everything the corpus says about itself is that it holds the game's rules, and a
rule is checkable: the value check runs it against the game's own answer, the
changelog reports it as arithmetic that changed. **None of that can be done to a
function that returns nothing.** `ResourceGather` above is a real and useful
statement of what the game does when you gather a resource, and it is not a
formula, and no check this project has can ever run it.

Three answers, and no more work happens until one is chosen:

1. **They are a second document.** A behaviour reference, written beside the
   rules and not in `_rules.json`: cross-linked, greppable, and never counted as
   corpus or compared as arithmetic. The rule count stays honest and the
   behaviour is on a page.
2. **They are the same corpus, marked.** 112's precedent, one step further: they
   land in `_rules.json` with a mark saying they compute nothing, the way the 41
   presentation rules carry what they draw. The count goes from 1,678 to roughly
   2,361 and every reader of that number has to know what is in it.
3. **They stay out, and this file records that they were measured.** Cheapest,
   and the boundary is then written down rather than being an accident of what
   `scan` happens to find.

**Whichever it is, the event handlers and the `_customBlock_` procedures go
together.** They are the same kind of thing measured two ways, and splitting
them would put `MonsterKill` in one document and `_event_KILL` in another.

---

## Answered, 2026-09-08: they stay out, and this is the measurement

**Answer 3.** Recorded as decision 257 in `.claude/context/decisions/logic.md`,
stated as a rule in `core/logic/dispatch.py`, and pinned by two tests against the
bundle.

The table above reproduces exactly on `47a60ba994e6`. `6,200,986` reproduces too
and is the **largest** definition of each repeated name; the pipeline's own rule
keeps the **first**, which is `5,687,019`. Three things this brief does not say,
all of which bear on reopening it:

- **The name is not the unit.** 631 handler names are **1,391 definitions** --
  `_event_Updating` 37 times with 36 different bodies, `_event_Portal1` 144
  times. Keying on the name drops 928 silently. They resolve: matching each
  handler's prototype object literal against its class's `__name__` names **all
  1,391 across 212 classes with no collisions**, so the honest volume is 1,443
  documents and 9,147,826 characters -- 7.0 times the 1,298,372 the corpus is
  cut from.
- **The argument that carried 115 is not here.** 49 unrendered functions called
  from 908 sites, reached by 356 rules, became **17 of the 683 from 39 sites**,
  reached by 24 of 1,678.
- **The output is not fit to publish, and it is the renderer and not the
  subject.** All 683 render in 189 seconds without a failure, but 498 carry the
  compiler's temporaries raw and **271 lines across 40 are malformed** --
  `if null == g = 59:`. The corpus ships 6 such lines in one rule today; see
  `.claude/tasks/render-an-assignment-used-as-an-expression-with-its-parentheses.md`.

**The constraint this brief sets holds.** Splitting the blocks from the handlers
looked attractive -- the 52 blocks are uniquely named and called from the corpus,
the handlers are neither -- but `_event_KILL` is 211 rendered lines of drop logic
that *also* calls `MonsterKill`, not a forwarder to it.

**What would reopen it: a renderer that renders a statement.** `LevelUp` reads
well and says something true about the game. Two thirds of the rest states the
minifier's plumbing as though it were the game's.
