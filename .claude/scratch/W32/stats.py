import json, re
from collections import Counter, defaultdict
import leaves as L
R=L.R
STATPAGES={'SkillStats','skillstats2','TotalStats','AFKgainrates'}
SINGLE=['ExpMulti.ExpMulti','DropOdds.DropOdds','CritChance.CritChance','CritDamage.CritDamage','PlayerSpeed.PlayerSpeed','PlayerHPmax.PlayerHPmax','PlayerMPmax.PlayerMPmax','PlayerAccTot.PlayerAccTot','DamageDealed.Max','DamageDealed.Min','DamageDealed.Mastery']
ARB=['AllStat','AllStatPCT','AtkCooldownDEC','CardChanceMulti','CatchProwess','ChopProwess','CrystalSpawn','FishProwess','FoodNOTconsume','HitChancePCT','KillPerKill','MiningProwess','MonsterCash','PctMPperSec','QuestEXP','TotalQuestsComplete']
STATS=[k for k in R if k.split('.')[0] in STATPAGES]+SINGLE+['ArbitraryCode.'+a for a in ARB]+[k for k in R if k.startswith(('CauldronStats.','MaxCapacity.'))]
STATS=[s for s in STATS if s in R]
RECURSE=set(STATS)
def direct(key):
    f=R[key]['formula']; out=set(); refs=set()
    for name,args,_ in L.calls(f):
        if name in L.MATH: continue
        r=L.rule_for(name,args)
        if r and r in RECURSE and r!=key: refs.add(r); continue
        if name+'.'+name in RECURSE and name+'.'+name!=key: refs.add(name+'.'+name); continue
        la=[L.lit(a) for a in args]
        out.add(name+'('+', '.join(x if x is not None else '·' for x in la)+')')
    for m in L.DN.finditer(f):
        out.add('DNSM.'+m.group(1)+('.'+(m.group(2) or m.group(3).strip('"')) if (m.group(2) or m.group(3)) else ''))
    for m in L.SV.finditer(f): out.add('save.'+m.group(1)+m.group(2))
    return out, refs
D={s:direct(s) for s in STATS}
def family(sig):
    if sig.startswith('DNSM.'): return '.'.join(sig.split('.')[:2])
    if sig.startswith('save.'): return sig.split('[')[0]
    name=sig.split('(')[0]; a=sig[len(name)+1:-1].split(', ')
    if name in L.branches and len(L.branches[name])>1 and a and a[0]!='·': return f'{name}({a[0]})'
    return name+'()'
if __name__=='__main__':
    print(len(STATS),'stats')
    fam=Counter(); famstats=defaultdict(set); allleaf=set()
    for s,(o,r) in D.items():
        for x in o: fam[family(x)]+=1; famstats[family(x)].add(s); allleaf.add(x)
    print('distinct leaf terms',len(allleaf),'families',len(fam))
    for f,n in fam.most_common(): print(f'{n:4d} {len(famstats[f]):3d} {f}')
    json.dump({s:{'leaves':sorted(o),'refs':sorted(r)} for s,(o,r) in D.items()},open('stats.json','w'),indent=1)
