"""What a repository's rows and fields are called when a person reads them.

The data diff compares exported JSON, so what it holds are internal ids and
camelCase field keys: ``CardRepo``, ``A0``, ``displayName``. That is the right
shape to compare and the wrong one to read. This is the layer that turns one
into the other.

**Derived by default, declared by exception.** A per-model list of which fields
render and under what name is 78 places to keep true across 78 repositories, most
of them saying nothing the field name did not already say. Here a title, a label
and an order all come from what the model already declares, and a model overrides
only where the derivation reads badly:

``Meta.labels``
    ``{field: "What a reader calls it"}``. The field's own name is used where
    this says nothing.

``Meta.hide``
    Fields a changelog leaves out, and a hidden field is *counted* in the report
    rather than vanishing from it. A filter that simply drops them makes a change
    to a field nobody thought to list invisible, and a changelog that can hide a
    change is not a changelog.

    **Declared by the model that owns the field, and only by it.** A repository
    whose row holds another model does not list that model's fields: the held
    model declares its own, and its declaration binds everywhere it is held. So
    ``Source.Meta.hide`` reaches ``ItemSourceRepo``'s own rows and the ``sources``
    on an item alike, and a field cannot be hidden in one place and shown in
    another by an oversight. :attr:`RowStyle.nested` is how the changelog gets
    from a field to the style of what is inside it.

``Meta.first_only``
    Fields the game writes as a list of which only the **first** element is a
    value. A monster's ``damages`` is the case: every one of the 409 has exactly
    two, the second is ``1`` on 398 of them, and the wiki's own enemy infobox
    has always read ``damages[0]`` as the attack and ignored the rest. Printing
    both puts a number on the page that means nothing and moves for reasons
    nobody can explain.

``Meta.show``
    Fields a changelog shows although their name is one of :data:`INTERNAL_KINDS`.
    A field named ``index``, ``position``, ``id``, ``slot``, ``source`` and the
    like is the game's or this project's bookkeeping, never what a player reads,
    and is hidden by that rule; a model holding one confirms it, with
    ``Meta.hide`` or ``Meta.show`` (``TomeLine.key_quantity`` is a quantity),
    and a test fails on a published model that has not.

``Meta.title``
    Which field names a row, where that is not ``display_name``. Seven models
    declare it, all of them keyed by a bare number.

Nothing here is a format. A label is a name, not a table cell and not a wiki
parameter, so the same declaration serves the page, the terminal and the app --
which is the whole reason ``writeWiki`` did not come across with the rest.
"""
