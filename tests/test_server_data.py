"""The server's values as data: the bridge map, the sections, the repositories, the harness.

The kept ``firebase.js`` in ``archive-server/firebase/`` is the host's own code
from the 1.22 install, and the bridge map is checked against it. The one
``_TOURNAMENT`` document here is constructed -- see :mod:`test_server_fetch`.
"""

from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path
from typing import Any

import pytest
from test_server_fetch import TOURNAMENT_DOCUMENT, recorded

from idleonwikibot.core.extract.server_pass import SECTIONS, server_pass
from idleonwikibot.core.harness import run
from idleonwikibot.core.harness.bridge import Bridge, from_snapshot
from idleonwikibot.core.server import fetch, snapshot
from idleonwikibot.core.server.bridge import (
    HANDLERS,
    TOURNAMENT,
    VARS,
    Scope,
    Source,
    answered_by,
    dispatch_key,
    handler_names,
)
from idleonwikibot.core.server.firestore import decode_document
from idleonwikibot.paths import SERVER_ARCHIVE_ROOT
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.plumbing.server.tournament_level_up_repo import (
    TournamentLevelUpRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import (
    TournamentShopItemRepo,
)

KEPT = snapshot.firebase_path(SERVER_ARCHIVE_ROOT, recorded().firebase)


# -- the bridge map ------------------------------------------------------------


def test_the_dispatch_key_is_the_reversed_name_in_base64() -> None:
    assert dispatch_key("getShopData") == "YXRhRHBvaFN0ZWc"


def test_every_handler_the_kept_firebase_js_defines_is_classified() -> None:
    defined = handler_names(KEPT.read_text(encoding="utf-8"))
    assert len(defined) == 174
    assert set(defined) == set(HANDLERS)
    assert all(dispatch_key(name) == key for name, key in defined.items())


def test_the_fetch_reads_only_documents_that_game_wide_handlers_read() -> None:
    # A document a per-player handler reads is keyed by a player; reading it
    # would be reading somebody.
    for path in fetch.DOCUMENTS:
        readers = [one for one in HANDLERS.values() if one.location == path]
        assert readers and all(one.scope is Scope.GAME for one in readers), path


def test_a_snapshot_answers_game_wide_firestore_getters_and_nothing_per_player() -> None:
    answered = answered_by({VARS})
    assert {"getServerVarLoad", "getServerVarLoadList", "isElectron"} <= answered
    assert "getShopData" not in answered
    assert not any(
        HANDLERS[name].scope in (Scope.PLAYER, Scope.ACTION) for name in answered
    )
    assert all(
        HANDLERS[name].source in (Source.FIRESTORE, Source.CLIENT) for name in answered
    )


# -- sections and repositories -------------------------------------------------


def _with_tournament(
    tmp_path: Path, fields: dict[str, Any] | None = None
) -> snapshot.Snapshot:
    """The recorded snapshot, with the constructed tournament document read as well."""
    held = recorded()
    document = dict(TOURNAMENT_DOCUMENT)
    if fields is not None:
        document["fields"] = fields
    documents = {**held.documents, TOURNAMENT: snapshot.Reading(200, document)}
    snapshot.write(
        snapshot.Snapshot(held.taken, held.bundle, held.firebase, documents), tmp_path
    )
    return snapshot.load(tmp_path / held.name)


def _version(tmp_path: Path, root: Path, sha256: str) -> Version:
    sections = tmp_path / "sections" / "1.00"
    sections.mkdir(parents=True)
    companions = [[f"pet{n}", "", "0", "0", "0", "0", "0", "0"] for n in range(3)]
    (sections / "CompanionDB.json").write_text(json.dumps(companions), encoding="utf-8")
    server_pass(sha256, sections, 1, root)
    return Version("1.00", tmp_path / "sections")


def _only_recorded(tmp_path: Path) -> Path:
    """An archive holding the one recorded snapshot: the real archive gains a snapshot at every fetch."""
    root = tmp_path / "server-archive"
    snapshot.write(recorded(), root)
    return root


def test_the_pass_writes_each_document_read_and_nothing_refused(tmp_path: Path) -> None:
    held = recorded()
    out = tmp_path / "out"
    out.mkdir()
    results = server_pass(held.bundle, out, 1, _only_recorded(tmp_path))
    assert [(one.name, one.entries) for one in results] == [("_server_vars_history", 1), (SECTIONS[VARS], 78)]
    tmp_path = out
    written = json.loads(
        (tmp_path / f"{SECTIONS[VARS]}.json").read_text(encoding="utf-8")
    )
    assert written["taken"] == "2026-09-28T23:20:33Z"
    assert not (tmp_path / f"{SECTIONS[TOURNAMENT]}.json").exists()


def test_a_bundle_no_snapshot_was_taken_against_gets_no_section_of_its_own(tmp_path: Path) -> None:
    out = tmp_path / "out"
    out.mkdir()
    root = _only_recorded(tmp_path)
    # What every build gets is the readings so far; the build's own document needs a snapshot taken against it.
    assert [one.name for one in server_pass("cd" * 32, out, 1, root)] == ["_server_vars_history"]
    assert not (out / f"{SECTIONS[VARS]}.json").exists()
    assert server_pass("", tmp_path / "none", 1, root) == []


def test_every_reading_of_the_server_variables_is_kept(tmp_path: Path) -> None:
    held = recorded()
    later = snapshot.Snapshot(
        held.taken.replace(day=held.taken.day + 1), held.bundle, held.firebase, held.documents
    )
    root = _only_recorded(tmp_path)
    snapshot.write(later, root)
    out = tmp_path / "out"
    out.mkdir()
    server_pass(held.bundle, out, 1, root)
    readings = json.loads((out / "_server_vars_history.json").read_text(encoding="utf-8"))["readings"]
    assert [one["taken"] for one in readings] == ["2026-09-28T23:20:33Z", "2026-09-29T23:20:33Z"]
    assert len(readings[0]["fields"]) == 78 and readings[0]["bundle"] == held.bundle


def test_server_variables_are_a_repository_keyed_by_name(tmp_path: Path) -> None:
    version = _version(tmp_path, _only_recorded(tmp_path), recorded().bundle)
    found = ServerVarRepo.load(version)
    assert len(found.as_list) == 78
    assert found.by_key["A_MineHP"].value == 1.01
    assert found.by_key["GameVERSION"].value == 141
    assert found.by_key["GameVERSION"].taken == "2026-09-28T23:20:33Z"
    # `Test` is a real key on the server, not padding, and stays in the keyed view.
    assert found.get("Test") is not None
    assert len(found.by_key) == 78


def test_the_shop_rows_are_the_three_columns_zipped(tmp_path: Path) -> None:
    root = tmp_path / "server"
    held = _with_tournament(root)
    version = _version(tmp_path, root, held.bundle)
    rows = TournamentShopItemRepo.load(version).as_list
    assert [
        (one.companion, one.companion_id, one.base_price, one.price) for one in rows
    ] == [
        (1, "pet1", 100, 90),
        (2, "pet2", 200, 100),
    ]
    assert rows[0].shop_day == 3
    # No `LI` in the document: no level-ups, and the repository is empty
    # rather than inventing any.
    assert TournamentLevelUpRepo.load(version).as_list == []


def test_columns_of_different_lengths_give_no_shop_as_the_game_gives_none(
    tmp_path: Path,
) -> None:
    fields = dict(TOURNAMENT_DOCUMENT["fields"])
    fields["A"] = {"arrayValue": {"values": [{"integerValue": "90"}]}}
    root = tmp_path / "server"
    held = _with_tournament(root, fields)
    version = _version(tmp_path, root, held.bundle)
    assert TournamentShopItemRepo.load(version).as_list == []
    assert any("differ in length" in one for one in version.warnings)


def test_a_build_with_no_reading_has_no_server_repositories(tmp_path: Path) -> None:
    version = _version(tmp_path, SERVER_ARCHIVE_ROOT, "cd" * 32)
    assert not ServerVarRepo(version).sections_present()
    assert not TournamentShopItemRepo(version).sections_present()


# -- the harness ---------------------------------------------------------------

#: Loads the kept firebase.js on the harness's stubbed SDK, with no game, and
#: asks it what `N.js` would ask. The same stub and the same order as the runner.
PROBE = """
const fs = require("fs"), vm = require("vm");
const job = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const { build, HOST } = require(job.stub);
const bridge = build(job.bridge.documents);
const context = { firebase: bridge.firebase, btoa, console: { log() {}, warn() {}, error() {} },
  navigator: {}, document: {}, setTimeout, Promise, Object, Math, Date, JSON, Array, String, Number, parseInt };
context.window = context;
for (const name of HOST) context[name] = function () {};
vm.createContext(context);
vm.runInContext(fs.readFileSync(job.bridge.firebase, "utf8"), context);
const ask = context.React.createElement;
ask("init", []); ask("startServerVarLoad", []);
setImmediate(() => process.stdout.write(JSON.stringify({
  answers: job.calls.map(([name, args]) => ask(name, args)),
  reached: [...bridge.reached].sort(),
})));
"""


def _probe(
    bridge: Bridge, calls: list[tuple[str, list[Any]]], tmp_path: Path
) -> dict[str, Any]:
    try:
        node = run.node()
    except run.NoRuntime as problem:  # pragma: no cover -- depends on the machine
        pytest.skip(str(problem))
    stub = Path(run.__file__).resolve().parent / "firebase_stub.js"
    job = tmp_path / "job.json"
    job.write_text(
        json.dumps({"stub": str(stub), "bridge": bridge.as_job(), "calls": calls}),
        encoding="utf-8",
    )
    script = tmp_path / "probe.js"
    script.write_text(PROBE, encoding="utf-8")
    done = subprocess.run([node, str(script), str(job)], capture_output=True, check=True)  # noqa: S603
    answer: dict[str, Any] = json.loads(done.stdout)
    return answer


def test_the_bridge_answers_from_the_snapshot_through_the_hosts_own_code(
    tmp_path: Path,
) -> None:
    held = _with_tournament(tmp_path / "server")
    bridge = from_snapshot(held, SERVER_ARCHIVE_ROOT)
    found = _probe(
        bridge,
        [
            ("getShopData", []),
            ("getShopDay", []),
            ("getServerVarLoad", ["A_MineHP"]),
            ("getServerVarLoadString", ["nothing by this name"]),
            ("getMyStars", []),
        ],
        tmp_path,
    )
    shop, day, hp, missing, stars = found["answers"]
    assert shop == [[1, 100, 90], [2, 200, 100]]
    assert (day, hp, missing) == (3, 1.01, "")
    # Per-player, so never answered: firebase.js keeps its starting default,
    # and the harness counts a call that reads it as invented.
    assert stars == -1
    assert "getMyStars" not in bridge.answered
    assert "firestore:_TOURNAMENT/_TOURNAMENT" in found["reached"]
    assert not any(one.startswith("write:") for one in found["reached"])


@pytest.mark.slow
def test_a_rule_reading_a_server_variable_computes_with_the_snapshots_value() -> None:
    from idleonwikibot.core.extract.source import GameNotFound, load_bundle
    from idleonwikibot.core.harness.environment import Environment

    try:
        run.node()
        source = load_bundle().data
    except (run.NoRuntime, GameNotFound, OSError) as problem:  # pragma: no cover
        pytest.skip(str(problem))
    bridge = from_snapshot(recorded(), SERVER_ARCHIVE_ROOT)
    calls = [run.Call(f"t{t}", "Minehead", ("MaxHP_Opp", t, 0)) for t in (5, 12)]
    found = run.ask(source, Environment(), calls, warm_up=False, bridge=bridge).by_name()
    hp = decode_document(recorded().documents[VARS].document or {})["A_MineHP"]
    for t in (5, 12):
        answer = found[f"t{t}"]
        assert answer.usable and answer.bridge == ("getServerVarLoad",)
        # The rule's arithmetic, written out: the server variable is the base
        # of the last factor, from level 10 up.
        expected = (
            (5 + 2 * t + t * t)
            * 1.8**t
            * 1.85 ** math.floor(max(0, t - 4) / 3)
            * 4 ** math.floor(max(0, t - 5) / 7)
            * max(1, hp) ** max(0, t - 9)
        )
        assert answer.value == pytest.approx(expected, rel=1e-12)
    without = run.ask(source, Environment(), calls[:1], warm_up=False).answers[0]
    assert "createElement" in without.threw
