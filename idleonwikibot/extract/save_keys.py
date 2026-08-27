"""What the cloud save calls each of the engine's attributes.

The save file does not use the engine's names. It stores ``OptLacc``; the code
that reads and writes that data calls it ``OptionsListAccount``. Anything working
from a real save -- and anything comparing notes with a project that does -- needs
the mapping between the two, and until now this project did not have it.

It does not have to be inferred. The game ships its own serialiser, and every
entry it writes names both halves in one call::

    u.addSaveEntryList("OptLacc", a.engine.getGameAttribute("OptionsListAccount"))

So the mapping is a *measurement*, not a proposal: the game states it. That is
worth insisting on, because the obvious alternative -- reading the names off
another project that parses saves -- would have turned somebody else's inference
into our fact.

Two shapes appear. Most keys are literal. The rest are per-character, built by
appending the character's index to a prefix::

    u.addSaveEntryList("OptL" + a.engine.getGameAttribute("DummyText3"), ...)

``DummyText3`` holds the character being saved, so ``OptL`` is really ``OptL_0``
through ``OptL_9``. Those are recorded with the prefix and a note of what gets
appended, rather than being expanded into ten keys the bundle never spells out.

``PlayerDATABASE`` needs one more step. A per-character entry is written twice --
once from the attribute directly, for the character in hand, and once through
``getGameAttribute("PlayerDATABASE").h[""+r].h.ItemQuantity`` for the others. Both
name the same attribute, so the trailing member is taken as the attribute in that
second form; recording ``PlayerDATABASE`` for all of them would lose the only name
the entry has.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node, Tree

#: The engine's own accessor. Its single string argument is the attribute name.
GAME_ATTRIBUTE = "getGameAttribute"

#: Every serialiser entry point begins with this. The suffix says how the value is
#: encoded -- ``List``, ``JsonList``, ``Map``, ``SparseList`` -- which is worth
#: keeping: it says whether a key holds an array, an object or a scalar.
SAVE_ENTRY = "addSaveEntry"

#: The attribute holding every character's saved state, keyed by character index.
#: Entries reached through it name their real attribute in the trailing member.
PLAYER_DATABASE = "PlayerDATABASE"

#: Attributes the game uses to carry "which character is being saved". A key
#: built by appending one of these is per-character, not a key in its own right.
CHARACTER_MARKERS = frozenset({"DummyText", "DummyText3"})


@dataclass(frozen=True, slots=True)
class SaveEntry:
    """One ``addSaveEntry*`` call: a save key and the attribute behind it."""

    #: The key as the save file holds it, or its literal prefix when the key is
    #: built per character.
    key: str
    #: The engine attribute the value came from -- what `getGameAttribute` is
    #: called with everywhere else in the bundle.
    attribute: str
    #: What follows the attribute, when the entry is one part of it rather than
    #: the whole: ``.h.Player``, ``[3]``, ``.length``. Empty for most entries.
    path: str
    #: Which serialiser was used, e.g. ``addSaveEntryJsonList``. The suffix says
    #: how the value is encoded.
    kind: str
    #: What the game appends to :attr:`key`: ``character`` for a per-character
    #: entry, ``index`` for one numbered some other way, empty for a plain key.
    suffix: str

    @property
    def is_templated(self) -> bool:
        """True when the key is a prefix rather than the whole key."""
        return bool(self.suffix)


def _text(node: Node) -> str:
    raw = node.text
    return raw.decode("utf-8", errors="replace") if raw is not None else ""


def _called_name(node: Node) -> str | None:
    """The bare name a call expression invokes, ignoring what it hangs off."""
    if node.type != "call_expression":
        return None
    function = node.child_by_field_name("function")
    if function is None:
        return None
    if function.type == "member_expression":
        prop = function.child_by_field_name("property")
        return _text(prop) if prop is not None else None
    return _text(function)


def _arguments(node: Node) -> list[Node]:
    arguments = node.child_by_field_name("arguments")
    if arguments is None:
        return []
    return [child for child in arguments.named_children if child.type != "comment"]


def _attribute_call(node: Node) -> Node | None:
    """The first ``getGameAttribute("X")`` call anywhere inside ``node``."""
    stack = [node]
    while stack:
        current = stack.pop()
        if _called_name(current) == GAME_ATTRIBUTE:
            arguments = _arguments(current)
            if len(arguments) == 1 and arguments[0].type == "string":
                return current
        stack.extend(current.children)
    return None


def _attribute_name(call: Node) -> str:
    return _text(_arguments(call)[0]).strip("\"'")


#: Haxe's own array length, not a name the game gave anything.
LENGTH = "length"

#: Haxe compiles an object's fields onto a `.h` member, so every path through one
#: is littered with it. It carries no meaning and is dropped.
HAXE_FIELDS = "h"


def _access_path(call: Node) -> tuple[Node, list[str]]:
    """Climb out of ``call`` through the members and indexes applied to it.

    Built from the tree rather than by slicing the source text: the value is
    often wrapped -- ``asNumber(getGameAttribute("TimeAway").h.Player) / 1e3`` --
    and a text slice from the end of the call runs straight through the closing
    bracket and picks up the division as though it were part of the path.

    Returns:
        The outermost access, and the path applied to the call as a list of
        steps: ``.h.Player`` becomes ``["h", "Player"]``, ``[3]`` becomes
        ``["[3]"]``.
    """
    steps: list[str] = []
    node = call
    while True:
        parent = node.parent
        if parent is None:
            return node, steps
        object_node = parent.child_by_field_name("object")
        if object_node is None or object_node.start_byte != node.start_byte:
            return node, steps
        if parent.type == "member_expression":
            prop = parent.child_by_field_name("property")
            steps.append(_text(prop) if prop is not None else "")
        elif parent.type == "subscript_expression":
            index = parent.child_by_field_name("index")
            steps.append(f"[{_text(index) if index is not None else ''}]")
        else:
            return node, steps
        node = parent


def _render(steps: list[str]) -> str:
    """Write an access path back out the way the game's own code spells it."""
    return "".join(step if step.startswith("[") else f".{step}" for step in steps)


