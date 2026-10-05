import re


def name(cell):
    s=cell.strip()
    m=re.match(r'\{\{\s*(TalentIcon|ItemDisplay|Icons|CardIcon|Stampicon)\s*\|([^|}]+)',s,re.I)
    if m and not re.search(r'\]\]\s*$', s) : return m.group(2).strip()
    m=re.match(r'\{\{\s*AlchemyIcon\s*\|([^|}]*)\|([^|}]+)',s,re.I)
    if m: return m.group(2).strip()
    # last link label
    links=re.findall(r'\[\[(?!File:|file:)([^\]|]+)(?:\|([^\]]+))?\]\]',s)
    if links:
        a,b=links[-1]; return (b or a).strip()
    m=re.match(r'\{\{[^|}]+\|([^|}]+)',s)
    if m: return m.group(1).strip()
    s=re.sub(r'\[\[File:[^\]]*\]\]','',s); s=re.sub(r'<[^>]+>','',s)
    return s.strip()
