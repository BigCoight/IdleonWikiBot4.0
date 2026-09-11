"""Evidence miners. Every one of them proposes; none of them decides.

These are the cyclical half of the project (`overrides/`): a tool gathers what
the game's own code says, writes a ranked proposal with its evidence to
`reports/`, and a human confirms what they believe into a TOML override -- which
then makes the next run's evidence better.

The rule that makes them worth running is that **a generated report never writes
a binding**. Size coincidences are not evidence: 127 asset families match some
repository's row count exactly and almost all of those matches mean nothing. A
tool that quietly promoted one of those to a fact would be worse than no tool.

They are commands, not libraries:
``python -m idleonwikibot.core.tools.<group>.<name>``.

## The six groups, and how they are drawn

Grouped by **what each module imports and reads**, not by what its filename
suggests, because two of the obvious readings are wrong:

* `where_used` looks like a report for a human and is not. Nothing runs it; it
  exists because `port_coverage` imports it, so it sits with `port`.
* `shipped_names` is the same shape -- imported only by `reports.question_finders`.

| Group | What its modules read |
| --- | --- |
| `checks/` | the bundle's own parse tree, beside the rendered pages |
| `assets/` | the asset catalogue and the sprite sheets |
| `saves/` | a real save and the writes the bundle makes to it |
| `scenes/` | one decoded map file, and the sheets its actors are drawn from |
| `port/` | the 3.0 fork's source, beside this project's |
| `reports/` | the corpus, to ask a question a person can answer |

`checks/` is fifteen of the thirty and 4,029 of the 10,001 lines. It is one
subject taken to several depths, not several generations of one tool:
`against_bare` asks whether every name survives, `against_bare_numbers` every
constant, `against_bare_arithmetic` every operator, and `against_bare_values`
evaluates both sides because none of the first three can see a precedence
error. `distortion` asks the question none of those five can: a rendering that
keeps **every** token and still means something else -- a loop bound the body
moves, a name assigned to itself -- which a drop check cannot see and a value
check cannot run on the rules that have it. Each docstring names what the one
before it cannot catch. **They are not consolidated, and must not be.**

`reports/` shares a word with the `reports/` directory at the top of the package.
That is deliberate and it is this tree's existing habit: `logic/` writes
`exported/<v>/logic/`, `export/` writes `exported/`, `sprites/` writes
`.../Sprites/`. The code and the thing it emits carry one noun. There is no
ambiguity in an import line, because the written reports are markdown and are
never imported.
"""
