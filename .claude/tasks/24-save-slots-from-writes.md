# Task 24 — Infer the save slots from what the game writes into them

**Status: ready. This reopens decision 76, deliberately.** That decision closed
the numbered save slots as a dead end on 2026-08-25, and it was right on the
evidence it had. Two things changed.

**The premise changed.** The fallback was always "ask the developer" — decision
67, and the whole question list. The maintainer, 2026-08-27: *the developer has
no documentation on it.* So there is no answer waiting to be asked for, and
inference is the only route left rather than the lazy one.

**And its stated route was mis-measured.** Decision 76 said *"naming these needs
the game's writes"* and left it there. Measured now:

| Where | Indexed writes |
| --- | ---: |
| The deciphered rules corpus | **22**, across 2 containers |
| The bundle itself | **8,138**, across **949 distinct slots** |

The rules corpus holds *formulas*, which read. The writes are in game-loop and UI
code the decipherer never covered. Anyone starting from decision 76's sentence
would have looked at the 22, found nothing, and closed it again.

## What can be inferred, and from what

There is **no save file** — the save is in the cloud and nothing local holds a
sample — so real values are not available. Everything below is read off the code.

Write sites, by container, on the current build:

| Container | Distinct indices written |
| --- | ---: |
| `NodeLength`, `NodeX`, `NodeY` | ~1,685 sites each |
| `OptionsListAccount` | **471 indices** |
| `OptionsList` | 22 indices, 638 writes on `[6]` alone |
| `Platforms`, `NONdummies`, `GemItemsPurchased`, `Gaming`, `Divinity` | smaller |

Five kinds of evidence, strongest first. A proposal states which it rests on:

1. **What is written.** `OptionsList[5] = …MinigameHiscores[0]` says the slot
   holds a minigame hiscore. This is the strongest and it is the reason this task
   exists.
2. **The shape of the write.** `OptionsList[1] = asNumber(OptionsList[1]) + 1` is
   a counter, whatever it counts. A slot only ever set to `0` or `1` is a flag.
3. **The enclosing function's name.** The bundle's function names survive
   minification and are meaningful.
4. **Slots written together** in one function are usually one feature.
5. **Reads beside something named** — the existing analysis, now as corroboration
   rather than the main line.

## Use the parser, not a regular expression

A regex over minified JavaScript returns `'3)'` and `'0)}}else this._GeneralINFO[88]=0'`
— fragments cut through the middle of expressions, which is the same failure this
project has now hit three times in a different costume.

`extract/` already parses the whole bundle with tree-sitter. Extend that: find
assignment nodes whose target is an indexed `getGameAttribute`, and take the
right-hand side as a **node**, with its enclosing function.

## Propose. Do not bind.

Decision 22 governs and has not moved: a confidently wrong *good-looking* name is
worse than no name, because `OptionsListAccount[42]` admits it is unidentified
and `dailyResetHour` does not. Decision 24 too — no proposal from a size or shape
coincidence alone.

So the shape is the established loop: a tool writes ranked proposals with their
evidence to `docs/`, the maintainer confirms into `overrides/`, and the next
round has better ground. Twenty a round; a short round is the right outcome when
the evidence runs out.

**Report the ceiling.** Say how many of the 949 slots got a proposal, how many
were written only with constants and are therefore unnameable this way, and how
many are read but never written — that last group is the one this method cannot
touch at all, and it is the honest limit.

## Verification

- The extraction is AST-based; no proposal rests on a text slice.
- Every proposal shows the write it came from and names its evidence kind.
- Nothing reaches `overrides/` unconfirmed.
- The counts reconcile: slots written, slots proposed, slots unnameable, and
  slots read but never written.
- `OptionsList[5]` and `OptionsList[1]` come out as a hiscore and a counter, or
  the report says why not — they are the two this brief claims are legible.
- Tests, ruff, mypy clean.

## Do not

- Re-derive decision 76 as a fresh finding. It was correct and is being reopened
  on stated grounds; amend it rather than contradicting it silently.
- Name a slot from its container's shipped namesake. `save.Research[12]` is the
  player's research levels, not row 12 of the shipped `Research` table — that
  route produced confident wrong labels 13 times in 14 and is why 76 was closed.
- Widen this into the containers that are never written. Report them and stop.

## If you need more

Decisions 22, 24, 65, 67 and 76 in `context/decisions/identification.md` and
`foundations.md`; `docs/architecture.md` for what the earlier attempt measured;
`extract/` for the parser this rests on.
