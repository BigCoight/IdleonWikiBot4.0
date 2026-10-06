"""``wiki-item-migrate`` -- point the item articles at the generated blocks.

This is the one command that writes articles in bulk, and every rule below
exists because of that.

**The wiki is the input.** Each page is read at the moment it is written and its
new text built from what was there, not from a snapshot taken earlier. An editor
who changed a page an hour ago keeps their change.

**A page is refused rather than risked.** Before anything is sent, each page has
to pass on its own: it exists, it is not a redirect, it does not carry the
generated marker, the game still defines its item, building it twice gives the
same text, and every ``{{Sources/datarow}}`` call and ``notes=`` it holds is
still in the new text. A page failing any of those is reported and left alone,
and the rest of the run continues.

**Nothing is created unless ``--create`` says so.** These are articles people
wrote, and a title with no page behind it is not one this brings into existence
by accident. With the flag it will, for an item in the Slab that has no article:
the Slab is the game's own list of what a player collects, and an item on it
with no page is a gap rather than a decision. A page it creates holds the blocks
and nothing else -- there is no prose to lose and none is invented.

``--pages`` holds a run to a list somebody has read, and ``--limit`` to a
tranche of it.

**No marker is written.** The marker promises the next run replaces the page,
which would be a lie: the bot has no more claim on an article after this than
before, and the guard that refuses marked pages to other commands still stands.

``wiki-edit-once`` is the tool for one article and says why it takes no list.
This is not that command with a list bolted on: it does one specific migration,
it checks what it is replacing, and it refuses anything it does not recognise.
"""

from __future__ import annotations

import argparse
import difflib
import html as H
from pathlib import Path

from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import client, item_page, upload, written_source
from idleonwikibot.core.wiki.client import Wiki, WikiError

#: What the edit summary says, on somebody else's page.
SUMMARY = ("Point this item's tables at the generated blocks; notes and "
           "hand-written content kept")

#: How many pages a run writes when nothing says otherwise. A first tranche is
#: meant to be read before the rest follow.
TRANCHE = 20

#: Lines of unchanged text around each change in a diff.
CONTEXT = 2


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    migrate = subcommands.add_parser(
        "wiki-item-migrate",
        help="Rewrite item articles to call the generated blocks. Prints the "
        "plan and stops unless --upload is given.",
    )
    migrate.add_argument(
        "--pages",
        type=Path,
        help="A file of page titles, one per line, to limit the run to. "
        "Without it every item article the wiki has is considered.",
    )
    migrate.add_argument(
        "--limit",
        type=int,
        default=TRANCHE,
        help=f"How many pages to write. Default {TRANCHE}, a tranche to read "
        f"before the rest follow. Pass 0 for no limit.",
    )
    add_api(migrate)
    migrate.add_argument(
        "--username",
        help="The wiki account. The password is never printed or stored.",
    )
    migrate.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    migrate.add_argument(
        "--summary", default=SUMMARY,
        help="The edit summary. Says why on somebody else's page.",
    )
    migrate.add_argument(
        "--create", action="store_true",
        help="Also create a page for an item that is in the Slab and has none. "
        "Off by default: this command edits articles, it does not invent them.",
    )
    migrate.add_argument(
        "--diff", action="store_true",
        help="Show what would change on each page, not just that it would.",
    )
    migrate.add_argument(
        "--upload", action="store_true",
        help="Actually make the edits. Without this nothing is sent.",
    )
    migrate.add_argument(
        "--yes", action="store_true",
        help="Do not ask. For a run with nobody watching.",
    )
    migrate.set_defaults(handler=run_wiki_item_migrate)


def _items(wiki: Wiki) -> dict[str, list[dict[str, str]]]:
    """Every item the game defines, by the name the wiki calls it."""
    found: dict[str, list[dict[str, str]]] = {}
    at = 0
    while True:
        got = wiki._call({
            "action": "cargoquery", "format": "json", "tables": "ItemData",
            "fields": "Name,InternalName,SlabOrder", "limit": "500",
            "offset": str(at),
        })
        rows = [one["title"] for one in got.get("cargoquery", [])]
        for one in rows:
            found.setdefault(H.unescape(one["Name"] or ""), []).append(one)
        at += len(rows)
        if len(rows) < 500:
            return found


