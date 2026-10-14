"""Rift Skill Mastery's account-wide lines (RiftSkillETC) and `|` alternatives in a source's where."""
import pathlib


def edit(path: str, old: str, new: str) -> None:
    p = pathlib.Path(path)
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60])
    p.write_text(t.replace(old, new), encoding="utf-8")


edit("idleonwikibot/core/bonuses/resolve.py", '''    #: Only the rows whose field equals a value (``cauldron=Vials``), or with
    #: ``!=`` every row but those: one repository may hold two of the game's
    #: tables, and a key is only ever read in its own.''', '''    #: Only the rows whose field equals a value (``cauldron=Vials``), or with
    #: ``!=`` every row but those: one repository may hold two of the game's
    #: tables, and a key is only ever read in its own. Values joined with ``|``
    #: are each compared (``skill!=0|2|18``).''')
edit("idleonwikibot/core/bonuses/resolve.py", '''        held = {_same(one) for one, _ in _values(row, path.strip())}
        return (value.strip() in held) != negate''', '''        held = {_same(one) for one, _ in _values(row, path.strip())}
        return any(one.strip() in held for one in value.split("|")) != negate''')
edit("idleonwikibot/overrides/names/bonus_terms.toml",
     '''#   where      = "cauldron=Vials"    # only these rows ("!=" for all but these)''',
     '''#   where      = "cauldron=Vials"    # only these rows ("!=" for all but these;
#                                    #   "a|b" for either)''')

RIFT = '''[[source]]
call = "RiftStuff"
dispatch = "RiftSkillETC"
key = 1
key_offset = -2
{range}repository = "RiftSkillMasteryFacts"
match = "line"
where = "{where}"
text = "bonus"
evidence = "{evidence}"
'''
EVIDENCE = ("RiftStuff('RiftSkillETC', t) sums RiftStuff('RiftSkillBonus,s', t + 2) over skills "
            "s = 0 to 17 (Spelunking, 18, is not counted): line 3 (+10% All Skill EXP) at t = 1, line 5 "
            "(+1% Printer Output) at t = 3, line 6 (+25% All Skill EXP) at t = 4")
EVIDENCE2 = ("RiftStuff('RiftSkillETC', 2) sums line 4 (+5% All Skill Efficiency) over the skills "
             "0 to 17 the code does not skip: 0, 2, 3, 5, 6 and 8 are left out")
block = "\n".join([
    RIFT.format(range="key_min = 1\nkey_max = 2\n", where="skill!=18", evidence=EVIDENCE),
    RIFT.format(range="key_min = 3\nkey_max = 5\n", where="skill!=18", evidence=EVIDENCE),
    RIFT.format(range="key_min = 2\nkey_max = 3\n", where="skill!=0|2|3|5|6|8|18", evidence=EVIDENCE2),
])
edit("idleonwikibot/overrides/names/bonus_terms.toml", '''[[source]]
call = "RandomEvent"
dispatch = "KillroyBonuses"''', block + '''
[[source]]
call = "RandomEvent"
dispatch = "KillroyBonuses"''')