def _named_step(step: str) -> bool:
    """True for a step that is a name somebody chose, not machinery.

    Decision 22: a one- or two-letter step is the minifier's, and Haxe's `.h` and
    `.length` are the language showing through rather than anything of the game's.
    """
    return step not in (HAXE_FIELDS, LENGTH) and len(step) > 2 and step.isidentifier()


def _value_of(value: Node) -> tuple[str, str] | None:
    """The attribute and access path a serialised value reads from."""
    call = _attribute_call(value)
    if call is None:
        return None
    attribute = _attribute_name(call)
    steps = [step for step in _access_path(call)[1] if step != HAXE_FIELDS]
    if attribute == PLAYER_DATABASE:
        # Every character's state hangs off this one attribute, and the entry's
        # real name is the member reached through it. Recording `PlayerDATABASE`
        # for all of them would throw away the only name the entry has.
        named = [i for i, step in enumerate(steps) if _named_step(step)]
        if named:
            last = named[-1]
            return steps[last], _render(steps[last + 1 :])
    return attribute, _render(steps)


def _key_of(node: Node) -> tuple[str, str] | None:
    """The literal key, or a prefix and what the game appends to it."""
    if node.type == "string":
        return _text(node).strip("\"'"), ""
    if node.type != "binary_expression":
        return None
    # A templated key is a left-leaning `+` chain whose leftmost leaf is the
    # literal prefix. Everything to its right is the number being appended.
    leftmost = node
    while leftmost.type == "binary_expression":
        left = leftmost.child_by_field_name("left")
        if left is None:
            return None
        leftmost = left
    if leftmost.type != "string":
        return None
    prefix = _text(leftmost).strip("\"'")
    rest = _text(node)[len(_text(leftmost)) :]
    marker = any(f'"{name}"' in rest for name in CHARACTER_MARKERS)
    return prefix, "character" if marker else "index"


def find_save_entries(tree: Tree) -> list[SaveEntry]:
    """Every save key the game writes, with the attribute it came from.

    Walks with an explicit stack rather than recursing: the bundle nests deeply
    enough to blow Python's recursion limit.
    """
    found: list[SaveEntry] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        name = _called_name(node)
        if name is None or not name.startswith(SAVE_ENTRY):
            continue
        arguments = _arguments(node)
        if len(arguments) < 2:
            continue
        key = _key_of(arguments[0])
        value = _value_of(arguments[1])
        if key is None or value is None:
            continue
        found.append(
            SaveEntry(
                key=key[0],
                attribute=value[0],
                path=value[1],
                kind=name,
                suffix=key[1],
            )
        )
    return _deduplicated(found)


def _deduplicated(entries: list[SaveEntry]) -> list[SaveEntry]:
    """One row per key and attribute, in key order.

    A per-character key is written twice: once from the attribute directly, for
    the character in hand, and once through ``PlayerDATABASE`` for the rest. The
    two agree on the attribute and can differ on the path -- the current
    character's obols are ``ObolEquippedMap[0]`` while another's are the whole
    member -- so where the paths disagree the shortest is kept, that being the
    part both calls actually assert.

    Two rows for one key, on the other hand, mean the game genuinely serialises
    the same key from two different attributes. That is a finding, so it is left
    visible rather than collapsed away.
    """
    grouped: dict[tuple[str, str], SaveEntry] = {}
    for entry in entries:
        key = (entry.key, entry.attribute)
        seen = grouped.get(key)
        if seen is None or len(entry.path) < len(seen.path):
            grouped[key] = entry
    return sorted(grouped.values(), key=lambda entry: (entry.key, entry.attribute))
