# Task 37 — The app works and looks like a debug page

**Status: ready, queueable.** The maintainer, 2026-08-29: *"progress bars,
buttons, anything to make it not look so industrial."*

Task 07 built three views and Task 20 added the command runner. Nothing has
touched `app/` since, and it shows.

## Where it starts from

| | |
| --- | --- |
| Templates | 8 files, 40–160 lines |
| **All styling** | **68 lines** in `base.html`'s one `<style>` block |
| CSS files | none |
| Design tokens | `--ink --dim --bg --panel --border --accent --warn --mono` |

So there is a small token system and almost nothing built on it. That is the
foundation, not a thing to replace: keep the token names, add to them.

## Constraints, and they are not negotiable

- **No new dependencies.** stdlib plus jinja2, as decided for Task 20. No CSS
  framework, no icon package, no JS library — the app runs offline against a
  local archive and must keep doing so with nothing fetched.
- **Hand-written CSS in files the app serves**, not a build step. There is no
  bundler here and adding one is a bigger decision than this task.
- **The four views keep working.** Changelog, rules, data, commands. This is a
  reskin, not a rewrite, and a view that stops working is a failure however good
  it looks.

## Progress bars: only where there is progress

`store/update.py` already takes a `Progress` callback, *"called with each step as
it starts"* — steps, not proportions. A bar needs a denominator, and most
commands have none.

**Where a real count exists, show a real bar:**

| Command | Denominator |
| --- | --- |
| `export` | ~150 repositories |
| `images` | ~15,000 files |
| `sprites` | 219 sheets |
| `archive capture` | steps, but they are named and finite |

**Where it does not, show the step, not a bar.** A bar that fills at a made-up
rate is a lie about the one thing the reader is watching it for, and this project
does not ship those. A spinner with the current step's name beside it is honest
and reads better than a fake 60%.

Emitting a count where one exists may mean touching the command, not just the
page. **That is in scope** — but say which commands you changed and keep the
terminal output readable, since it is the same stream.

## What "not industrial" means here, concretely

Not a theme change for its own sake. Six things are actually awkward:

1. **The captures table is 49 rows now.** It was designed for seven. Group by
   major version, or page it, or collapse — but 49 flat rows is the single
   worst thing on the site.
2. **Commands are a flat list of 22.** They already carry tiers —
   `reads`, `writes-generated`, `writes-archive` — and the page does not use
   them. Tier *is* the grouping, and it is already computed.
3. **Buttons look like links.** Running a command and reading a page are
   different acts and look identical.
4. **The destructive path needs to feel destructive.** Typed confirmation is
   there; it should be obvious before the typing, not after.
5. **Streaming output is undifferentiated text.** An error line and a progress
   line read the same.
6. **No empty states.** A view with nothing in it should say so, not render an
   empty table.

## Do not

- Add a dependency, a build step, or a web font fetched from anywhere.
- Change what a view *says*. The changelog's content is settled by Tasks 21, 26
  and 29; this is how it looks, not what it claims.
- Animate anything that costs a reader time. A run that takes four minutes does
  not need a page that takes two seconds to settle.
- Fake a progress bar. Named above and it is the one that matters.

## Verification

- All four views render, and the command runner still streams, refuses a second
  run, and demands typed confirmation where it did before.
- A bar appears only where a real count backs it; every other long command shows
  its current step. Say which commands gained a count.
- 49 captures render without scrolling past 49 rows.
- The 22 commands are grouped by their existing tier.
- Works with no network: no external font, script, or stylesheet.
- Tests, ruff, mypy clean.

## If you need more

`context/decisions/app.md` for what the app is and is not; decisions 151–153 for
the command runner's tiers and confirmation; `app/server.py` for routing and
`templates/app/base.html` for the tokens.
