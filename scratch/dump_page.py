import sys
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
WIKI = Wiki(DEFAULT_API)
for title in sys.argv[1:]:
    print(f"========== {title} ==========")
    print(WIKI.read(title) or "(missing)")
