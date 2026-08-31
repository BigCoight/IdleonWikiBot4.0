"""The ``.mbs`` format's description of itself, read out of the bundle.

Stencyl ships its data as ``.mbs`` files -- the resource table, the scene table,
one file per map, the behaviour catalogue, the game's own attribute list. They
are not a private format to be reverse engineered: **the engine that reads them
is compiled into the bundle beside them**, and it declares every type it can
read, field by field, inside one ``initializeType`` function per type::

    Ub.MBS_ACTOR_INSTANCE = new ComposedType("MbsActorInstance")
    Ub.angle = Ub.MBS_ACTOR_INSTANCE.createField("angle", MbsTypes.FLOAT)
    Ub.aid   = Ub.MBS_ACTOR_INSTANCE.createField("aid",   MbsTypes.INTEGER)

A field's address is the running total of the sizes declared before it, and a
type that inherits starts from its parent's size. That is the whole layout rule,
and it is why nothing here is an offset somebody measured: the addresses are
computed the way the engine computes them.

**Read the declarations rather than writing them down.** A hand-copied table is
right until the game adds a field, and then it is wrong in the quietest possible
way -- every field after the new one reads its neighbour's bytes, and a scene
still decodes into plausible numbers. The bundle also states a hash of its own
type set, which every ``.mbs`` header repeats, so :mod:`extract.mbs` can refuse a
file written by a build whose types differ instead of misreading it.

The ordering matters as much as the fields. A file names a value's type by
**typecode**, which is a position in one list: the primitives and the header's
own three types, in the order ``basicTypes`` appends them, then everything
``Typedefs.addTypes`` pushes in the order it pushes them. Read a typecode against
a differently ordered list and every object in the file is decoded as the wrong
type, which is why both orders are taken from the bundle's own two functions and
neither is assumed.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.indexes import walk

#: The three types the header itself is made of. They are declared like any
#: other type and are simply not among the ones ``addTypes`` pushes, so their
#: presence is what says a table is this format's rather than something else's.
HEADER_TYPES = ("MbsHeader", "MbsTypeInfo", "MbsFieldInfo")

#: Names compared as bytes, and always against the property node's own bytes.
#: The walk visits every node of a 25 MB bundle, so decoding each one to text
#: would cost more than everything else in this module put together.
INITIALIZE = b"initializeType"
BASIC_TYPES = b"basicTypes"
ADD_TYPES = b"addTypes"
GET_HASH = b"getHash"


class MbsTypeError(ExtractionError):
    """The bundle's ``.mbs`` type declarations could not be read."""


@dataclass(slots=True)
class MbsType:
    """One type the format can hold: a primitive, or a record of fields.

    Not frozen, and deliberately: a field's type may be a record declared later
    in the bundle, so the graph is tied together once every type exists. Treat
    one as read-only after :func:`read_typedefs` has returned.
    """

    name: str
    #: How many bytes one value occupies. For a record, its fields' total.
    size: int = 0
    #: ``integer``, ``string``, ``list`` and so on, for the seven built in.
    #: Empty for a record, which is what tells the two apart.
    primitive: str = ""
    #: Inherited fields first, then the type's own, each with its address.
    fields: tuple[Field, ...] = ()

    @property
    def is_record(self) -> bool:
        return not self.primitive

    def field(self, name: str) -> Field:
        """One field by name.

        Raises:
            MbsTypeError: If this type has no such field. Raised rather than
                answering ``None``: a caller naming a field is reading a record
                it believes it understands, and an absent one means the game
                moved it.
        """
        for found in self.fields:
            if found.name == name:
                return found
        raise MbsTypeError(f"{self.name} declares no field called {name!r}.")


@dataclass(frozen=True, slots=True)
class Field:
    """One field of a record: what it is called, what it holds, and where."""

    name: str
    type: MbsType
    #: Offset from the start of the record -- the running total of the sizes
    #: declared before it, which is how the engine places them.
    address: int


@dataclass(frozen=True, slots=True)
class Typedefs:
    """Every type the format can hold, in typecode order.

    The order **is** the meaning: a file identifies a value's type by its
    position in this tuple, so a table assembled in another order decodes every
    object in every file as something else.
    """

    types: tuple[MbsType, ...]
    #: The hash the bundle states for this whole set. Every ``.mbs`` header
    #: carries the same number, which is what tells a file this build can read
    #: from one written against different types.
    hash: int

    def __getitem__(self, code: int) -> MbsType:
        """The type a file's typecode names.

        Raises:
            MbsTypeError: If the code is outside the table. A file naming a type
                this build does not have is unreadable, and reading on would
                take the size of whatever type happens to sit at that index.
        """
        if not 0 <= code < len(self.types):
            raise MbsTypeError(
                f"Typecode {code} is outside the {len(self.types)} types this "
                "build declares, so the file names a type that cannot be read."
            )
        return self.types[code]

    def named(self, name: str) -> MbsType:
        """One type by name.

        Raises:
            MbsTypeError: If no type is called that.
        """
        for found in self.types:
            if found.name == name:
                return found
        raise MbsTypeError(f"The bundle declares no type called {name!r}.")


