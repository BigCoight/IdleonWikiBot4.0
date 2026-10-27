"""Draw one map from its own file, and say what is not in the picture.

A rendered map is persuasive whether or not it is right, so this draws only what
``scene-<id>.mbs`` states and writes the rest down beside it:

**Placed from the file.** The map's own size; the colour behind it; which image
background each layer draws and in what order; every actor's position, scale,
angle, layer and order within that layer; every region's outline. All of it is
read at the address the engine's own type declarations put it at.

**Where an actor stands** is three things together, and getting two of them
right still puts the furniture in the wrong place::

    left = x + origin0X - originX - (grow - 1) * width / 2

The actor's own point is its stated position plus the origin of its sprite's
**default** animation; whatever animation is shown hangs from that point by its
own origin; and growth happens about the shown frame's centre.

Measured against seven screenshots, one town per world: of 34 actors found in
them by a template search, **31 land within 2 pixels and 24 within 1**, with the
camera measured off the painted ground and nothing else fitted. The other three
are not placement errors and neither is a rule that would move them --
`GrasslandaTown`'s anvil is one of two animations the ``init`` names, so the
picture shows the other one, and `wLavaaTown`'s three volcanoes are stopped on a
frame by a handler that is not ``init``, whose plume is the same shape 25 pixels
higher. **A picture drawn from ``init`` shows the map, and a screenshot shows a
moment**; where those differ the difference is the answer rather than an error.

The middle term is the one that hides. An actor is built from its type's sprite
and takes the default animation's origin, and the ``setAnimation`` in the map's
``init`` changes the picture afterwards **without moving the actor** -- so
leaving it out costs nothing whenever the default is what gets drawn, and is
wrong by a whole sprite whenever it is not. Left out, it reads as a residual
constant per sprite once everything else is right: every actor of sprite 54 out
by (+26.5, +60), which is where ``Sewer``'s origin is, and every actor of sprite
359 by (+35.8, +25.2), which is ``BoxTrap``'s.

The growth term is not fitted either: the engine's own ``createActor`` moves a
scaled actor by ``(origin - centre) * (scale - 1)``, and its ``setOriginPoint``
defines that offset as ``origin - centre``.

**From the game's code: the ground.** A map is one painted image -- the earth,
the platforms, the trees -- and the map file does not mention it. The scene names
it by number and the ``Backgrounds`` actor turns that into ``Plat13.png``. It is
drawn **where that actor stands, in that actor's place in the draw order**, which
is what puts it in front of the parallax sky and behind everything else. Every
map places a ``Backgrounds``, and without this it is the one actor that comes
out blank.

**From the game's code, not the file, and counted separately.** *Which picture
an actor shows.* An actor instance names an actor type and nothing else, so the
picture comes from the map's own compiled behaviour --
``c.getActor(7).setAnimation("Furnace")`` -- read by
:mod:`extract.scene_code`. Three things can happen, and the page says how
many of each:

* the code names one animation, and that is what is drawn;
* the code names two, because the call is conditional -- the first is drawn and
  the other is listed, since the game chooses between them while it runs;
* nothing names one, and the sprite's **declared default** is drawn instead. That
  is what the engine starts an actor on and not a statement about this instance,
  so it is counted apart from the rest.

Nothing is invented to fill a hole. An actor whose sprite ships no sheet is left
out and counted, which is the one thing a picture cannot say for itself.

**How the map arranges itself, which the file does not say either.**
``setAnimation`` is one of twelve calls a map's ``init`` makes on an actor its
file placed -- 265 are moved, 63 grown, 46 stopped on a chosen frame, 351 sent
to the back of their layer, 10 tinted, and 3 put next to a named neighbour in
the draw order. All of them are read (:mod:`extract.scene_code`) and all of them
are counted on the page, because each is a statement the map file does not make.

**Two of the twelve say something a number cannot.** A tint is
``setFilter([createHueFilter(200)])``, a rotation round the hue circle, and it
is applied -- an actor the map recolours and a picture draws in the sprite's own
colour is wrong in the same way as one drawn at half size. A depth is
``setZIndex(getActor(6).getZIndex() + 1)``, which is a place in the order rather
than a number: **no ``setZIndex`` in the game gives one**, and the five that
measure from ``OriginPixelActor`` measure from the player, who is not in the map
file and not in a picture of it, so those are named on the page and not obeyed.

Only ``init`` is followed. The same calls appear in the handlers that run while
the game is played, where they are animation rather than layout: of 309 ``setY``
calls, 277 are in ``init`` and the rest move something mid-play. And a call
inside a branch is kept as a candidate rather than applied -- **51 of the 54
actors some ``init`` hides or recycles are hidden conditionally**, so obeying
them all empties maps of furniture a player can plainly see.

**Whose map it is.** Most of what a map hides, it hides for some players and not
others: of the 54 actors a map takes out, **51 it takes out conditionally**, on
a quest, an account option or whether an event is running. Given a save
(``--save``) those questions are put and answered, and the picture is that
player's -- 20 of the 51 removed, 18 kept, 12 the save cannot answer. Without
one every conditional removal is drawn and the page says no save was read, which
is a picture of what the map holds rather than of what anybody sees.

Each of them is named on the page with the question and the answer, in the
values it reads -- ``0 == OptionsListAccount[249]`` -- because a reader whose own
game differs needs to see what was asked. A save that does not carry the value
answers **nothing rather than no**: "this account has not got that far" and "the
question does not hold" are different facts and only one may hide an actor.

**A drawn map is the map as it loads, not as a given player sees it.** The
terrain picture carries the level requirement of each way out of the map --
``Lv 22``, ``Lv 7`` -- painted into it, and a player past those levels does not
see them. Nothing switches them off: **an actor is drawn over them**, which is
why the draw order below follows the order the ``init`` makes its calls in
rather than the file's alone. A rendered map shows the signs wherever the actor
that covers them is one the map only sometimes places.
"""
