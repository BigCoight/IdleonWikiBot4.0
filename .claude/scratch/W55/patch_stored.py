"""One-off patch: a value only stored where the rule never reads it is `stored`,
and StatBonusRepo leaves such a term out of the stat."""
import pathlib

s = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = s.read_text(encoding="utf-8")


def sub(old: str, new: str) -> None:
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


sub('''- ``gate``: read in a test (``1 == x ? …``, ``2 < x``): it switches the stat
  rather than scaling it.
''', '''- ``gate``: read in a test (``1 == x ? …``, ``2 < x``): it switches the stat
  rather than scaling it.
- ``stored``: copied into a local, field or entry nothing in the rule reads
  again (Talent Points writes each talent's max level, ``SkillLevelsMAX[n] =
  100 + …``, and never reads it): not part of the stat. Reported only where it
  is the term's sole place.
''')
sub('''            found: set[Stacking] = set()
            for read in _reads_of(walk, local):
                if read.start_byte > child.end_byte and not _replaced(writes, child.end_byte, read):
                    for outer in walk.place(read):
                        found.add(_through(outer, members, group))
            return found''', '''            later = [read for read in _reads_of(walk, local)
                     if read.start_byte > child.end_byte and not _replaced(writes, child.end_byte, read)]
            if not later:
                return {Stacking("stored")}
            return {_through(outer, members, group) for read in later for outer in walk.place(read)}''')
sub('''    for term, node in term_nodes(root, source):
        places = _kinds(node, walk) or {Stacking("unclassified", code=text_of(node.parent or node, source)[:160])}
        for one in places:
            found.setdefault(term, set()).add(Stacking("added") if one.kind == "whole" else one)
    return found''', '''    for term, node in term_nodes(root, source):
        places = _kinds(node, walk) or {Stacking("unclassified", code=text_of(node.parent or node, source)[:160])}
        for one in places:
            found.setdefault(term, set()).add(Stacking("added") if one.kind == "whole" else one)
    for term, places in found.items():
        if len(places) > 1:
            places.discard(Stacking("stored"))
    return found''')
s.write_text(t, encoding="utf-8")

r = pathlib.Path("idleonwikibot/repos/misc/stat_bonus_repo.py")
t = r.read_text(encoding="utf-8")
sub('''    A term that reaches no row is kept on its stat under ``unresolved`` with
    the reason, never dropped: an empty list reads as "nothing feeds this".
    """''', '''    A term that reaches no row is kept on its stat under ``unresolved`` with
    the reason, never dropped: an empty list reads as "nothing feeds this".
    A term the rule only stores where it never reads it back (``stored``) is
    not the stat's and is left out: Talent Points also writes each talent's
    max level, and those bonuses add no points.
    """''')
sub('''            found_source, rows = resolver.rows(term)
            ways = _stacks(stacking.get(str(term), set()), rule)["stacks"]''', '''            if _stacks(stacking.get(str(term), set()), rule)["stacks"] == ["stored"]:
                continue
            found_source, rows = resolver.rows(term)
            ways = _stacks(stacking.get(str(term), set()), rule)["stacks"]''')
r.write_text(t, encoding="utf-8")
