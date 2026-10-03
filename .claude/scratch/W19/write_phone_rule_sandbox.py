"""Creates the W19 phone-rule sandbox: a TemplateStyles copy of the rule and a
test page drawing four bot tables through it. Refuses a page that exists."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
STYLES = "User:BigCoight/sandbox/Phone Rule/styles.css"
PAGE = "User:BigCoight/sandbox/Phone Rule"

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
for title in (STYLES, PAGE):
    if w.read(title) is not None:
        raise SystemExit(f"{title} exists; nothing written")
w.edit(STYLES, (HERE / "phone_rule.css").read_text(encoding="utf-8"),
       "W19: phone rule for tables, TemplateStyles copy for testing", content_model="sanitized-css")
w.edit(PAGE, (HERE / "phone_rule_page.wiki").read_text(encoding="utf-8"),
       "W19: test page for the phone rule")
for title in (STYLES, PAGE):
    got = w._call({"action": "query", "titles": title, "prop": "info|revisions", "rvprop": "ids|user"})
    page = next(iter(got["query"]["pages"].values()))
    print(title, page.get("contentmodel"), page["revisions"][0])
