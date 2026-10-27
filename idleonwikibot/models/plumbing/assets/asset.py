"""Packaged game assets."""

from __future__ import annotations

import re

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.plumbing.assets.asset_kind import AssetKind, NamedBy

#: ``Ccards27`` splits into ``Ccards`` and ``27``. A name that is all digits has
#: no prefix to bind, so it is left whole.
NUMBERED = re.compile(r"^(.*?)(\d+)$")


def split_family(name: str) -> tuple[str | None, int | None]:
    """``Ccards27`` -> ``("Ccards", 27)``; ``27`` and ``Ccards`` -> ``(None, None)``.

    Lives here, beside the two fields it fills in, because it was written out
    three times -- in the repository, in the family tool and very nearly in the
    image export -- and three copies of one rule is three chances for a file to
    be in a family one of them does not agree it is in.
    """
    match = NUMBERED.match(name)
    if match is None or not match.group(1):
        return None, None
    return match.group(1), int(match.group(2))


class Asset(Model):
    """One file the game ships, and the name of whatever it depicts.

    The manifest gives the path and nothing else. The interesting field is
    :attr:`display_name`, which is filled in only where something in the data
    actually accounts for the filename -- an item whose internal name matches it,
    or a recorded binding saying which table the trailing number indexes. Where
    neither applies the asset is still listed, with :attr:`named_by` set to
    ``Unnamed``: a complete catalogue with honest gaps is more use than a partial
    one that looks finished.
    """

    #: Path as the game refers to it, e.g. ``assets/data/Ccards27.png``.
    path: str
    #: The bare filename, which is the handle the game's own code uses.
    name: str
    kind: AssetKind
    size: int
    preload: bool

    #: What the asset depicts, where that could be established.
    display_name: str | None = None
    named_by: NamedBy = NamedBy.Unnamed

    #: For a name of the form ``Ccards27``: the ``Ccards`` part and the ``27``.
    family: str | None = None
    index: int | None = None

    #: How many frames a sprite sheet holds, from the game's own resource table.
    #: ``None`` for everything that is not one, which is most of them.
    #:
    #: Recorded here rather than looked up when it is wanted, because the sheets
    #: are cut from the **archive** and a capture's sections are long gone by
    #: then. It is also the field a patch moves when it redraws an animation
    #: with more frames in it, which is what the asset diff exists to notice.
    frames: int | None = None

    #: The ``MonsterRepo`` key of the animation a sprite sheet holds, e.g.
    #: ``PotG``, on the rows named by ``Sprite``; ``None`` elsewhere.
    #:
    #: Several monsters share one display name (two Ghosts, three Trench Fish),
    #: so the name cannot say which monster's ``movingFrame`` and ``deathFrame``
    #: divide the sheet. The resource table states it per sheet, and it is kept
    #: here because the sheets are cut from the archive.
    monster: str | None = None

    class Meta:
        match_on = "path"
        #: What a reader of a patch note is not reading about. ``path`` is
        #: :attr:`name` with a directory in front and is the row's key rather
        #: than news about it; ``family`` and ``index`` are :func:`split_family`
        #: cutting that same name in two, which is this project's derivation and
        #: not the game's data; ``preload`` is a flag in the packer's manifest,
        #: and it moves when the packing changes rather than when the game does;
        #: ``named_by`` is how *this project* arrived at a display name;
        #: ``monster`` is the key that name was drawn from.
        #:
        #: The name and the kind stay, so a new asset still says what it is.
        hide = ("path", "preload", "named_by", "family", "index", "monster")
        #: A picture's byte length changing is the *assets* comparison's
        #: subject, and it answers better: it matches on the content hash, so
        #: it catches art repainted at the same size. Measured on 1.19 -> 1.20,
        #: all 157 rows this page would show are among its 175 redrawn, and it
        #: finds 18 more. Declared rather than hidden -- the rows are counted
        #: and the reader is told where they are.
        reported_by = {
            "size": "the assets comparison, which matches on content rather"
            " than on length"
        }

    def render(self) -> str:
        return self.display_name or self.name
