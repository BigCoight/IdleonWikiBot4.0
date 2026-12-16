"""One build's changes as one page: ``Changelog/<build>``.

The page is one call, ``{{#invoke:Changelog|build|<build>}}``, and everything it
draws is in ``Module:Changelog/<build>/data.json``, which this module writes. The
nesting is area (``World 5``) -> system (``Sailing Artifact``) -> Changed, New and
Removed -> row (``Moai Head``) -> field -> the fields inside a field. **Every
change is listed**: no row cap, no "...and N more". A system starts folded, so a
long one costs a reader nothing until opened.

**Gameplay only.** A repository is published where its place is gameplay: not
in the ``Plumbing`` area and not marked ``plumbing`` (``repos/_core/places.py``).
A table that only indexes another, or holds constants or a calculator's
internals, is plumbing. A published table's rows carry real names: the game's
own, or what its ``name`` rule reads (an upgrade's text, an item's name);
:func:`rows.unnamed` lists any whose rows have none (a test holds it at none).
Code facts, server repositories and histories are never published. Areas are
the places' areas, in ``overrides/layout/places.toml``'s order, and each
system carries its place's system; :func:`unmarked` lists any repository
without a place (a test holds it at none).

**A repository that broke is held back, never published.** One that builds no
rows on the new build, reads a code fact the build lacks, or runs a rule over a
value nothing binds publishes false changes -- every row "removed", every field
"--". :func:`held` names each with its reason; the page leaves it out and the
update-day checklist lists it as a break. A data warning (a duplicate key, a
repeated name) does not hold a repository.

**Readable rows.** A cell is written as the per-repository pages wrote it: a
thing drawn through the wiki's display template, a number through its field's
template. On top of that:

- a field holding a structure shows its parts, never its JSON;
- ``<X> qty`` fills the game's mark in ``<X>`` and is not shown apart, so a bonus
  reads ``All shrines level up +750% faster!`` and not the sentence and a number;
- ``<X> mantissa`` and ``<X> exponent`` are one number, ``<X>``;
- a mark left in a text (``+{% Critters``, ``}x Souls``) is filled from the row's
  one bonus curve in the per-level notation every generated table uses
  (``+{2 per level}% Critters``); a row with no curve, or two, keeps the mark;
- ``[readable.<Repo>]`` renames or hides a field, names the field a row is
  called by where its key is an index, and says what a name's ``{`` stands for
  where no curve does (``fill``, a mission's requirement);
- a row carries its picture where the wiki holds one (:mod:`views.picture_index`).

An unlisted bare number is an amount and goes through ``{{Numdisplay}}``; a field
whose name says it is a chance or a rate and that ``number_templates.toml`` does
not answer is published as written and reported by :func:`undecided`, because
which template a value takes is the field's property and not a guess.
"""
