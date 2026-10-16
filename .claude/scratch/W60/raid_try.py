import json, random, sys
sys.path.insert(0, ".")
from idleonwikibot.repos.version import Version
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.server.tournament_raid_repo import TournamentRaidLineupRepo
s = Source.for_version(Version("1.22"))
cdb = json.load(open("generated/sections/1.22/CompanionDB.json", encoding="utf8"))
roster = {}
for _k, o in s.repo(TournamentRaidLineupRepo).items():
    roster.setdefault(o.difficulty, []).extend([float(cdb[o.companion][9 if o.plus else 7])] * o.count)
rng = random.Random(1)
def queue(player, enemy, runs=4000):
    wins = 0
    for _ in range(runs):
        a, b, i, j = player, enemy, 0, 0
        while i < len(a) and j < len(b):
            if rng.random() < a[i] / (a[i] + b[j]): j += 1
            else: i += 1
        wins += j == len(b)
    return wins / runs
for d, e in sorted(roster.items()):
    E = sum(e)
    row = []
    for P, n in ((2000, 20), (5000, 25), (10000, 40), (20000, 60)):
        row.append((P, n, round(P / (P + E), 3), round(queue([P / n] * n, e), 3)))
    print(d, len(e), "pets, total", E, row)
