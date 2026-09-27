# Task A20 — Run every command from the app

**Status: ready.** The maintainer asked for a GUI on 2026-08-24 and Task A07 built
a *viewer* — changelog, rule browser, data browser. This is the other half: the
17 commands, runnable, with their output on screen.

## Do not hand-write 17 forms

**87 arguments across 17 commands.** A hand-built form for each is 87 chances to
drift from the CLI, and every new command would need remembering.

Every command module already exports `add_parser(subcommands)` (decision 104), so
**the parser tree is introspectable**. Walk it: `parser._actions` carries `dest`,
`help`, `type`, `choices`, `required`, `default`. Generate the form from that, and
a new command gets a form the day it is added, with the same help text the
terminal shows.

This is the difference between a GUI that rots and one that cannot. If argparse's
private `_actions` is the only route, say so plainly in a comment rather than
pretending it is public API — the alternative is a second declaration that goes
stale, which is worse.

## Run the real command, in a subprocess

Not the handler in-process. Three reasons, and the third is the one that matters:

- A crash takes down a worker, not the server.
- Output streams naturally instead of needing capture plumbing.
- **The GUI provably runs what you would have typed.** Show the exact command
  line above the output. A GUI that quietly takes a different code path than the
  CLI is a second implementation nobody is testing.

`ThreadingHTTPServer` is already in use, so a long run does not block the page.
`update` takes minutes: **stream the output as it arrives**, do not buffer it to
the end. Chunked transfer encoding does this with no new dependency.

**No new dependencies.** The app is stdlib plus jinja2 and stays that way.

## The part that needs care: this app can now destroy things

Today the app only reads. After this it can run `archive forget`, `update
--force` and `release`. **A button is far easier to press by accident than a
command is to type**, and `archive/` is the one directory with no second copy.

So, and this is not optional:

- Anything that writes to `archive/` or deletes anything asks for **typed
  confirmation** — the capture's label, not an OK button.
- `--force` is never a checkbox that can be ticked in passing. Treat it the way
  the CLI does: an explicit, deliberate act with its consequence stated.
- **One run at a time.** Two concurrent `update`s would interleave writes into the
  archive. Take a lock and say plainly what is running when someone tries a
  second.
- Every run is recorded — command line, exit code, when. A GUI that makes actions
  easy needs a record of what it did more than a terminal does, because the
  scrollback is gone.

**Ask before deciding** whether the destructive commands appear at all. Hiding
`archive forget` from the GUI is a defensible answer.

## Shape

- A command list, grouped the way the board thinks about them: capture and
  compare, extract and export, inspect, maintain.
- A form per command, generated.
- A run view: the command line, streaming output, exit code, elapsed.
- The three existing views stay exactly as they are. This is a fourth thing the
  app does, not a rewrite of it.

`update` finishing should offer the changelog it just wrote — that is the loop
the maintainer actually runs, and the two halves are currently separate.

## Verification

- Every one of the 17 commands is reachable, and its form was generated rather
  than typed. Adding a command to `cli/` makes it appear with no other change —
  prove that with a test, not by inspection.
- A long command streams: output appears while it runs, not at the end.
- A second run while one is in flight is refused with a clear message.
- A destructive command cannot be triggered without typed confirmation.
- The command line shown matches what actually ran, character for character.
- Tests, ruff, mypy clean.

## Do not

- Reimplement a command's logic in the app. If the GUI needs something the CLI
  cannot do, that is a gap in the CLI.
- Add a dependency.
- Let a form silently drop an argument it did not understand — fail loudly, the
  same as everything else here.

## If you need more

`context/decisions/app.md` for what the app is and is not; decision 104 for the
`add_parser` convention this rests on; `app/server.py` for the routing.

---

## Decided, 2026-08-26 (Task A20, decisions 151-153)

**The brief's counts were stale.** It says "87 arguments across 17 commands".
Measured off the parser: **17 top-level commands, 20 runnable leaves** (`archive`
carries four), **102 arguments**. The gap is `sprites` (7, which postdates the
brief) and `archive`'s four leaves (16). The forms cover 102.

**Which commands appear.** All but three, tiered by what they cost at worst.
Withheld: `archive forget`, `release`, `app` -- each listed on the page with its
reason, and all three still run from the terminal. A command nobody has
classified appears but is treated as destructive, which is the fail-safe
exception to this project's fail-loud rule and is argued in decision 152.

**Confirmation** is the capture's own label typed back, and `--force` sits in its
own block and pulls any run up to typed confirmation. **One run at a time**, a
second refused by name. **Every run recorded** to `generated/runs.jsonl` --
`generated/` rather than `archive/`, because losing the log costs the history and
nothing else.

## What this found that the brief did not anticipate

- **A circular import.** `cli/app.py` imports `app.server` so the `app` command
  can start it, and `app.server` imports `app.commands`, which needs
  `cli.build_parser`. The dependency genuinely runs both ways. `build_parser` is
  imported inside `every_command()` rather than at module level, with the reason
  written where it is done. `mypy` cannot see this -- only
  `tests/test_imports.py` can.
- **`tests/test_cli.py` had been missing `sprites` since it landed.** Its
  `COMMANDS` tuple is hand-written and the test only asserted that the names it
  knew appeared in ascending order, so a registered-but-unlisted command passed
  silently. Now asserts the set. This is the drift the generated forms exist to
  prevent, found in the one place that was still hand-maintained.
- **Chunked encoding needs HTTP/1.1**, and `BaseHTTPRequestHandler` defaults to
  1.0. Safe to raise here because `_send` has always set an accurate
  `Content-Length` on every other response.
