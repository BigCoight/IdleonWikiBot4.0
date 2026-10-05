"""Rewrites the sandbox lists so their source is the template call, drawn by the
live module; checks each page's render afterwards. Dry run without `--go`."""
import re, sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

BASE = "User:BigCoight/sandbox/Bonus Places"
LISTS = ["Drop Rate", "Critical Chance", "Kill Per Kill", "Boss Damage", "STR"]
w = Wiki(DEFAULT_API)
pages = {f"{BASE}/{stat}": "{{BonusModifiers|title=" + stat + "|stat=" + stat + "}}\n" for stat in LISTS}
for title, text in pages.items():
    print(title, "<-", text.strip())
if "--go" not in sys.argv:
    sys.exit("dry run")
w.log_in(*upload.credentials(None, None))
for title, text in pages.items():
    rev = w.revisions([title])[title]
    if rev and rev.user != "BigCoight":
        sys.exit(f"{title} last edited by {rev.user}; stopping")
    w.edit(title, text, "Bonus list as an article calls it")
    html = w._call({"action": "parse", "formatversion": "2", "page": title, "prop": "text|wikitext",
                    "disablelimitreport": "1"}, post=True)["parse"]
    errors = len(re.findall(r'class="(?:error|scribunto-error)', html["text"]))
    red = len(re.findall(r'class="new"', html["text"]))
    print(f"saved {title} {w.revisions([title])[title].revid}: source {html['wikitext'].strip()!r}, "
          f"errors {errors}, red links {red}, tables {html['text'].count('<table')}, "
          f"level boxes {html['text'].count('gtc-field')}")