def _written(wiki: Wiki, items: dict[str, list[dict[str, str]]]
             ) -> dict[str, list[written_source.Written]]:
    """Every hand-written source, by the item it is about.

    Two feeds, both a person's word rather than the game's: `ExtraSourceData`,
    which the wiki's hub pages fill, and the bot's own `custom_sources.toml`.
    The hub pages are not touched -- they keep their calls, and the old table
    goes on holding what it holds.

    The table is read rather than the pages: `{{Skilling/row}}` makes a call for
    every mining, fishing, choppin and catching node, so about a hundred rows
    are in no page's wikitext at all.
    """
    found: dict[str, list[written_source.Written]] = {}
    rows, at = [], 0
    while True:
        got = wiki._call({
            "action": "cargoquery", "format": "json", "tables": "ExtraSourceData",
            "fields": "Item,Source,Link,SpecialText,Category,EventRules",
            "limit": "500", "offset": str(at),
        })
        page = [one["title"] for one in got.get("cargoquery", [])]
        rows += page
        at += len(page)
        if len(page) < 500:
            break
    for row in written_source.from_table(rows):
        found.setdefault(row.item, []).append(row)
    named = {one["InternalName"]: name
             for name, rivals in items.items() for one in rivals}
    for row in written_source.from_override(named):
        found.setdefault(row.item, []).append(row)
    return found


def _argument_for(title: str, items: dict[str, list[dict[str, str]]]) -> str:
    """The internal name a page must pass, or '' where its title is enough.

    A shared title is settled by the Slab. Where it is not, the page has to say
    which item it is about; a replica is the shop item bought to cycle
    cosmetics, so the page is about the thing replicated.
    """
    rivals = items.get(title, [])
    if len(rivals) <= 1:
        return ""
    slab = [one for one in rivals if one["SlabOrder"] is not None]
    if len(slab) == 1:
        return ""
    real = [one for one in rivals if "Replica" not in one["InternalName"]]
    return (real or rivals)[0]["InternalName"]


def _titles(wiki: Wiki, given: Path | None) -> list[str]:
    """Which pages to consider: a file's list, or every page using an infobox."""
    if given is not None:
        return [line.strip() for line in given.read_text(encoding="utf-8").splitlines()
                if line.strip() and not line.startswith("#")]
    found: list[str] = []
    for template in ("Template:InfoItem", "Template:InfoCard", "Template:InfoStamp",
                     "Template:ItemInfobox"):
        keep = ""
        while True:
            ask = {"action": "query", "format": "json", "list": "embeddedin",
                   "eititle": template, "einamespace": "0", "eilimit": "500"}
            if keep:
                ask["eicontinue"] = keep
            got = wiki._call(ask)
            found += [one["title"] for one in got["query"]["embeddedin"]]
            keep = got.get("continue", {}).get("eicontinue", "")
            if not keep:
                break
    return sorted(set(found))


def _check(title: str, current: str | None, items: dict[str, list[dict[str, str]]],
           written: dict[str, list[written_source.Written]] | None = None, create: bool = False
           ) -> tuple[str | None, str]:
    """One page's new text, or None and why it is being left alone."""
    if current is None:
        if not create:
            return None, "not on the wiki -- pass --create to make it"
        if title not in items:
            return None, "no item is called this, so there is nothing to write"
        if not any(one["SlabOrder"] is not None for one in items[title]):
            return None, "not in the Slab -- the wiki does not give it a page"
        current = ""
    if upload.is_ours(current):
        return None, "carries the generated marker; it is not an article"
    arg = _argument_for(title, items)
    block = written_source.block((written or {}).get(title, []))
    built = item_page.build(current, arg, has_item=title in items, written=block)
    if built.text is None:
        return None, built.note
    # Compared without the trailing newline: the wiki strips it on save, so a
    # page that already says this reads one byte shorter than what is built,
    # and every run would rewrite every page to change nothing.
    if built.text.rstrip("\n") == current.rstrip("\n"):
        return None, "already says exactly this"
    lost = item_page.kept(current, built.text)
    if lost:
        return None, "WOULD LOSE " + "; ".join(lost)
    if item_page.build(built.text, arg, written=block).text != built.text:
        return None, "building it twice does not give the same page"
    return built.text, built.note


