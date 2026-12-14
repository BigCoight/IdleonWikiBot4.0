"""How the edit reader compares one term or factor: a switch, a scaled value, a replaced call, a gate."""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.core.diff import fragment_nodes, reading
from idleonwikibot.core.diff.fragment_nodes import (
    Binary,
    Literal,
    Node,
    Number,
    Reference,
)
from idleonwikibot.core.wiki.numbers import figure

if TYPE_CHECKING:
    from idleonwikibot.core.diff.term_edit import TermEdit
from idleonwikibot.core.diff.structure.parse import Choice
from idleonwikibot.core.diff.structure.terms import (
    Context,
    _calls,
    _in,
    _is_number,
    _is_switch,
    _key,
    _listed,
    _ranked,
    _Rewrite,
    _rule_name,
    _scaled,
    _sided,
    _stated,
    _text,
)


class _TermEdits:
    """Reads the edits inside one term or factor."""

    context: Context
    lower_is_better: bool

    def gate(self, a: Node, b: Node, where: str) -> list[TermEdit] | None:
        """A whole expression newly behind a condition, or no longer behind one."""
        if isinstance(b, Choice):
            if _key(b.then) == _key(a):
                said = f"a gate: only when `{b.condition}`; otherwise `{_text(b.otherwise)}`"
            elif _key(b.otherwise) == _key(a):
                said = f"a case: when `{b.condition}`, `{_text(b.then)}` instead"
            else:
                return None
            return [self.told("added", "", f"if {b.condition} then", said + _in(where))]
        if isinstance(a, Choice):
            if _key(a.then) == _key(b):
                said = f"the gate on `{a.condition}` (it gave `{_text(a.otherwise)}` otherwise)"
            elif _key(a.otherwise) == _key(b):
                said = f"the case for `{a.condition}` (it gave `{_text(a.then)}`)"
            else:
                return None
            return [self.told("removed", f"if {a.condition} then", "", said + _in(where))]
        return None

    def term(self, kind: str, op: str, node: Node, where: str) -> TermEdit:

        text = f"{op} {_ranked(node, 3 if op in ('*', '/') else 2)}"
        said = self.switched(op, node) or reading.read(text)
        if said is None and isinstance(node, Number):
            said = f"a constant, {op} {node.text}"
        notes = self.fresh_calls(node)
        told = None
        if said is not None:
            told = said + _in(where) + notes
        elif notes or where:
            told = f"`{reading.tidy(text)}`" + _in(where) + notes
        return _sided(kind, text, told or "")

    def switched(self, op: str, node: Node) -> str | None:
        """A term on a switch, read as what it does when the switch is on."""
        shape = _scaled(node)
        if shape is None and isinstance(node, Binary) and node.operator == "+" and _is_number(node.left, 1.0):
            shape = True, 1.0, node.right
        if shape is None or not self.switch(shape[2]):
            return None
        one, constant, switch = shape
        if one and op == "*":
            said = f"`{_text(switch)}`, a factor of ×{figure(1 + constant)} when on"
            return said + _stated(switch, 1 + constant)
        if not one and op in ("+", "-"):
            verb = "adding" if op == "+" else "taking away"
            return f"`{_text(switch)}`, {verb} {figure(constant)} when on" + _stated(switch, None)
        return None

    def replaced(self, a: Node, b: Node, where: str, root: bool) -> TermEdit:
        leaves = (Number, Reference, Literal)
        if root and not (isinstance(a, leaves) and isinstance(b, leaves)):
            raise _Rewrite
        before, after = _text(a), _text(b)
        said = reading.retuned(before, after) or reading.moved(before, after)
        if said is None and isinstance(a, Literal) and isinstance(b, Literal):
            said = f"a value, {before} becomes {after}"
        if said is None and _calls(a) and _calls(a) == _calls(b):
            names = _listed(sorted(_calls(a)))
            was, now = reading.read(f"* {before}"), reading.read(f"* {after}")
            if was and now and was.startswith(names + ", ") and now.startswith(names + ", "):
                said = (f"{names}, no longer {was.removeprefix(names + ', ')}; "
                        f"now {now.removeprefix(names + ', ')}")
        return self.told("retuned", before, after, (said + _in(where)) if said else "")

    def factor(
        self, op: str, old: Node, new: Node, found: list[TermEdit], sign: int, where: str
    ) -> list[TermEdit]:
        """A constant retuned inside one term, read as what the term now does."""
        if len(found) != 1 or found[0].kind != "retuned":
            return found
        was, now = _scaled(old), _scaled(new)
        if was is None or now is None:
            return found
        (one_old, c_old, x_old), (one_new, c_new, x_new) = was, now
        if one_old != one_new or _key(x_old) != _key(x_new):
            return found
        constant = reading.retuned(figure(c_old), figure(c_new))
        if constant is None:
            return found
        switch = self.switch(x_new)
        if one_new and switch and op in ("*", "/"):
            before, after = 1 + c_old, 1 + c_new
            said = f"{constant}: the factor is ×{figure(before)} → ×{figure(after)} when `{_text(x_new)}` is on"
        elif switch and not one_new:
            before, after = c_old, c_new
            said = f"{constant}: it adds {figure(c_old)} → {figure(c_new)} when `{_text(x_new)}` is on"
        else:
            before, after = c_old, c_new
            said = f"{constant}: the rate is {figure(c_old)} → {figure(c_new)} per unit of `{_text(x_new)}`"
        said += self.verdict(before, after, sign)
        said += _stated(x_new, 1 + c_new if one_new and switch else None)
        return [self.told("retuned", found[0].before, found[0].after, said + _in(where))]

    def verdict(self, before: float, after: float, sign: int) -> str:
        if sign == 0 or before == after:
            return ""
        better = (after > before) == (sign > 0)
        if self.lower_is_better:
            better = not better
        return ", a buff" if better else ", a nerf"

    def switch(self, node: Node) -> bool:
        """Whether every call in a node is a rule that returns only 0 or 1."""
        found = fragment_nodes.references(node)
        return bool(found) and all(_is_switch(self.context.rules.get(_rule_name(one), "")) for one in found)

    def fresh_calls(self, node: Node) -> str:
        notes = []
        for one in fragment_nodes.references(node):
            name = _rule_name(one)
            if name in self.context.fresh:
                body = reading.tidy(" ".join(self.context.rules.get(name, "").split()))
                notes.append(f"; `{name}` is new in this patch: `{body}`")
        return "".join(notes)

    def told(self, kind: str, before: str, after: str, said: str) -> TermEdit:
        from idleonwikibot.core.diff.term_edit import TermEdit

        return TermEdit(kind, before, after, told=said)
