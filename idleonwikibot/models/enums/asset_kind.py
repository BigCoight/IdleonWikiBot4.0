"""What kind of file a packaged asset is."""

from __future__ import annotations

from enum import StrEnum


class AssetKind(StrEnum):
    """OpenFL's own asset classification, taken straight from the manifest."""

    Image = "IMAGE"
    Music = "MUSIC"
    Sound = "SOUND"
    Text = "TEXT"
    Binary = "BINARY"
    Font = "FONT"
    Template = "TEMPLATE"


class NamedBy(StrEnum):
    """How an asset came by its display name.

    Recorded on every row so a reader can tell a fact from an inference.
    :attr:`Item`, :attr:`Resource` and :attr:`Scene` are settled by the shipped
    data alone -- the filename either is an internal name or carries an id that
    one of the game's own tables spells out. :attr:`Family` is as good as the
    binding it came from, which is written down by hand and carries its own
    evidence note.
    """

    #: The filename *is* an item's internal name, so the item's display name is
    #: unarguably the asset's subject.
    Item = "Item"
    #: The filename is a prefix plus an index, and a recorded binding says which
    #: table that index counts through.
    Family = "Family"
    #: The filename carries a Stencyl resource id, and the game's own resource
    #: table gives that id a name.
    Resource = "Resource"
    #: The filename carries a scene id, and the game's own scene table gives that
    #: id a map name.
    Scene = "Scene"
    #: The filename *is* a monster's registration key, so the monster's display
    #: name is unarguably the asset's subject. Exactly the claim :attr:`Item`
    #: makes, over the other of the game's two id namespaces (decision 117).
    Monster = "Monster"
    #: The filename is a sprite sheet, and the sprite's own animation for it is
    #: named after a monster. One hop further than :attr:`Resource`: that route
    #: asks the resource table what the *sprite* is called, this one asks which
    #: of its animations the sheet holds.
    Sprite = "Sprite"
    #: Nothing names it yet.
    Unnamed = "Unnamed"
