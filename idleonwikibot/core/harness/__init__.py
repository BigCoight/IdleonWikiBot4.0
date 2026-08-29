"""Run the game's own functions without running the game.

Every check before this one compares two of *our* readings of the bundle against
each other. This runs **the game's own compiled code**, in a real JavaScript
engine, over a real cloud save -- so when it answers 6 for
``ArcaneType("ArcaneUpgBonus", 45, 0)``, that is the game's arithmetic and not
ours.

It came out of a wrong turn worth recording. The obvious route is to attach to
the running client over the Chrome DevTools Protocol, which is what
`idleon-efficiency`'s debug tool does. That was built and abandoned in the same
session: it needs the maintainer's account logged in, it claims their idle time
every run, it cannot go in the suite, and it is not reproducible. The maintainer
asked whether the game's code could be isolated instead. It can.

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

**The engine is a stub, and that is the one thing to be careful about.**
The game's ``Engine`` instance never exists here, so ``getGameAttribute`` is
answered from a real save and from the extracted sections. A wrong stub could
manufacture an agreement, which is why :mod:`core.tools.checks.harness_oracle` validates the
whole arrangement against the 431 answers recorded from a live client before it
is trusted on anything else. Ground truth checks the harness; the harness checks
the corpus.

**A call that had to invent a read is not a check.** Same rule as
:mod:`core.tools.checks.oracle`. The stub records every attribute it could not supply, and
an answer resting on one is counted rather than compared.

## What it reaches

**237 rule functions**, against the 57 the deciphered corpus covers. The other
180 take their arguments straight, with no string key to dispatch on, so
``logic/dispatch.py`` has never seen them -- and nothing else in this project can
say what they compute.
"""
