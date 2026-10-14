"""For a rule, each term whose places come out empty or unclassified: its ancestors up to the statement."""
import pathlib, sys
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.core.bonuses.terms import Formulas, rule_code, term_nodes
from idleonwikibot.core.bonuses import stacking as S
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.misc.stat_formulas import STAT_FORMULAS
from idleonwikibot.facts.misc.screen_formulas import SCREEN_FORMULAS
repo = Source.for_version(Version("1.22", pathlib.Path(sys.argv[1]))).repo(StatBonusRepo)
rec = repo.fact(STAT_FORMULAS).model_dump(); scr = repo.fact(SCREEN_FORMULAS)
rec["blocks"].update(scr.model_dump()["blocks"])
F = Formulas.from_record(rec)
for rule in sys.argv[2:]:
    code = rule_code(F.rules[rule]); src = code.encode(); root = parse(src).root_node
    walk = S._Walk(src, root)
    print(f"\n##### {rule} ({len(code)} chars)")
    shown = 0
    for term, node in term_nodes(root, src):
        k = S._kinds(node, walk)
        if k and all(o.kind != "unclassified" for o in k): continue
        chain, n = [], S._up(node, src)
        while n.parent is not None and n.parent.type not in S.STOPS and len(chain) < 8:
            p = n.parent
            chain.append(p.type + ("[" + S._op(p, src) + "]" if p.type == "binary_expression" else "") +
                          ("=" + (S._local(n, src, walk.names) or "") if S._local(n, src, walk.names) else ""))
            n = S._up(p, src) if p.type != "binary_expression" else p
        print(f"- {term}: {sorted((o.kind, o.code[:60]) for o in k)}\n    up: {' > '.join(chain)}\n    stmt: {text_of(n.parent, src)[:200] if n.parent else ''}")
        shown += 1
        if shown > 6: break
