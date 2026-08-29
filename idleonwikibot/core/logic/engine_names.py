"""What the engine's minified letters actually are, taken off the bundle.

A rule that reads ``if ("Tutorial" not in c.getCurrentSceneName())`` is telling
a reader about ``c``, which is scoped to nothing they can see: its declared
inputs are ``t``, ``i`` and ``s``. The same goes for ``u.getServerVarLoad``,
``D.contains`` and ``cache.DNSM.ShinyBonusS = new l()``. These are the engine
showing through the formula.

**Nothing here is inferred.** The Haxe compiler writes a registration line for
every class it emits -- ``c.__name__ = "com.stencyl.behavior.Script"`` -- so the
bundle states what each letter is. Measured on 1.20a: **1,075 classes name
themselves, and not one minified letter is bound to two of them.** That is the
proof the brief asked for before treating ``c`` as one namespace, and it is why
decision 22 does not bite: ``new l()`` is a ``haxe.ds.StringMap`` because the
bundle says so, not because the constructor looks like one.

| letter | is | sites in the corpus |
| --- | --- | ---: |
| ``c`` | ``com.stencyl.behavior.Script`` | 211 |
| ``n`` | ``js.Boot`` | 415, left alone |
| ``D`` | ``com.stencyl.utils.Utils`` | 35 |
| ``u`` | ``FirebaseStorage`` | 36 of 47 |
| ``y`` | ``StringTools`` | 4 |
| ``l`` | ``haxe.ds.StringMap`` | 24 |

**A letter is resolved per site, never by its spelling.** Eleven of ``u``'s 47
sites are an ordinary temporary that happens to be called ``u``, and
``t.getAnimation()``, ``t.getX()`` and ``s.push()`` are methods on values the
formula computed. A rule keyed on the letter would have turned five method calls
on a value into what looks like a plain function. So :meth:`EngineClasses.of`
walks the scopes between the site and the module, and refuses the moment
anything closer binds that name.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from tree_sitter import Node, Tree

#: Nodes that open a new binding scope. A name declared inside one of these is
#: not the module's class of the same letter.
SCOPES = frozenset(
    {
        "program",
        "function_declaration",
        "function_expression",
        "generator_function_declaration",
        "arrow_function",
        "method_definition",
    }
)

#: The Haxe runtime, whose ``__cast`` is 415 sites of deliberate residue
#: (decision 61). Naming its receiver would rewrite every one of them for a
#: category this project has decided not to touch until somebody proves the cast
#: never changes a value.
LEFT_ALONE = frozenset({"js.Boot"})

#: Stencyl's script helper class. Its members are the game's own scripting
#: verbs -- ``randomInt``, ``getCurrentSceneName``, ``switchScene`` -- and the
#: receiver is a module namespace rather than a value the formula computes, so
#: ``c.randomInt(1, 6)`` means ``randomInt(1, 6)`` and nothing is lost by
#: dropping it. Every other class keeps a name: ``Utils.contains`` unqualified
#: would read as a piece of Idleon, and would be listed as one.
SCRIPT = "com.stencyl.behavior.Script"


@dataclass
class EngineClasses:
    """The bundle's own name for each of its minified classes.

    Built once per bundle -- the walk is over the whole tree -- and asked a
    question per rendered receiver.
    """

    #: Minified name to fully qualified name, from ``X.__name__ = "..."``.
    qualified: dict[str, str] = field(default_factory=dict)
    #: The extent of the scope those classes are declared in, so that
    #: :meth:`of` knows which scopes are *between* a site and the module.
    module: tuple[int, int] = (0, 0)
    _shadowed: dict[tuple[int, int, str], bool] = field(default_factory=dict)

    def short(self, minified: str) -> str | None:
        """The last segment of the qualified name, or None if unknown."""
        found = self.qualified.get(minified)
        return found.rsplit(".", 1)[-1] if found else None

    def of(self, node: Node, source: bytes) -> str | None:
        """The engine class this identifier names here, or None.

        None when the letter is not a class, when a nearer scope binds it (an
        ordinary temporary that happens to be called ``u``), or when the class
        is one this project leaves alone.
        """
        if node.type != "identifier":
            return None
        name = source[node.start_byte : node.end_byte].decode("utf-8", "replace")
        found = self.qualified.get(name)
        if found is None or found in LEFT_ALONE:
            return None
        return None if self._is_shadowed(node, name, source) else found

    def _is_shadowed(self, node: Node, name: str, source: bytes) -> bool:
        """Whether anything between this site and the module binds ``name``."""
        scope = node.parent
        while scope is not None:
            if scope.type in SCOPES:
                if scope.start_byte <= self.module[0] and scope.end_byte >= self.module[1]:
                    return False
                key = (scope.start_byte, scope.end_byte, name)
                if key not in self._shadowed:
                    self._shadowed[key] = _binds(scope, name, source)
                if self._shadowed[key]:
                    return True
            scope = scope.parent
        return False


def _binds(scope: Node, name: str, source: bytes) -> bool:
    """Whether one scope declares, assigns or receives ``name`` itself.

    Nested scopes are skipped: what they bind is theirs. An assignment counts
    as well as a declaration, because the minifier writes ``u = <expr>`` inside
    a function with no ``var`` in front of it.
    """
    stack = [scope]
    while stack:
        node = stack.pop()
        if node is not scope and node.type in SCOPES:
            continue
        kind = node.type
        if kind == "variable_declarator":
            if _is_named(node.child_by_field_name("name"), name, source):
                return True
        elif kind == "assignment_expression":
            if _is_named(node.child_by_field_name("left"), name, source):
                return True
        elif kind == "formal_parameters" and any(
            _is_named(child, name, source) for child in node.named_children
        ):
            return True
        stack.extend(node.children)
    return False


def _is_named(node: Node | None, name: str, source: bytes) -> bool:
    if node is None or node.type != "identifier":
        return False
    return source[node.start_byte : node.end_byte].decode("utf-8", "replace") == name


def engine_classes(tree: Tree, source: bytes) -> EngineClasses:
    """Read every ``X.__name__ = "a.b.C"`` registration out of the bundle.

    A letter registered twice is dropped rather than resolved. That has never
    happened -- 1,075 classes, no collisions -- and if a future build does it,
    "this letter means two things here" is a finding, not something to pick a
    winner for.
    """
    seen: dict[str, set[str]] = {}
    declared: dict[str, Node] = {}
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if node.type != "assignment_expression":
            continue
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")
        if left is None or right is None:
            continue
        if left.type != "member_expression" or right.type != "string":
            continue
        prop = left.child_by_field_name("property")
        owner = left.child_by_field_name("object")
        if prop is None or owner is None or owner.type != "identifier":
            continue
        if source[prop.start_byte : prop.end_byte] != b"__name__":
            continue
        minified = source[owner.start_byte : owner.end_byte].decode("utf-8", "replace")
        seen.setdefault(minified, set()).add(
            source[right.start_byte : right.end_byte].decode("utf-8", "replace").strip("\"'")
        )
        declared[minified] = owner

    qualified = {name: next(iter(found)) for name, found in seen.items() if len(found) == 1}
    return EngineClasses(qualified=qualified, module=_module_extent(declared, qualified))


def _module_extent(declared: dict[str, Node], qualified: dict[str, str]) -> tuple[int, int]:
    """The extent of the scope the classes are registered in.

    Taken from the registrations rather than assumed to be the program: the
    whole bundle is wrapped in one function expression, so the classes live
    inside *that* and a site's scope walk has to know where to stop.

    The commonest enclosing scope wins, not the first or the widest. A single
    class registered from inside some helper would otherwise decide this, and
    picking the widest would land on the program -- which would put the module
    itself between every site and the stop, so every letter would look shadowed
    and nothing would resolve at all.
    """
    counted: dict[tuple[int, int], int] = {}
    for name in qualified:
        node: Node | None = declared[name].parent
        while node is not None:
            if node.type in SCOPES:
                extent = (node.start_byte, node.end_byte)
                counted[extent] = counted.get(extent, 0) + 1
                break
            node = node.parent
    if not counted:
        return (0, 0)
    return max(counted, key=lambda extent: counted[extent])
