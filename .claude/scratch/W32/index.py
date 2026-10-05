import json, glob, re, os
from collections import defaultdict, Counter
ROOT=r'C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.22/repo'
NAMEF=('displayName','name','title','book','godName')
def norm(s): 
    s=s.replace('_',' ').replace('&#039;',"'").replace('’',"'")
    return re.sub(r'[^a-z0-9]','',s.lower())
idx=defaultdict(list)
for p in glob.glob(ROOT+'/**/*.json',recursive=True):
    repo=os.path.basename(p)[:-5]
    if repo in ('StatBonusRepo','AssetRepo','DialogueLineRepo','TextMarkReadoutRepo','DisplayNameRepo'): continue
    d=json.load(open(p,encoding='utf-8'))
    if not isinstance(d,dict): continue
    for k,row in d.items():
        if not isinstance(row,dict): continue
        for f in NAMEF:
            v=row.get(f)
            if isinstance(v,str) and v.strip():
                idx[norm(v)].append((repo,k,f)); 
        if repo in ('ItemRepo',) : pass
json.dump(idx,open('nameidx.json','w'))
rows=json.load(open('rows_named.json',encoding='utf-8'))
def cands(nm):
    n=norm(nm); out=idx.get(n,[])
    if not out and n.endswith('card'): out=idx.get(n,[])
    return out
hit=Counter(); byrepo=Counter(); miss=[]
for r in rows:
    c=cands(r['nm']); r['cands']=c
    if c: hit['matched']+=1; byrepo[c[0][0]]+=1
    else: hit['unmatched']+=1; miss.append(r)
print(hit); print(byrepo.most_common(40))
json.dump(rows,open('rows_matched.json','w',encoding='utf-8'),indent=0)
mc=Counter(r['nm'] for r in miss)
print(len(mc)); print(mc.most_common(120))
