"""Take the compiler's temporaries out of a canonical tree, and name its modules.

Two kinds of temporary are removed, and only these two:

- **An alias of the engine, a game attribute or a table** -- ``s=a.engine``,
  ``e=DNSM``, ``e=CL.NinjaInfo[13]``, a chain of member and literal-index reads
  -- is replaced at every read until it is assigned again, and its assignment
  is dropped. Such a chain
  names a place, so moving it does not move a read past a write.
- **A local assigned and then read exactly once, in the very next statement**,
  with no read after that before it is assigned again, is moved into that
  read. ``i=Math.floor(..), DummyNumber2=i`` is ``DummyNumber2=floor(..)``.

Anything else is left as written. A local read twice, or read further on, is
kept: inlining it would duplicate or reorder a computation, and a pattern that
needs to see through one says so with a hole.

**Modules are named last**: a method called on a short identifier that the
code never assigns or takes as a parameter is a module the minifier named
(``D.contains``, ``y.replace``), and becomes ``engine.<method>``. Deciding it
earlier would name a local that holds a list (``e.splice``) as the engine.
"""

from __future__ import annotations

from collections.abc import Iterator

from idleonwikibot.core.logic.canonical import MODULE_ALIAS, Canon, make

#: Kinds whose children are a list of statements or of sequenced values.
LISTS = frozenset({"block", "seq"})

#: Kinds a place-naming chain is built of.
CHAIN = frozenset({"member", "index", "name", "attr"})

#: Kinds whose body runs more than once.
LOOPS = frozenset({"for", "forin", "while"})


def tidied(node: Canon) -> Canon:
    """``node`` with aliases replaced and single-use temporaries moved in."""
    return _tidy(node, {})


def _tidy(node: Canon, aliases: dict[str, Canon]) -> Canon:
    if node.kind == "function":
        # A closure runs later, when an outer alias may hold something else.
        return _rebuilt(node, [_tidy(one, {}) for one in node.children])
    if node.kind == "for":
        # The initializer runs once, before the loop: it reads the aliases held before it.
        first = _tidy(node.children[0], aliases)
        kept = {name: value for name, value in aliases.items() if name not in assigned(node)}
        return _rebuilt(node, [first, *(_tidy(one, kept) for one in node.children[1:])])
    if node.kind in LOOPS:
        aliases = {name: value for name, value in aliases.items() if name not in assigned(node)}
    if node.kind in LISTS and node.label != "params":
        return _tidy_list(node, aliases)
    if node.kind == "name" and node.label in aliases:
        held = aliases[node.label]
        return make(held.kind, held.label, held.children, node.start, node.end, held.value)
    if node.kind == "assign":
        target, value = node.children
        kept_target = target if target.kind == "name" else _tidy(target, aliases)
        return _rebuilt(node, [kept_target, _tidy(value, aliases)])
    if node.kind == "update":
        return node
    return _rebuilt(node, [_tidy(one, aliases) for one in node.children])


def _tidy_list(node: Canon, outer: dict[str, Canon]) -> Canon:
    aliases = dict(outer)
    items: list[Canon] = []
    last = len(node.children) - 1
    for position, child in enumerate(node.children):
        item = _tidy(child, aliases)
        for name in assigned(child):
            aliases.pop(name, None)
        alias = _alias(item)
        if alias is not None and position != last:
            aliases[alias[0]] = alias[1]
            continue
        items.append(item)
    items = _inlined(items)
    if node.kind == "seq" and len(items) == 1:
        return items[0]
    return make(node.kind, node.label, items, node.start, node.end)


def _alias(item: Canon) -> tuple[str, Canon] | None:
    """``(local, place)`` where ``item`` assigns a local a place-naming chain."""
    if item.kind != "assign" or item.label != "=":
        return None
    target, value = item.children
    if target.kind != "name" or not _is_place(value):
        return None
    return target.label, value


def _is_place(node: Canon) -> bool:
    """A chain naming a place: the engine, its attributes, or a member or literal
    index of something that is not itself a plain local or a game value."""
    if node.kind == "name":
        return node.label in {"engine", "attributes"}
    if node.kind == "attr":
        # A game attribute is an object the engine holds: `e=DNSM, e.h.X=v`
        # writes into DNSM.
        return True
    if node.kind not in {"member", "index"}:
        return False
    if node.kind == "index" and node.children[1].kind not in {"num", "str"}:
        return False
    owner = node.children[0]
    return owner.kind in {"member", "index", "attr"} or _is_place(owner)


