# Task A38 — Ask the game ourselves

**The maintainer, 2026-08-29:** *"I think we can go one step further and make our
own oracle."* They are right, it is buildable, and Task A35 established both why
it is worth doing and exactly how.

Task A35 delivered the offline half: `python -m idleonwikibot.tools.oracle` checks
our rules against 431 answers `idleon-efficiency` recorded from a running client.
**87 agree, 2 disagree and both rest on save state.** This is the other half, and
it removes every limit the recorded set has.

## Why the recorded set runs out

| | |
| --- | ---: |
| Recorded values | 431 |
| — a parseable `callFunction` | 353 |
| — naming a function *and* branch our corpus holds | 224 |
| — running without a read this checker had to invent | 130 |
| — **actually compared** | **89** |
| Values recorded against a function we have no rule for | 129 |

And the pairing costs accuracy even when it works: the recordings run
2026-08-24 08:02 to 2026-08-25 05:39, the paired save is 2026-08-25 00:32, and
both disagreements are values that moved with sixteen hours of play. **A live
oracle asks the running game and the running save at the same instant**, so that
whole class of doubt goes.

## It is a thin wrapper, and this is measured

`idleon.callFunction` is not another project's computation. From
`Downloads/idleon-efficiency-main/sub-projects/game-debug-tool/idleon-debug-server.js`:

```js
callFunction: function(functionName, ...args) {
    const cleanName = functionName.startsWith('_customBlock_')
        ? functionName : '_customBlock_' + functionName;
    for (const actorKey of Object.keys(this.allScripts)) {
        const actor = this.allScripts[actorKey];
        if (actor && typeof actor[cleanName] === 'function') return actor[cleanName](...args);
    }
}
```

It attaches to the Steam client over the **Chrome DevTools Protocol** on a
debugging port, injects a helper that reaches
`window.frames[0].__idleon_cheats__["scripts.ActorEvents_124"]`, and calls
`_customBlock_<Name>` directly. So an answer is the game's own function on the
game's own state, and a disagreement means our rule is wrong. Nothing else in
this project can say that.

## The prize, which is bigger than the checking

**The bundle defines 236 `_customBlock_` functions and our corpus covers 57.**
The other 180 -- `MainframeBonus`, `ArcadeBonus`, `Companions`,
`StampBonusOfTypeX`, `GetTalentNumber` and 175 more -- take their arguments
straight, with no string key to dispatch on, so `logic/dispatch.py` has never
seen them. That is a **larger ceiling than the 203 rules the value check still
cannot run**, and a live oracle is the only thing that could ever check one.

## What to build

- A CDP client. Python's standard library has no WebSocket, so it is either
  ~120 lines of RFC 6455 over `socket` or a new dependency -- **ask** (decision:
  no new dependencies without asking). The HTTP half (`/json` to list targets)
  is `urllib`.
- `python -m idleonwikibot.tools.live_oracle --port 9223`, which asks the game
  the same calls `tools/oracle.py` reads from disk, and compares against our
  rules run on the *live* save.
- **Record every answer it gets**, into `outside_data/oracle/`, stamped with the
  build hash and the save's `TimeAway.GlobalTime`. An answer is only takeable
  while the game is running, exactly as a bundle is only takeable while Steam has
  it (decision 85).

## Do not

- **Do not write to the game.** This reads. A `callFunction` that sets state is
  editing the maintainer's account, and one that looks like a read and is not is
  the worst kind.
- **Do not compare an answer the runner had to invent a read for.**
  `tools/oracle.py` already counts those apart and the same rule binds here.
- Do not assume a function's arguments. `_customBlock_ArcadeBonus(54, 0)` takes
  a number; some take a string first. Read the definition.

## The maintainer has to start the game

`--remote-debugging-port` is a launch flag, so nothing here can be verified
without them running it. That is why Task A35 stopped where it did rather than
shipping a client nobody could run.

## If you need more

`tools/oracle.py` for the offline half and the pairing;
`state/findings.md` under Task A35 for the 236-against-57 measurement;
`save/dating.py` for how a save is tied to a build.

---

## What landed, and where this brief was wrong

**Status: done, 2026-08-29**, and not in the shape written above. The decisions
are in `context/decisions/identification.md` under "Task A38's decisions"; the
measurements are in `context/state/findings.md`.

**The brief's whole mechanism was wrong, and it was checked rather than
assumed.** It rests on `idleon.callFunction` reaching the game through
`window.frames[0].__idleon_cheats__`. That global occurs **zero times in the
shipped bundle** -- it is injected by a cheat loader into a patched client. The
game was launched with `--remote-debugging-port` to find this out: the protocol
answered, the page was there, and the handle was not.

**The live client was the wrong target anyway.** The maintainer, mid-build:
*"Can we not create our own dummy save loader?"* A live client needs the account
logged in, claims its idle time on every run, cannot go in the suite, and is not
reproducible. The CDP client and the debugger scope-walk that solved the closure
problem were both working, and both were deleted.

**What replaced it is better than what was asked for.** `N.js` runs in Node in
under 300 ms with stub DOM; one spliced accessor makes the module scope
reachable; a stub engine answers from a real save and the extracted sections.
237 rule functions, offline, reproducible, in the suite.

**The 180 uncovered functions this brief was written for are now reachable** --
but reaching them and *checking our rules against them* are two jobs, and only
the first is done. The second is Task A39.

**The prize table in this brief is superseded.** 130 of 353 recorded answers are
reproduced exactly, not 89, and the pairing problem it worries about is smaller
than it looks: a difference in this comparison is never about one of our rules,
because no rule of ours takes part.
