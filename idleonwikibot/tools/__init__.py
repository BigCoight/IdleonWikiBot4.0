"""Evidence miners. Every one of them proposes; none of them decides.

These are the cyclical half of the project (`overrides/`): a tool gathers what
the game's own code says, writes a ranked proposal with its evidence to `docs/`,
and a human confirms what they believe into a TOML override -- which then makes
the next run's evidence better.

The rule that makes them worth running is that **a generated report never writes
a binding**. Size coincidences are not evidence: 127 asset families match some
repository's row count exactly and almost all of those matches mean nothing. A
tool that quietly promoted one of those to a fact would be worse than no tool.

They are commands, not libraries: `python -m idleonwikibot.tools.<name>`.
"""
