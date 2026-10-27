"""What a map's own code says about how it looks, which its file does not.

A ``scene-<id>.mbs`` places an actor and states its position, scale, layer and
order, and nothing about its appearance beyond which actor type it is -- see
:mod:`extract.maps`. It says nothing at all about the ground those actors stand
on. Both answers are in the map's own compiled behaviour,
``scripts.SceneEvents_<id>``, and this reads the two of them.

**Which picture each thing shows.** The actor type names one sprite and the
sprite has up to 121 animations, so the map alone cannot say whether a piece of
``Scenery`` is a shop or an anvil.

**The scene's own compiled behaviour says it, by instance.** Each map has a
``scripts.SceneEvents_<id>`` in the bundle, and inside it::

    c.getActor(3).setAnimation("Woodsman")
    c.getActor(7).setAnimation("Furnace")

``getActor(3)`` is the instance's ``aid``, which is the number the map file gives
it and the number in its name. So the two halves join on a number both sides
state, and nothing here has to be inferred from position or from order.

**This is a different source from the map file and is kept apart from it.**
Anything reading it gets a name that came from the game's code rather than from
the map, and :mod:`extract.maps` records it under a field that says so. Two ways
it falls short, both counted rather than smoothed over:

* **A call can be conditional.** ``x ? setAnimation("Tired_Mole") :
  setAnimation("Clown")`` gives an instance two candidates, and both are kept --
  picking one would be choosing a picture the game chooses at run time.
* **Not every instance is named.** The ones that are not are left with nothing,
  which is the honest answer for an instance whose picture this cannot reach.
  It is not a shape this reader misses: **every one of the 351
  ``getActor(...).setAnimation`` calls in the bundle takes a string literal**,
  so an instance with nothing here has nothing to find.

**Which terrain it is drawn on.** A map is one painted image -- the earth, the
platforms, the trees -- and the scene names it by number::

    a.engine.getGameAttribute("Platforms")[1] = 10

which the ``Backgrounds`` actor turns into ``Plat10.png``. The game ships 217 of
those. Nothing in the map file mentions any of it, and without it a decoded map
comes out as its furniture and its people floating on an empty background.

**How it is arranged.** ``setAnimation`` is one of twenty-five calls a scene
makes on an actor its file placed, and the rest are just as much a statement
about how the map looks::

    c.getActor(14).setY(374)
    c.getActor(14).growTo(2, 2, 0)
    c.getActor(31).recycleActor()

A picture built from the file alone draws the first at a position the game
overrides, the second at half the size, and the third at all. There are **1,496
such calls across 161 map behaviours**, and every one of them joins to an actor
the file places.

**Not every call is layout.** Twelve of the twenty-five are read here; the
others say nothing a still picture can show -- ``fadeTo`` and ``set_alpha`` are
a change over time, ``makeAlwaysSimulate`` is about what the engine keeps
running, and ``getZIndex``, ``getY`` and the other readers ask rather than
tell. A call is read where it changes where an actor is, how big it is, which
picture it shows, what colour it is, whether it is drawn, or where in the draw
order it sits.

**Only ``init`` counts.** It runs once as the map loads, so what it says is the
arrangement the map has when a player arrives. The same calls appear in
``_event_Drawing`` and the rest, where they are animation rather than layout --
of 309 ``setY`` calls, 277 are in ``init`` and the other 32 move something while
the game is played. A picture that honoured those would be drawing one moment
rather than a place.

Calls are attributed to a scene by **which scene's prototype they sit inside**,
not by which one is nearest. ``scripts.ActorEvents_*`` also calls ``getActor``,
and an actor behaviour's call is about whichever scene is loaded -- so
attributing by proximity would put one map's furniture on another's.
"""
