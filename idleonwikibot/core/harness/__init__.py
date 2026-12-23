"""Run the game's own functions without running the game.

Every check before this one compares two of *this project's* readings of the
bundle against each other. This runs **the game's own compiled code**, in a real
JavaScript engine, over a real cloud save -- so when it answers 6 for
``ArcaneType("ArcaneUpgBonus", 45, 0)``, that is the game's arithmetic and not a
reading of it.

The obvious route is to attach to the running client over the Chrome DevTools
Protocol, which is what
`idleon-efficiency`'s debug tool does. **That route is not taken**: it needs a
person's account logged in, it claims their idle time every run, it cannot go in
the suite, and it is not reproducible. The game's code can be isolated instead.

## How it works, and why each step is what it is

**The bundle loads outside a browser.** Measured: 24 MB of ``N.js`` evaluates in
Node in under 300 ms with nothing but permissive stubs for the DOM. It registers
one entry point on ``lime.$scripts`` and defers everything else.

**The functions are inside a closure, and no global reaches them.**
``__idleon_cheats__`` -- the handle that debug tool uses -- appears *zero* times
in the shipped bundle; it is injected by a cheat loader into a patched client.
The whole bundle makes fourteen assignments to ``window``, all of them
``requestAnimationFrame`` and audio.

**So one line is injected, and only one.** A ``function (name) { return eval(name); }``
placed inside the module scope, which makes every closed-over variable
reachable by name. Nothing else about the source is touched, so what executes is
the game's own code exactly as shipped. :mod:`harness.inject` finds where, using
the parser rather than a pattern -- the compiler renames its modules every build
and the seven objects carrying the rule functions are called ``x k Xe q v p m``
in this one and something else in the next.

**There are two ways to give a function its state.** :mod:`harness.run` answers
``getGameAttribute`` from a save and the extracted sections, with every cache
cold. :mod:`harness.loaded` starts the game on the save with the game's own
loader, so the caches are filled as they are in play; it is the one held against
the 431 answers recorded from a live client
(:mod:`core.tools.checks.harness_oracle`). Ground truth checks the harness; the
harness checks the corpus.

**A call that had to invent a read is not a check.** Same rule as
:mod:`core.tools.checks.oracle`. The stub records every attribute it could not supply, and
an answer resting on one is counted rather than compared.

## What it reaches

**237 rule functions**, against the 57 the deciphered corpus covers. The other
180 take their arguments straight, with no string key to dispatch on, so
``logic/dispatch.py`` has never seen them -- and nothing else in this project can
say what they compute.
"""