def _inlined(items: list[Canon]) -> list[Canon]:
    """``items`` with every local read once, in the next item, moved into it."""
    out = list(items)
    position = 0
    while position < len(out) - 1:
        name = _temporary(out[position])
        if name is not None and _reads_once_next(out, position, name):
            value = out[position].children[1]
            out[position + 1] = _replaced(out[position + 1], name, value)
            del out[position]
            continue
        position += 1
    return out


def _temporary(item: Canon) -> str | None:
    if item.kind != "assign" or item.label != "=":
        return None
    target = item.children[0]
    return target.label if target.kind == "name" else None


def _reads_once_next(items: list[Canon], position: int, name: str) -> bool:
    """Whether the next item reads ``name`` once, first and outside any loop,
    and nothing after it reads it before assigning it again."""
    if sum(1 for event in _uses(items[position + 1], name) if event == "read") != 1:
        return False
    if _read_in_loop(items[position + 1], name):
        return False
    if next(iter(_uses(items[position + 1], name)), None) != "read":
        return False
    for later in items[position + 2 :]:
        first = next(iter(_uses(later, name)), None)
        if first == "read":
            return False
        if first == "write":
            return True
    return True


def _read_in_loop(node: Canon, name: str) -> bool:
    """Whether ``name`` is read where a loop would run the read again: a loop's
    condition, step or body (a ``for``'s initializer runs once)."""
    for one in node.walk():
        if one.kind not in LOOPS:
            continue
        repeated = one.children[1:] if one.kind == "for" else one.children
        if any("read" in _uses(part, name) for part in repeated):
            return True
    return False


def _uses(node: Canon, name: str) -> Iterator[str]:
    """``read`` and ``write`` for each use of the local ``name``, in the order
    the code runs them."""
    if node.kind == "function":
        return
    if node.kind == "assign":
        target, value = node.children
        yield from _uses(value, name)
        if target.kind == "name" and target.label == name:
            if node.label != "=":
                yield "read"
            yield "write"
        elif target.kind != "name":
            yield from _uses(target, name)
        return
    if node.kind == "update" and node.children[0].kind == "name":
        if node.children[0].label == name:
            yield "read"
            yield "write"
        return
    if node.kind == "name" and node.label == name:
        yield "read"
        return
    for child in node.children:
        yield from _uses(child, name)


def _replaced(node: Canon, name: str, value: Canon) -> Canon:
    """``node`` with its one read of ``name`` replaced by ``value``."""
    if node.kind == "name" and node.label == name:
        return value
    if node.kind == "function":
        return node
    if node.kind == "assign" and node.children[0].kind == "name":
        return _rebuilt(node, [node.children[0], _replaced(node.children[1], name, value)])
    return _rebuilt(node, [_replaced(one, name, value) for one in node.children])


def assigned(node: Canon) -> set[str]:
    """Every local ``node`` assigns, in it or under it."""
    found: set[str] = set()
    for one in node.walk():
        if one.kind in {"assign", "update"} and one.children[0].kind == "name":
            found.add(one.children[0].label)
    return found


def _rebuilt(node: Canon, children: list[Canon]) -> Canon:
    if all(new is old for new, old in zip(children, node.children, strict=True)):
        return node
    return make(node.kind, node.label, children, node.start, node.end, node.value)


def modules_named(node: Canon) -> Canon:
    """Methods on a short identifier the code never binds, as ``engine.<method>``."""
    bound = assigned(node) | _parameters(node)
    return _named(node, bound)


def _parameters(node: Canon) -> set[str]:
    return {
        param.label
        for one in node.walk()
        if one.kind == "function"
        for param in one.children[0].children
        if param.kind == "name"
    }


def _named(node: Canon, bound: set[str]) -> Canon:
    children = [_named(one, bound) for one in node.children]
    if node.kind == "method" and children:
        receiver = children[0]
        short = receiver.kind == "name" and len(receiver.label) <= MODULE_ALIAS
        free = receiver.label not in bound and receiver.label != "this"
        # A pattern's hole is never a module.
        if short and free and not receiver.label.startswith("$"):
            engine = make("name", "engine", (), receiver.start, receiver.end)
            return make("method", node.label, [engine, *children[1:]], node.start, node.end)
    return _rebuilt(node, children)
