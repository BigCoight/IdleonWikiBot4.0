"""Render pages from the wiki (saves nothing) and scan them.

    python .claude/scratch/W60/check_live.py "<title>" ... [--purge]
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, ".")

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

wiki = Wiki(DEFAULT_API)
if "--purge" in sys.argv:
    wiki.log_in(*upload.credentials(None, None))
for title in [a for a in sys.argv[1:] if not a.startswith("--")]:
    if "--purge" in sys.argv:
        wiki.purge([title])
    body = wiki._call({"action": "parse", "page": title, "prop": "text|sections", "disablelimitreport": "1"})
    html = str(body["parse"]["text"]["*"])
    plain = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    print(f"{title}: bytes {len(html)} | errors {len(re.findall(r'class=.error.|scribunto-error', html))} | <pre {html.count('<pre')}"
          f" | leaked {plain.count('{{')}/{plain.count('}}')} | BAD NUMBER {html.count('BAD NUMBER')} | 1 in INF {html.count('1 in INF')}"
          f" | cards {html.count('class=\"gt-item')} | red links {len(re.findall('class=.new.', html))}"
          f" | headings {[s['line'] for s in body['parse']['sections']][:8]}")
