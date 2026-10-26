"""Real cloud saves, read the way the game's own serialiser wrote them.

A fifth input, beside the bundle, the pak, the archive and the overrides. It is
the only one that carries what a *player* holds rather than what the game ships,
and it is therefore the only route to the 199 slots whose container the game
never writes at all -- the ceiling every code-reading method stops at.

Two modules, and the split is the same one the pipeline uses everywhere:

- :mod:`save.state` turns one file into values, using the key table the game
  itself ships (``_savekeys.json``). Nothing here infers a mapping.
- :mod:`save.dating` says *when* a save was taken and *which build* it belongs
  to, from evidence in the save and in the bundle rather than from a filename.

**One account.** Every file under ``tests/fixtures/outside_data/saves/`` is the same player, so
a slot that is 0 in all four may be content nobody here has reached. Anything
that counts zeros says so.
"""
