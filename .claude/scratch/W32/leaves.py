import json, re, sys
from collections import Counter, defaultdict
R=json.load(open(r'C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.22/logic/_rules.json'))
branches=defaultdict(set)
for k in R: p,_,b=k.partition('.'); branches[p].add(b)
IDENT=re.compile(r'[A-Za-z_]\w*')
def split_args(s):
    out=[];depth=0;cur='';q=False
    for ch in s:
        if ch=='"': q=not q
        if not q:
            if ch in '([{': depth+=1
            elif ch in ')]}': depth-=1
            elif ch==',' and depth==0: out.append(cur.strip()); cur=''; continue
        cur+=ch
    if cur.strip(): out.append(cur.strip())
    return out
def lit(a):
    a=a.split(' = ')[0].strip()
    if re.fullmatch(r'"[^"]*"|-?\d+(\.\d+)?',a): return a.strip('"')
    return None
def calls(f):
    i=0
    while True:
        m=re.compile(r'(?<![\w.])([A-Za-z_]\w*)\(').search(f,i)
        if not m: return
        j=m.end();depth=1;q=False
        while j<len(f) and depth:
            c=f[j]
            if c=='"': q=not q
            elif not q:
                if c=='(': depth+=1
                elif c==')': depth-=1
            j+=1
        yield m.group(1), split_args(f[m.end():j-1]), m.start()
        i=m.end()
MATH={'max','min','pow','round','floor','ceil','abs','push','range','randomInt','split','getLOG','charAt','indexOf','substring','Math','sqrt','log','exp','lavaLog','parseFloat','parseInt','Number','String','growTo','setAnimation','getFont','getActorType','randomFloatBetween','getServerVarLoad'}
DN=re.compile(r'cache\.DNSM\.(\w+)(?:\.(\w+)|\[("[^"]*"|\d+)\])?')
SV=re.compile(r'\bsave\.(\w+)((?:\[\d+\])*)')
def rule_for(name,args):
    if name in branches:
        bs=branches[name]
        if args:
            a=lit(args[0])
            if a is not None:
                a2=a.replace(' ','_')
                if a2 in bs: return f'{name}.{a2}'
                if a in bs: return f'{name}.{a}'
        if len(bs)==1: return None  # a lookup page (EtcBonus etc) is a leaf
    return None
def leaves(key):
    f=R[key]['formula']; out=set(); refs=set()
    for name,args,_ in calls(f):
        if name in MATH: continue
        r=rule_for(name,args)
        if r and r!=key: refs.add(r); continue
        la=[lit(a) for a in args]
        sig=name+'('+', '.join(x if x is not None else '·' for x in la)+')'
        out.add(sig)
    for m in DN.finditer(f):
        out.add('DNSM.'+m.group(1)+('.'+(m.group(2) or m.group(3).strip('"')) if (m.group(2) or m.group(3)) else ''))
    for m in SV.finditer(f):
        out.add('save.'+m.group(1)+m.group(2))
    return out, refs
if __name__=='__main__':
    for k in sys.argv[1:]:
        o,r=leaves(k); print(k); print('  refs:',sorted(r)); print('  leaves:'); [print('   ',x) for x in sorted(o)]