@dataclass
class _Declarations:
    """What one pass over the bundle collected, before any of it is resolved.

    Keyed throughout by the bundle's own expression for a type --
    ``"Ub.MBS_ACTOR_INSTANCE"`` -- because that is what a ``createField`` call
    names, and resolving those to names first would need the table this builds.
    """

    #: ``"aa.INTEGER" -> ("integer", 4)``.
    primitives: dict[str, tuple[str, int]] = field(default_factory=dict)
    #: ``"Ub.MBS_ACTOR_INSTANCE" -> "MbsActorInstance"``.
    records: dict[str, str] = field(default_factory=dict)
    #: ``"te.MBS_IMAGE_BACKGROUND" -> "hc.MBS_LAYER"``.
    parents: dict[str, str] = field(default_factory=dict)
    #: ``"Ub.MBS_ACTOR_INSTANCE" -> [(offset, field name, type expression)]``.
    fields: dict[str, list[tuple[int, str, str]]] = field(default_factory=dict)
    #: The two halves of the typecode order, each in source order.
    basic: list[str] = field(default_factory=list)
    pushed: list[str] = field(default_factory=list)
    hash: int | None = None


def read_typedefs(tree: Tree) -> Typedefs:
    """Every ``.mbs`` type this build declares, in typecode order.

    Args:
        tree: The parsed bundle.

    Raises:
        MbsTypeError: If the declarations are absent, or not the shape this
            understands. Raised rather than returning what could be resolved: a
            type table missing one entry shifts every typecode after it, and the
            files still decode -- into confident nonsense.
    """
    found = _gather(tree)
    if found.hash is None or not found.basic or not found.pushed:
        raise MbsTypeError(
            "The bundle does not declare a complete type set: "
            f"{len(found.basic)} built-in types, {len(found.pushed)} composed, "
            f"and {'a' if found.hash is not None else 'no'} hash."
        )
    types = _records(found)
    table: list[MbsType] = []
    for key in found.basic + found.pushed:
        if key not in types:
            raise MbsTypeError(
                f"Typecode {len(table)} names {key}, which the bundle never "
                "declares, so every typecode after it would be wrong."
            )
        table.append(types[key])
    _check(table)
    return Typedefs(types=tuple(table), hash=found.hash)


def _check(table: list[MbsType]) -> None:
    """Refuse a table that cannot be the engine's.

    Two failures are worth naming. A table that lost its primitives resolves
    every field to a record and gets every size wrong; a table with a repeated
    name has folded two declarations into one, so one typecode reads as another
    type of the same name and a different size.
    """
    if len(table) < len(HEADER_TYPES) + 1:
        raise MbsTypeError(
            f"Only {len(table)} types were declared, which is not a format."
        )
    names = [one.name for one in table]
    if len(set(names)) != len(names):
        raise MbsTypeError(
            "Two declared types share a name, so a typecode is ambiguous."
        )
    for wanted in HEADER_TYPES:
        if wanted not in names:
            raise MbsTypeError(
                f"The type table holds no {wanted}, so it is not this format."
            )


def _records(found: _Declarations) -> dict[str, MbsType]:
    """Every declared type, sized, with its fields placed."""
    types: dict[str, MbsType] = {
        key: MbsType(name=name, size=size, primitive=name)
        for key, (name, size) in found.primitives.items()
    }
    types |= {key: MbsType(name=name) for key, name in found.records.items()}
    for key in found.records:
        _place(key, types, found, set())
    return types


def _place(
    key: str, types: dict[str, MbsType], found: _Declarations, doing: set[str]
) -> None:
    """Give one record its fields and its size, its parent's first.

    Raises:
        MbsTypeError: If a type inherits from something undeclared, or names a
            field type that was never declared. A type that inherits from itself
            through any chain stops rather than recurring, and is left short --
            which nothing downstream could see, so the guard is here.
    """
    record = types[key]
    if record.fields or key in doing:
        return
    doing.add(key)
    fields: list[Field] = []
    address = 0
    parent = found.parents.get(key)
    if parent is not None:
        if parent not in types:
            raise MbsTypeError(
                f"{record.name} inherits from {parent}, which is not declared."
            )
        _place(parent, types, found, doing)
        fields = list(types[parent].fields)
        address = types[parent].size
    for _at, name, expression in sorted(found.fields.get(key, [])):
        if expression not in types:
            raise MbsTypeError(
                f"{record.name}.{name} is declared as {expression}, not a type."
            )
        held = types[expression]
        fields.append(Field(name=name, type=held, address=address))
        address += held.size
    record.fields = tuple(fields)
    record.size = address


