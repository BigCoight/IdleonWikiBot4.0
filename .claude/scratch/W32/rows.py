import json, re
from collections import Counter
d=json.load(open('live.json',encoding='utf-8'));t=d['texts']
HEAD=re.compile(r'\{\{\s*(?:[Tt]emplate:)?[Ss]killingbonus/head\s*(?:\|([^}]*))?\}\}')
pages={k:v for k,v in t.items() if v and HEAD.search(v) and not k.startswith('User:')}
rows=[]
for title,txt in pages.items():
    txt=txt.replace('{{!}}','|')
    heads=list(HEAD.finditer(txt))
    for i,m in enumerate(heads):
        head=(m.group(1) or '').strip()
        end=txt.find('\n|}', m.end())
        if end<0: end=len(txt)
        body=txt[m.end():end]
        for chunk in re.split(r'\n\|-[^\n]*', body)[1:]:
            chunk=chunk.strip()
            if not chunk: continue
            if not chunk.startswith('|'):
                rows.append(dict(page=title,table=head,kind='other',raw=chunk)); continue
            cells=[c.strip() for c in re.split(r'\|\|', chunk[1:])]
            if len(cells)<3:
                cells=[c.strip() for c in re.split(r'\n\|', '\n'+chunk) if c.strip()]
            while len(cells)<3: cells.append('')
            rows.append(dict(page=title,table=head,kind='row',name=cells[0],cat=cells[1],desc='||'.join(cells[2:])))
R=[r for r in rows if r['kind']=='row']
print(len(pages),'pages',len(R),'rows', len(rows)-len(R),'non-row lines')
c=Counter(r['page'] for r in R)
for k,v in c.most_common(): print(v,k)
json.dump(rows,open('rows.json','w',encoding='utf-8'),indent=0)
for r in rows:
    if r['kind']!='row': print('NONROW',r['page'],'|',r['raw'][:90])
