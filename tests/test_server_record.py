"""``server record``: one line per shop day, from a fake server, with no token in any output."""

from __future__ import annotations

import copy
import json
import re
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest
from test_server_fetch import TOURNAMENT_DOCUMENT

from idleonwikibot.core.cli import main
from idleonwikibot.core.extract.server_pass import HISTORY_SECTION, server_pass
from idleonwikibot.core.server import auth, leaderboards, record
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.server.leaderboard_history_repo import (
    LeaderboardHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import (
    TournamentShopHistoryRepo,
)

TOKEN = "refresh-secret-value"
WORKFLOW = (
    Path(__file__).parent.parent / ".github" / "workflows" / "tournament-record.yml"
)


def _document(day: int, price: int = 90) -> dict[str, Any]:
    document = copy.deepcopy(TOURNAMENT_DOCUMENT)
    document["fields"]["S"] = {"integerValue": str(day)}
    document["fields"]["A"]["arrayValue"]["values"][0] = {"integerValue": str(price)}
    return document


VARS_DOCUMENT = {
    "fields": {
        "tgt_season": {"stringValue": "5"},
        "tgt_EoS": {"integerValue": "1792353600"},
        "tgt_req": {"arrayValue": {"values": [{"integerValue": "0"}, {"integerValue": "150"}]}},
        "GemD1_LvMAX": {"integerValue": "42"},
    }
}


class Fake:
    """Answers the token exchange, the tournament document, the server
    variables (or refuses them) and any leaderboards; keeps every request."""

    def __init__(
        self,
        document: dict[str, Any],
        refuse: bool = False,
        boards: dict[str, dict[str, Any]] | None = None,
        variables: dict[str, Any] | None = VARS_DOCUMENT,
    ) -> None:
        self.document = document
        self.boards = boards or {}
        self.refuse = refuse
        self.variables = variables
        self.requests: list[urllib.request.Request] = []

    def __call__(self, request: urllib.request.Request) -> tuple[int, bytes]:
        self.requests.append(request)
        if "securetoken" in request.full_url:
            if self.refuse:
                return 400, json.dumps({"error": {"message": "TOKEN_EXPIRED"}}).encode()
            return 200, json.dumps({"id_token": "id", "refresh_token": TOKEN}).encode()
        assert request.get_method() == "GET"
        if "_vars" in request.full_url:
            if self.variables is None:
                return 403, json.dumps({"error": {"status": "PERMISSION_DENIED"}}).encode()
            return 200, json.dumps(self.variables).encode()
        for path, board in self.boards.items():
            if f"/{path}?" in request.full_url:
                return 200, json.dumps(board).encode()
        return 200, json.dumps(self.document).encode()


def _credentials(tmp_path: Path) -> auth.Credentials:
    return auth.Credentials(tmp_path / "c.toml", refresh_token=TOKEN)


def _now(hour: int = 6) -> Any:
    return lambda: datetime(2026, 10, 14, hour, 11, 46, tzinfo=UTC)


def test_a_day_is_appended_once_and_a_new_day_adds_a_line(tmp_path: Path) -> None:
    path = tmp_path / record.HISTORY
    credentials = _credentials(tmp_path)
    first = record.run(credentials, path, Fake(_document(3)), _now())
    again = record.run(credentials, path, Fake(_document(3)), _now(12))
    later = record.run(credentials, path, Fake(_document(4)), _now(18))
    assert (first.added, again.added, later.added) == (True, False, True)
    lines = record.read_lines(path)
    assert [one["day"] for one in lines] == [3, 4]
    assert lines[0] == {
        "day": 3,
        "at": "2026-10-14T06:11:46Z",
        "upd": "2026-09-29T00:00:00Z",
        "shop": [[1, 100, 90], [2, 200, 100]],
        "lvl": [],
        "t": 5,
        "season": "5",
        "eos": 1792353600,
        "req": [0, 150],
    }
    assert len(path.read_text(encoding="utf-8").splitlines()) == 2


def test_the_raids_are_kept_as_the_server_packs_them(tmp_path: Path) -> None:
    document = _document(3)
    document["fields"]["RD"] = {"integerValue": "114"}
    document["fields"]["RR"] = {"arrayValue": {"values": [{"stringValue": "170,20"}, {"stringValue": "170,15;172,30"}]}}
    document["fields"]["RL"] = {"arrayValue": {"values": [{"stringValue": "170,0;170,0"}, {"stringValue": "170,0;171,1"}]}}
    path = tmp_path / record.HISTORY
    record.run(_credentials(tmp_path), path, Fake(document), _now())
    line = record.read_lines(path)[0]
    assert line["rd"] == 114
    assert line["rr"] == ["170,20", "170,15;172,30"]
    assert line["rl"] == ["170,0;170,0", "170,0;171,1"]


def test_refused_server_variables_leave_the_season_out_but_keep_the_day(tmp_path: Path) -> None:
    path = tmp_path / record.HISTORY
    assert record.run(_credentials(tmp_path), path, Fake(_document(3), variables=None), _now()).added
    line = record.read_lines(path)[0]
    assert "season" not in line and line["shop"]


def test_a_missed_day_is_absent(tmp_path: Path) -> None:
    path = tmp_path / record.HISTORY
    for day in (3, 5):
        record.run(_credentials(tmp_path), path, Fake(_document(day)), _now())
    assert [one["day"] for one in record.read_lines(path)] == [3, 5]


def test_a_refused_sign_in_writes_nothing_and_names_no_token(tmp_path: Path) -> None:
    path = tmp_path / record.HISTORY
    with pytest.raises(auth.SignInRefused) as refused:
        record.run(_credentials(tmp_path), path, Fake(_document(3), refuse=True), _now())
    assert TOKEN not in str(refused.value)
    assert not path.exists()


def test_the_command_reports_the_day_and_a_refusal_without_the_token(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    secret = tmp_path / "c.toml"
    secret.write_text(f'refresh_token = "{TOKEN}"\n', encoding="utf-8")
    monkeypatch.setattr(auth, "read_credentials", lambda path: _credentials(tmp_path))
    arguments = ["server", "record", "--credentials", str(secret)]
    arguments += ["--server-archive", str(tmp_path)]

    monkeypatch.setattr(record, "run", lambda *a, **k: record.Recorded(3, True))
    assert main(arguments) == 0
    assert "shop day 3: added" in capsys.readouterr().out

    def refuse(*_: Any, **__: Any) -> record.Recorded:
        raise auth.SignInRefused("TOKEN_EXPIRED")

    monkeypatch.setattr(record, "run", refuse)
    assert main(arguments) != 0
    shown = capsys.readouterr()
    assert "TOKEN_EXPIRED" in shown.err
    assert TOKEN not in shown.out + shown.err


def test_a_document_whose_columns_disagree_is_refused() -> None:
    document = _document(3)
    document["fields"]["A"]["arrayValue"]["values"].pop()
    with pytest.raises(record.RecordRefused):
        record.line_for(document, _now()())


# -- the leaderboards ---------------------------------------------------------


def _str(text: str) -> dict[str, Any]:
    return {"stringValue": text}


def _board(*entries: str) -> dict[str, Any]:
    return {"fields": {"d": {"arrayValue": {"values": [_str(one) for one in entries]}}}}


def _boards_document(day: int = 7, raid_day: int = 9) -> dict[str, Any]:
    document = _document(3)
    document["fields"]["T"] = {"integerValue": str(day)}
    document["fields"]["RD"] = {"integerValue": str(raid_day)}
    document["fields"]["RC"] = {"booleanValue": False}
    return document


def _tournament_board(first: int = 900) -> dict[str, Any]:
    return _board(f"Ann,{first},13,37", "Bob,800", "Cy,700", "Di,600")


def _raid_board() -> dict[str, Any]:
    return _board("Eve:4,12742:a;b;c", "Fay:3,900:d;e", "Gil:3,800:f")


def _read(path: Path) -> list[dict[str, Any]]:
    return record.read_lines(path.with_name(leaderboards.HISTORY))


def test_six_boards_are_read_and_a_changed_top_three_appends(tmp_path: Path) -> None:
    path = tmp_path / record.HISTORY
    boards = {f"_T_LEAD/T{n}": _tournament_board() for n in range(3)}
    boards |= {f"_RD_LEAD/R{n}": _raid_board() for n in range(3)}
    first = record.run(
        _credentials(tmp_path), path, Fake(_boards_document(), boards=boards), _now()
    )
    assert first.boards == ("T0", "T1", "T2", "R0", "R1", "R2")
    lines = _read(path)
    assert lines[0] == {
        "board": "T0",
        "day": 7,
        "at": "2026-10-14T06:11:46Z",
        "top": [
            ["Ann", 900, [1, 2]],
            ["Bob", 800, []],
            ["Cy", 700, []],
        ],
    }
    assert lines[3]["day"] == 9
    assert lines[3]["top"][0] == ["Eve", 4, [3, 4, 5], 12742]
    assert leaderboards.read_pets(path.with_name(leaderboards.PETS)) == {
        "1": "13",
        "2": "37",
        "3": "a",
        "4": "b",
        "5": "c",
        "6": "d",
        "7": "e",
        "8": "f",
    }

    boards["_T_LEAD/T1"] = _tournament_board(first=950)
    later = record.run(
        _credentials(tmp_path), path, Fake(_boards_document(), boards=boards), _now(12)
    )
    assert later.boards == ("T1",)
    assert len(_read(path)) == 7


def test_an_unchanged_top_three_adds_nothing_even_on_a_new_day(tmp_path: Path) -> None:
    path = tmp_path / record.HISTORY
    boards = {"_T_LEAD/T0": _tournament_board()}
    record.run(
        _credentials(tmp_path), path, Fake(_boards_document(7), boards=boards), _now()
    )
    again = record.run(
        _credentials(tmp_path), path, Fake(_boards_document(8), boards=boards), _now(12)
    )
    assert again.boards == ()
    assert len(_read(path)) == 1


def test_an_unreadable_or_closed_board_is_skipped(tmp_path: Path) -> None:
    path = tmp_path / record.HISTORY
    broken = _board("Ann")
    boards = {"_T_LEAD/T0": broken, "_T_LEAD/T1": _board(), "_RD_LEAD/R0": _raid_board()}
    closed = _boards_document()
    closed["fields"]["RC"] = {"booleanValue": True}
    taken = record.run(_credentials(tmp_path), path, Fake(closed, boards=boards), _now())
    assert taken.boards == ()
    assert not path.with_name(leaderboards.HISTORY).exists()


def test_a_day_with_two_lines_keeps_the_last_in_the_repository(tmp_path: Path) -> None:
    path = tmp_path / "server" / record.HISTORY
    boards = {"_T_LEAD/T0": _tournament_board()}
    record.run(
        _credentials(tmp_path), path, Fake(_boards_document(), boards=boards), _now()
    )
    boards = {"_T_LEAD/T0": _tournament_board(first=1000)}
    record.run(
        _credentials(tmp_path), path, Fake(_boards_document(), boards=boards), _now(12)
    )
    sections = tmp_path / "sections" / "1.00"
    sections.mkdir(parents=True)
    (sections / "CompanionDB.json").write_text("[]", encoding="utf-8")
    server_pass("ab" * 32, sections, 1, path.parent)
    found = LeaderboardHistoryRepo.load(Version("1.00", tmp_path / "sections"))
    assert sorted(found.by_key) == ["T0:7:1", "T0:7:2", "T0:7:3"]
    first = found.by_key["T0:7:1"]
    assert (first.name, first.score, first.kind, first.index) == (
        "Ann",
        1000,
        "tournament",
        0,
    )
    assert first.pets == ["13", "37"]
    assert first.pet_power is None


# -- the repository -----------------------------------------------------------


def test_the_repository_has_one_row_per_day_per_companion(tmp_path: Path) -> None:
    path = tmp_path / "server" / record.HISTORY
    record.run(_credentials(tmp_path), path, Fake(_document(3, 90)), _now())
    record.run(_credentials(tmp_path), path, Fake(_document(4, 100)), _now(18))
    sections = tmp_path / "sections" / "1.00"
    sections.mkdir(parents=True)
    companions = [[f"pet{n}", "", "0", "0", "0", "0", "0", "0"] for n in range(3)]
    (sections / "CompanionDB.json").write_text(json.dumps(companions), encoding="utf-8")
    results = server_pass("ab" * 32, sections, 1, path.parent)
    assert [one.name for one in results] == [HISTORY_SECTION]
    found = TournamentShopHistoryRepo.load(Version("1.00", tmp_path / "sections"))
    assert sorted(found.by_key) == ["3:pet1", "3:pet2", "4:pet1", "4:pet2"]
    assert found.by_key["3:pet1"].discounted is True
    assert found.by_key["4:pet1"].discounted is False
    assert found.by_key["3:pet1"].base_price == 100
    assert found.by_key["3:pet1"].price == 90
    assert found.by_key["3:pet1"].updated == "2026-09-29T00:00:00Z"


# -- the workflow --------------------------------------------------------------


def _workflow_body() -> str:
    text = WORKFLOW.read_text(encoding="utf-8")
    return "\n".join(
        line for line in text.splitlines() if not line.lstrip().startswith("#")
    )


def test_the_workflow_runs_only_on_schedule_and_by_hand_with_least_permissions() -> None:
    body = _workflow_body()
    triggers = re.search(r"^on:\n((?:[ ]+.*\n?)+)", body, re.MULTILINE)
    assert triggers is not None
    names = set(re.findall(r"^  ([a-z_]+):", triggers.group(1), re.MULTILINE))
    assert names == {"schedule", "workflow_dispatch"}
    assert "pull_request" not in body
    assert re.search(r"^permissions:\n  contents: write\n(?!  )", body, re.MULTILINE)


def test_the_workflow_reads_the_secret_once_into_an_env_and_never_prints_it() -> None:
    body = _workflow_body()
    assert body.count("secrets.") == 1
    assert "secrets.IDLEON_REFRESH_TOKEN" in body
    assert 'echo "$IDLEON_REFRESH_TOKEN' not in body
    assert "$RUNNER_TEMP/idleon-server-credentials.toml" in body


def test_the_workflow_commits_the_leaderboard_history_too() -> None:
    body = _workflow_body()
    assert (
        "git add archive-server/tournament-history.jsonl archive-server/leaderboard-history.jsonl archive-server/leaderboard-pets.json"
        in body
    )
