"""IdleonWikiBot 4.0 -- Legends of Idleon's game data, read out of the shipped bundle.

Ten subpackages, in pipeline order: :mod:`extract` parses the minified JavaScript,
:mod:`models` and :mod:`repos` turn its JSON into validated rows, :mod:`export`
writes them out, :mod:`logic` rewrites the game's compiled formulas, :mod:`diff`
compares two versions, :mod:`store` archives them, :mod:`app` serves them,
:mod:`tools` mines the evidence a human then confirms, and :mod:`cli` is how any
of it is run.

Nothing is imported here on purpose. Every module in the tree may import
:mod:`idleonwikibot.paths`, so anything this file pulled in would sit underneath
the whole codebase and become a cycle waiting to happen.
"""
