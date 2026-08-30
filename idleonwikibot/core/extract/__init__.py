"""Stage 1: the game's JavaScript bundle, turned into JSON nothing downstream
has to parse.

The bundle is 24 MB of minified code shipped inside an Electron archive. This
package finds the zero-argument functions that return data tables, evaluates the
narrow subset of JavaScript they use, and writes one file per section under
`generated/sections/<version>/`.

Two properties are load-bearing. **Sections are discovered, never listed** -- a
hand-maintained registry loses 481 items silently the day `ItemDefinitions6`
appears. And **a candidate that cannot be evaluated is
recorded as failed with its reason**, never skipped, so a section a patch breaks
shows up in the report instead of quietly becoming absent.

`generated/sections/` is the boundary the rest of the project depends on.
Nothing after this package ever sees JavaScript, which is what lets a repository
be tested against a small literal fixture rather than a 24 MB file.
"""
