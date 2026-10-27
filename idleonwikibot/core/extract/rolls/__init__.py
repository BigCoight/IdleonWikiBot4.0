"""What a random roll in the game's code can hand out, and on what conditions.

The game rolls a box or a pack in code, not in a table. A roll draws a number
into ``DummyNumber``, walks a chain of thresholds on it, and on each arm sets
the item (``DummyText2``) and the quantity (``DummyNumber`` again), sometimes
through a temporary, sometimes as one of a family
(``"CardsA"+Math.round(c.randomInt(0,15))``), sometimes behind a second roll
(``1==c.randomInt(1,3)``) or a test of the player's state
(``500<OptionsListAccount[25]``)::

    t = c.randomFloatBetween(1,100), DummyNumber = t,
    20 > DummyNumber ? (DummyText2 = "PremiumGem", ...) :
    55 > DummyNumber ? (DummyText2 = "GfoodcouponS", t = c.randomInt(5,50), DummyNumber = t) : ...

**This reads such a branch into leaves**: each leaf is one outcome -- the item
and quantity the branch ends with -- and the conditions on the path to it.
A condition is one of three kinds, and the kind is what makes a chance
computable:

- a **draw range**: ``from <= DummyNumber < below`` on a draw whose bounds the
  code states;
- a **random pick**: a comparison with ``c.randomInt(a,b)`` or
  ``c.randomFloat()``, whose chance follows from the literals;
- a **state test**: anything else, kept as the code's text. A leaf behind one
  has no unconditional chance, and says so.

``a || b`` and ``a && b`` as a condition are split into the cases they are, so
a compound guard does not turn a whole arm into a state test. A test of the
branch's own trigger (``"OpenGiftmasGold24"==this._TRIGGERtext``) is settled,
because inside the branch it is known.

**An item's own use** (``uses=True``) is read the same way, with three
more outcomes: a loop's count (``for(i=0;10>i;)`` runs its drops ten times, and
``for(i=0,m=c.randomInt(2,4);i<m;)`` a random number of times), a drop the code
names (``DropSomething("PremiumGem",1,…)``) where nothing set the item, and an
account slot raised (``OptionsListAccount[383] += 1``), kept as its slot. A
box's branch hands those out as extras; an item's use hands them out as its
outcome.

**What this refuses.** A value it cannot read -- an item that is neither a
literal nor a family, a draw with computed bounds -- is kept as the code's text
under ``computed``, never guessed. A leaf is only as good as the reads on its
path, and a path that reads something computed says so.
"""
