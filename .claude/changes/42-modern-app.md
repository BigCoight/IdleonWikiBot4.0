---
task: 42
bump: minor
format: false
---
- The app shows a **real progress bar** where a real count backs it. It is
  driven by parsing the command's own streamed output, so the terminal and the
  page read the same number and nothing was added to the CLI to feed the
  browser. A test lifts the pattern out of the template and feeds it real
  output, so the two cannot drift apart silently.
- A design system built on the eight existing colour tokens rather than
  replacing them: a type scale, spacing on a 4px grid, focus and hover states,
  and a **dark theme that follows the OS setting**.
- **The game's art keeps a light plate in dark mode.** Its sprites are drawn for
  a light canvas and many are dark line art on transparency, and the view that
  shows them exists to decide whether a picture was redrawn.
- Command forms are stacked fields -- name, control, help -- instead of three
  columns of a table, so the input is the widest thing on its row rather than
  the narrowest, and a focused field looks focused.
- The navigation marks the page you are on, sub-pages included.
- **A run strip on every page**, showing what is running and how far along.
  One run at a time is enforced across every tab and the terminal alike, so a
  run started anywhere now shows up everywhere rather than surfacing as a
  refusal you could not have predicted.
- Long tables keep their tight rows and gain sticky headers, so a 500-row view
  still says which column you are reading.

`format: false`: this touches six templates, one server route and one test file.
No exported data is produced by any of it.

Still no dependency, no build step, and nothing fetched from a network -- the
app runs offline against a local archive, and no template references an external
host or font.
