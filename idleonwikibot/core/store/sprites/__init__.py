"""Turning one capture's sprite sheets into animations.

Sits where :mod:`store.images` sits and for the same reason: :mod:`sprites`
knows how to cut a sheet and write a GIF, and knows nothing about where a
capture's bytes live. That answer is the messy half -- an archived pak, the
frozen blob store, the cache -- and it is already solved once, so this reuses
it rather than re-deriving it.

Everything a monster's animation needs comes out of the **archive**, which is
what lets this run for a capture whose sections are long gone:

======================  ====================================================
which sheet, what it is ``AssetRepo``: ``namedBy: Sprite`` and its display name
how many frames         ``AssetRepo.frames``, from the resource table
where walking starts    ``MonsterRepo``: ``movingFrame`` and ``deathFrame``
which world             ``MonsterMapRepo``, for 112 of 223; the rest go to
                        ``_other``
the grid                nowhere -- detected, or overridden by hand
======================  ====================================================
"""