def _gather(tree: Tree) -> _Declarations:
    """Collect every declaration, in two stages.

    **The whole-bundle walk only looks for four things**, and every one of them
    is an assignment or an object-literal pair: the primitive types, one
    ``initializeType`` per composed type, and the two functions that fix the
    typecode order. Everything else -- fields, inheritance, the order itself --
    is then read out of those small subtrees.

    Scoping it that way is faster, and it is also tighter: a ``createField``
    found anywhere in a 25 MB bundle would be believed, while one found inside a
    named type's own initialiser is the type saying so.
    """
    found = _Declarations()
    bodies: list[Node] = []
    order: dict[bytes, Node] = {}
    # An explicit stack rather than :func:`extract.indexes.walk`, which is the
    # same walk through a generator. The bundle is four million nodes and the
    # generator's own machinery costs more than the two tests below.
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            _assignment(node, found, bodies, order)
        elif node.type == "pair":
            _pair(node, found, order)
        stack.extend(node.children)
    for body in bodies:
        _declared(body, found)
    if BASIC_TYPES in order:
        found.basic = _pushed(order[BASIC_TYPES])
    if ADD_TYPES in order:
        found.pushed = _pushed(order[ADD_TYPES])
    return found


def _assignment(
    node: Node, found: _Declarations, bodies: list[Node], order: dict[bytes, Node]
) -> None:
    """Note a primitive type, a type's initialiser, or the built-in ordering."""
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if left is None or right is None or left.type != "member_expression":
        return
    name = left.child_by_field_name("property")
    if name is None:
        return
    if name.text == INITIALIZE:
        bodies.append(right)
    elif name.text == BASIC_TYPES:
        # The whole right-hand side: the bundle writes this one as a function it
        # calls immediately, so the node is the call and the body is inside it.
        order[BASIC_TYPES] = right
    elif right.type == "new_expression":
        arguments = _arguments(right)
        if _is_primitive(arguments):
            found.primitives[_text(left)] = (
                _quoted(arguments[0]),
                int(_text(arguments[1])),
            )


def _pair(node: Node, found: _Declarations, order: dict[bytes, Node]) -> None:
    """Note the composed ordering and the type set's hash.

    ``addTypes`` is a method name several classes in the bundle carry. The one
    that matters is the one that initialises the types it lists, and its
    ``getHash`` sits in the same object literal -- so the two are taken together
    rather than by name alone, which finds the base class's ``return 0``.
    """
    key = node.child_by_field_name("key")
    value = node.child_by_field_name("value")
    parent = node.parent
    if key is None or value is None or parent is None or key.text != ADD_TYPES:
        return
    body = value.text
    if body is None or INITIALIZE not in body:
        return
    order[ADD_TYPES] = value
    for sibling in parent.named_children:
        if sibling.type != "pair":
            continue
        name = sibling.child_by_field_name("key")
        hashed = sibling.child_by_field_name("value")
        if name is not None and hashed is not None and name.text == GET_HASH:
            found.hash = _returned(hashed)


def _declared(body: Node, found: _Declarations) -> None:
    """Read one type's own initialiser: what it is, what it extends, its fields."""
    for node in walk(body):
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if left is None or right is None or right.type != "new_expression":
                continue
            arguments = _arguments(right)
            if len(arguments) == 1 and arguments[0].type == "string":
                found.records[_text(left)] = _quoted(arguments[0])
            continue
        if node.type != "call_expression":
            continue
        called, owner, arguments = _called(node)
        if called == b"createField" and len(arguments) == 2:
            entry = (node.start_byte, _quoted(arguments[0]), _text(arguments[1]))
            found.fields.setdefault(owner, []).append(entry)
        elif called == b"inherit" and len(arguments) == 1:
            found.parents[owner] = _text(arguments[0])


def _pushed(body: Node) -> list[str]:
    """What one ordering function appends, in source order."""
    found: list[tuple[int, str]] = []
    for node in walk(body):
        if node.type != "call_expression":
            continue
        called, _owner, arguments = _called(node)
        if called == b"push" and len(arguments) == 1:
            found.append((node.start_byte, _text(arguments[0])))
    return [text for _at, text in sorted(found)]


def _called(node: Node) -> tuple[bytes | None, str, list[Node]]:
    """A call's method name as bytes, what it was called on, and its arguments."""
    function = node.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None, "", []
    name = function.child_by_field_name("property")
    owner = function.child_by_field_name("object")
    if name is None or owner is None:
        return None, "", []
    return name.text, _text(owner), _arguments(node)


def _is_primitive(arguments: list[Node]) -> bool:
    """Whether these are a primitive's ``("integer", 4)``."""
    return (
        len(arguments) == 2
        and arguments[0].type == "string"
        and arguments[1].type == "number"
    )


def _returned(body: Node) -> int | None:
    """The integer a one-line ``function () { return -1349349184 }`` gives."""
    for node in walk(body):
        if node.type != "return_statement":
            continue
        for child in node.named_children:
            text = _text(child)
            if child.type == "number":
                return int(text)
            if child.type == "unary_expression" and text.startswith("-"):
                return -int(text[1:])
    return None


def _arguments(node: Node) -> list[Node]:
    """The argument expressions of a call or a ``new``, punctuation dropped."""
    arguments = node.child_by_field_name("arguments")
    if arguments is None:
        return []
    return [child for child in arguments.named_children if child.type != "comment"]


def _text(node: Node) -> str:
    raw = node.text
    assert raw is not None
    return raw.decode("utf-8", errors="replace")


def _quoted(node: Node) -> str:
    """The contents of a string literal, quotes removed."""
    return _text(node)[1:-1]
