"""Add the keychain source to bonus_terms.toml and its system to bonus_systems.toml."""
import pathlib

terms = pathlib.Path("idleonwikibot/overrides/names/bonus_terms.toml")
t = terms.read_text(encoding="utf-8")
anchor = '''evidence = "EtcBonuses(e) returns DNSM.TotalStatsETCmap[IDforETCbonus[e]]; TotalStats(\\"calcEtcBonuses\\") fills that map from each equipped item's misc text (TotalStatsDT2) and its UQ value."
'''
assert t.count(anchor) == 1
t = t.replace(anchor, anchor + '''
[[source]]
call = "EtcBonuses"
key = 0
repository = "DungeonKeychainBonusRepo"
match = "bonuses[].bonus"
text = "#match"
via_repository = "EtcBonusRepo"
via_match = "id"
via_value = "bonus"
normalise = "misc"
evidence = "A keychain's definition holds no misc text of its own (UQ1txt \\"0\\"): calcEtcBonuses reads the equipped copy's rolled UQ1txt/UQ2txt instead, drawn from the DungKEYCHAINS rows of its tier (DungeonKeychainBonusRepo). EtcBonuses(\\"52\\") (AGI) counts Dumbphone Chain's \\"Agi\\"."
''', 1)
terms.write_text(t, encoding="utf-8")

systems = pathlib.Path("idleonwikibot/overrides/wiki/bonus_systems.toml")
s = systems.read_text(encoding="utf-8")
anchor = '''[[system]]
repository = "CardRepo"
'''
assert s.count(anchor) == 1
s = s.replace(anchor, '''[[system]]
repository = "DungeonKeychainBonusRepo"
system = "Keychains"
page = "Keychains"
name = "{displayName}"
icon = "item"
family = "Equipment"

''' + anchor, 1)
systems.write_text(s, encoding="utf-8")
