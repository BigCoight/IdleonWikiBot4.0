"""One table of the game's data: repositories, one per file, discovered not listed.

A repository knows which extracted sections it needs, how to turn their rows into
models, and what its key is. It reads JSON and never the bundle -- the other half
of the stage boundary `models/` keeps.

They are **discovered** by walking this package (`registry.py`), so adding a data
type is one new model file and one new repository file with nothing registered by
hand. Dependencies between them are declared as annotated attributes and resolved
topologically by `Loader`, so a repository that needs another simply names it.

A row that will not build raises; the repository records a `version.problem(...)`
and moves on. One bad row must not lose the other four hundred, and it must not
pass unnoticed either.
"""
