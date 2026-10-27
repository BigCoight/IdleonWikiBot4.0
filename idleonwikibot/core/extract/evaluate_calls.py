"""Evaluating the data subset's member reads, `new` and calls: a collector a call names, and the few built-ins the data uses."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import UnsupportedConstruct
from idleonwikibot.core.extract.evaluate_values import Collector, _js_str
from idleonwikibot.core.extract.values import HaxeMap, MapReserved


class _Calls:
    """Evaluates member access, construction and calls."""

    collectors: dict[str, Collector]

    if TYPE_CHECKING:

        def evaluate(self, node: Node) -> Any: ...

        def _unsupported(self, node: Node) -> UnsupportedConstruct: ...

        def _field(self, node: Node, name: str) -> Node: ...


    def _eval_new_expression(self, node: Node) -> Any:
        # The only constructor the data uses is the Haxe StringMap, which the
        # minifier renames per build -- so the key is "takes no arguments"
        # rather than the mangled name.
        arguments = node.child_by_field_name("arguments")
        if arguments is None or not arguments.named_children:
            return HaxeMap()
        raise self._unsupported(node)

    def _eval_member_expression(self, node: Node) -> Any:
        target = self.evaluate(self._field(node, "object"))
        return self._member(node, target, nodes.own_text(self._field(node, "property")))

    def _eval_subscript_expression(self, node: Node) -> Any:
        target = self.evaluate(self._field(node, "object"))
        index = self.evaluate(self._field(node, "index"))
        return self._member(node, target, index)

    def _member(self, node: Node, target: Any, key: Any) -> Any:
        if isinstance(target, MapReserved):
            return None
        if isinstance(target, HaxeMap):
            if key == "h":
                return target.h
            raise self._unsupported(node)
        if isinstance(target, dict):
            return target[str(key)] if str(key) in target else target[key]
        if isinstance(target, (list, str)):
            if key == "length":
                return len(target)
            return target[int(key)]
        raise self._unsupported(node)

    def _eval_call_expression(self, node: Node) -> Any:
        callee = self._field(node, "function")
        arguments = [
            self.evaluate(child)
            for child in self._field(node, "arguments").named_children
        ]
        if callee.type in {"member_expression", "subscript_expression"}:
            method = nodes.own_text(
                self._field(
                    callee, "property" if callee.type == "member_expression" else "index"
                )
            )
            if method in self.collectors:
                return self.collectors[method](*arguments)
            target = self.evaluate(self._field(callee, "object"))
            return self._invoke(node, target, method, arguments)
        if callee.type == "identifier":
            name = nodes.own_text(callee)
            if name in self.collectors:
                return self.collectors[name](*arguments)
        raise self._unsupported(node)

    def _invoke(self, node: Node, target: Any, method: str, args: list[Any]) -> Any:
        # Extension point for shims that model a fluent chain, such as the
        # dialogue builder: `addDialogueFor(x).addLine_None({...}).addLine_...`
        js_call = getattr(target, "js_call", None)
        if callable(js_call):
            return js_call(method, args)
        if isinstance(target, str):
            if method == "split":
                if not args or args[0] is None:
                    return [target]
                # JavaScript splits into characters on an empty separator;
                # Python raises.
                return list(target) if args[0] == "" else target.split(args[0])
            if method == "toUpperCase":
                return target.upper()
            if method == "toLowerCase":
                return target.lower()
            if method == "trim":
                return target.strip()
            if method == "replace" and len(args) == 2:
                return target.replace(args[0], args[1], 1)
            if method == "concat":
                return target + "".join(_js_str(a) for a in args)
        if isinstance(target, list):
            if method == "concat":
                merged = list(target)
                for arg in args:
                    merged.extend(arg if isinstance(arg, list) else [arg])
                return merged
            if method == "join":
                return (args[0] if args else ",").join(_js_str(x) for x in target)
            if method == "slice":
                return target[args[0] if args else None : args[1] if len(args) > 1 else None]
        raise self._unsupported(node)
