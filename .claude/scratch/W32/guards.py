"""Survey: the conditions that guard each term of every stored stat rule; sends nothing.

A term is guarded by the left side of an `&&` it sits right of, the test of a
`?:` it sits in a branch of (negated on the else side), and the test of an `if`.
Prints the distinct atomic conditions with how many rules hold them, and writes
every rule's guarded terms to guards.json beside this script.
"""
import json, pathlib, re, sys
from collections import Counter, defaultdict

from idleonwikibot.core.bonuses.terms import rule_code, code_terms
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse

here = pathlib.Path(__file__).parent
wt = pathlib.Path(__file__).parents[3]
facts = json.loads((wt / "generated/sections/1.22/_customblocks.json").read_text(encoding="utf-8"))
blocks = facts["stat_formulas"]["blocks"]


def short(text: str) -> str:
    text = re.sub(r"\b[a-z]\._customBlock_", "", text)
    text = text.replace('a.engine.getGameAttribute(', 'GA(').replace("c.asNumber(", "num(")
    return re.sub(r"\s+", " ", text)[:160]


def atoms(node, source):
    """A condition split on && and ||."""
    while node.type == "parenthesized_expression":
        node = node.named_children[0]
    if node.type == "binary_expression":
        op = node.child_by_field_name("operator")
        if op is not None and text_of(op, source) in ("&&", "||"):
            return atoms(node.child_by_field_name("left"), source) + atoms(node.child_by_field_name("right"), source)
    return [short(text_of(node, source))]


def guards(node, source):
    out = []
    child, parent = node, node.parent
    while parent is not None:
        if parent.type == "binary_expression":
            op = parent.child_by_field_name("operator")
            if op is not None and text_of(op, source) == "&&" and parent.child_by_field_name("right") == child:
                out += atoms(parent.child_by_field_name("left"), source)
        elif parent.type == "ternary_expression":
            test = parent.child_by_field_name("condition")
            if child == parent.child_by_field_name("consequence"):
                out += atoms(test, source)
            elif child == parent.child_by_field_name("alternative"):
                out += ["NOT " + one for one in atoms(test, source)]
        elif parent.type == "if_statement":
            test = parent.child_by_field_name("condition")
            if child != test:
                out += atoms(test, source)
        child, parent = parent, parent.parent
    return out


LOCATION = re.compile(r"CurrentMap|Dungon|Holes\"?\)?\[0\]|MapNow|Boss|boss|Monster|Mob|Deathnote|World|Cavern|Caverns", re.I)
counts, per_rule = Counter(), defaultdict(dict)
for block, rules in blocks.items():
    for name, rule in rules.items():
        if rule.get("expression") is None and not rule.get("statements"):
            continue
        code = rule_code(rule)
        source = code.encode()
        root = parse(source).root_node
        stack = [root]
        found = defaultdict(set)
        while stack:
            node = stack.pop()
            stack.extend(node.children)
            if node.type == "call_expression":
                function = node.child_by_field_name("function")
                prop = function.child_by_field_name("property") if function is not None and function.type == "member_expression" else function
                if prop is not None and text_of(prop, source).startswith("_customBlock_"):
                    for one in guards(node, source):
                        found[one].add(short(text_of(node, source))[:80])
        for atom, terms in found.items():
            counts[atom] += 1
            per_rule[f"{block}.{name}"][atom] = sorted(terms)
(here / "guards.json").write_text(json.dumps(per_rule, indent=1, ensure_ascii=False), encoding="utf-8")
print("rules with a guarded term:", len(per_rule), "distinct conditions:", len(counts))
loc = [(a, n) for a, n in counts.most_common() if LOCATION.search(a)]
print("location-like conditions:", len(loc))
for a, n in loc[:60]:
    print(f"{n:4} {a}")