def run_wiki_item_migrate(args: argparse.Namespace) -> int:
    wiki = Wiki(api_for(args.api))
    try:
        items = _items(wiki)
        titles = _titles(wiki, args.pages)
        written = _written(wiki, items)
    except (WikiError, OSError) as error:
        return fail(error)
    if not titles:
        return fail("no pages to consider")

    print(f"{len(titles)} item articles; {len(items)} items the game defines; "
          f"{sum(len(one) for one in written.values())} hand-written sources "
          f"over {len(written)} items")
    writing: list[tuple[str, str, str]] = []
    left: dict[str, list[str]] = {}
    # Read in batches rather than one page at a time: 2,000 separate round trips
    # is minutes of nothing happening, and the wiki answers 50 at once.
    for at in range(0, len(titles), client.BATCH):
        batch = titles[at : at + client.BATCH]
        try:
            got = wiki.read_many(batch)
        except WikiError as error:
            for title in batch:
                left.setdefault(f"could not be read: {error}", []).append(title)
            continue
        for title in batch:
            current = got.get(title)
            wanted, why = _check(title, current, items, written, args.create)
            if wanted is None:
                left.setdefault(why, []).append(title)
                continue
            writing.append((title, current or "", wanted))
        print(f"\r  read {min(at + client.BATCH, len(titles))}/{len(titles)}",
              end="", flush=True)
    print("\n")

    for why, which in sorted(left.items(), key=lambda kv: -len(kv[1])):
        print(f"  {len(which):>5}  left alone: {why}")
        if why.startswith("WOULD LOSE") or "twice" in why or len(which) <= 6:
            for one in which[:6]:
                print(f"            {one}")
    print(f"\n  {len(writing):>5}  would be rewritten")

    if args.limit and len(writing) > args.limit:
        print(f"         of which this run writes {args.limit}; "
              f"pass --limit 0 for all of them")
        writing = writing[: args.limit]

    for title, current, wanted in writing:
        delta = len(wanted) - len(current)
        print(f"    {title}  {len(current):,} -> {len(wanted):,} "
              f"({'+' if delta >= 0 else ''}{delta:,})")
        if args.diff:
            for line in difflib.unified_diff(
                    current.splitlines(), wanted.splitlines(),
                    fromfile=f"{title} (on the wiki)", tofile=f"{title} (proposed)",
                    lineterm="", n=CONTEXT):
                print(f"      {line}")

    if not writing:
        print("\nnothing to do.")
        return 0
    if not args.upload:
        print()
        print("dry run -- nothing was sent. Pass --upload to make these edits.")
        return 0
    if not args.yes and not _confirmed(len(writing)):
        print("cancelled -- nothing was sent.")
        return 1

    try:
        username, password = upload.credentials(args.username, args.credentials)
    except upload.CredentialsProblem as error:
        return fail(error)
    if not username or not password:
        return fail(
            f"no wiki account: pass --username, set ${upload.USER_VAR} and "
            f"${upload.PASSWORD_VAR}, or put both in "
            f"{args.credentials or upload.credentials_home()}"
        )
    try:
        wiki.log_in(username, password)
    except WikiError as error:
        return fail(error)

    done = 0
    for title, _current, wanted in writing:
        # Read again, right before writing: the plan may be minutes old and the
        # page is somebody's. A page that changed under the run is left alone.
        try:
            now = wiki.read(title)
        except WikiError as error:
            print(f"  skipped {title}: could not re-read it ({error})")
            continue
        again, why = _check(title, now, items, written, args.create)
        if again is None:
            print(f"  skipped {title}: {why}")
            continue
        if again != wanted:
            print(f"  skipped {title}: it changed since the plan was made")
            continue
        try:
            wiki.edit(title, again, args.summary)
        except WikiError as error:
            print(f"  FAILED {title}: {error}")
            return fail(f"stopped after {done} edits")
        done += 1
        print(f"  edited {title}")
    print(f"\n{done} page(s) edited.")
    return 0


def _confirmed(count: int) -> bool:
    """Ask, having shown the plan, and take anything but yes for no."""
    print()
    print(f"This rewrites {count} article(s) that people wrote. Their notes and "
          f"anything the blocks do not draw are kept, no marker is written, and "
          f"the pages stay their editors'.")
    try:
        return input("Confirm [y/N] ").strip().lower() in ("y", "yes")
    except (EOFError, OSError, KeyboardInterrupt):
        print()
        print("no answer; pass --yes for a run with nobody watching it")
        return False
