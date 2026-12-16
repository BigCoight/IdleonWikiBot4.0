"""How often one launched Arcade ball wins each reward, from the ball's motion.

**A port of the screen's code, not a rule run.** The ball is a frame-by-frame simulation (each frame's
timer, the kick at each row, the walk down the rows to an edge), which the rule environment cannot run:
its numbers (tick, turn chance, row timings, edges, the jackpot's gates) come from the ``arcade_ball`` fact,
and the steps here retype the algorithm. ``tests/test_wiki_account_upgrades.py`` checks it against what
the game shows: the panel's own chances, which the odds of rewards drawn in one bucket keep between them.
"""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_ball import ARCADE_BALL, ArcadeBallRecord
from idleonwikibot.models.world_2.arcade.arcade_odds import ArcadeOdds
from idleonwikibot.models.world_2.arcade.arcade_odds_total import ArcadeOddsTotal
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.grouped import Grouped, GroupedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_buckets import ArcadeBucketRepo


def frames(timer: float, tick: float) -> int:
    """How many frames a timer lasts: the frames until it reaches 0, counting
    down by ``tick`` in doubles, as the screen does."""
    count = 0
    while True:
        count += 1
        timer -= tick
        if timer <= 0:
            return count


def landing(ball: ArcadeBallRecord, x: float, rows: int) -> dict[int | None, float]:
    """Where a ball at ``x`` lands after ``rows`` more rows: bucket number, or
    None past the last edge, each with its chance. Every path is walked."""
    tick, turn, timing = ball.tick, ball.turn, ball.rows
    step, chance, wall = turn.step, turn.chance, turn.wall
    row, last = frames(timing.time, tick), frames(timing.last_time, tick)
    edges = [(edge.below, int(edge.bucket[1:])) for edge in ball.edges]
    found: dict[int | None, float] = {}

    def walk(at: float, left: int, odds: float) -> None:
        if left == 0:
            bucket = next((number for below, number in edges if below > at), None)
            found[bucket] = found.get(bucket, 0.0) + odds
            return
        moved = step * (row if left > 1 else last)
        if wall > at:
            walk(at + moved, left - 1, odds)
            return
        walk(at + moved, left - 1, odds * chance)
        walk(at - moved, left - 1, odds * (1 - chance))

    walk(x, rows, 1.0)
    return found


def row_count(first: str, last: str) -> int:
    """The rows from ``first`` to ``last`` (``1a`` to ``1j``: 10)."""
    return ord(last[-1]) - ord(first[-1]) + 1


def launched(ball: ArcadeBallRecord) -> dict[int | None, float]:
    """Where a launched ball lands: each kick at its odds, then every row."""
    found: dict[int | None, float] = {}
    left = 1.0
    rows = row_count(ball.rows.first, ball.rows.last)
    for kick in ball.kicks:
        odds = left / kick.odds if kick.odds else left
        left -= odds
        x = ball.launch.x + kick.speed * frames(kick.time, ball.tick)
        for bucket, chance in landing(ball, x, rows).items():
            found[bucket] = found.get(bucket, 0.0) + chance * odds
    return found


def dropped(ball: ArcadeBallRecord, gate: int) -> dict[int | None, float]:
    """Where a ball dropped at a gate lands: still while its timer runs, then
    from its own row on."""
    drop = ball.drop
    return landing(ball, drop.x + drop.gap * gate, row_count(drop.row, ball.rows.last))


def solve(matrix: list[list[float]], start: list[float]) -> list[float]:
    """``n`` with ``n = start + n M``: the balls landing in each bucket per launch."""
    size = len(start)
    # (I - M)^T n^T = start^T, by Gauss-Jordan elimination.
    rows = [[(1.0 if i == j else 0.0) - matrix[j][i] for j in range(size)] + [start[i]] for i in range(size)]
    for col in range(size):
        sizes = [abs(row[col]) for row in rows]
        pivot = max(range(col, size), key=sizes.__getitem__)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [value / rows[col][col] for value in rows[col]]
        for r in range(size):
            if r != col and rows[r][col]:
                factor = rows[r][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col], strict=True)]
    return [rows[i][size] for i in range(size)]


class ArcadeOddsRepo(Repository[ArcadeOdds]):
    """One row per reward (per item, for a one-of reward), keyed ``id`` or ``id:item``.

    **Counted per ball launched.** A launched ball lands by the screen's own
    motion (`arcade_ball`); a bucket's portal drops a ball at its gate and the
    jackpot drops its run at two gates, and every ball is counted where it
    lands, solved as one linear system over the buckets. A portal is a ball,
    so it has no row of its own.
    """
    place = Place("Arcade", plumbing=True)

    buckets: ArcadeBucketRepo

    def build(self) -> None:
        ball = self.fact(ARCADE_BALL)
        if ball is None:
            return
        buckets = self.buckets.as_list
        size = max(int(bucket.tier) for bucket in buckets) + 1
        gates = [dropped(ball, gate) for gate in range(size)]
        spawn = [[0.0] * size for _ in range(size)]
        for bucket in buckets:
            for one in bucket.rewards:
                portal = one.grant.portal if one.grant is not None else None
                if portal:
                    for landed, chance in gates[int(portal[1:])].items():
                        if landed is not None:
                            spawn[int(bucket.tier)][landed] += float(one.chance) * chance
        jackpot = ball.jackpot
        # The jackpot is the last bucket: the highest the ball can land in.
        last = max(int(edge.bucket[1:]) for edge in ball.edges)
        for gate, share in ((jackpot.gate, 1 - jackpot.other_gate_chance),
                            (jackpot.other_gate, jackpot.other_gate_chance)):
            for landed, chance in gates[gate].items():
                if landed is not None:
                    spawn[last][landed] += jackpot.balls * share * chance
        first = launched(ball)
        balls = solve(spawn, [first.get(landed, 0.0) for landed in range(size)])
        totals: dict[tuple[str, str | None], float] = {}
        for bucket in buckets:
            for one in bucket.rewards:
                for item, share in one.given():
                    named = (str(one.reward), item)
                    totals[named] = totals.get(named, 0.0) + balls[int(bucket.tier)] * float(one.chance) * share
        for (reward, item), per_launch in totals.items():
            self.add(f"{reward}:{item}" if item else reward, ArcadeOdds(reward=reward, item=item, per_launch=per_launch))


class ArcadeOddsTotalRepo(GroupedRepo[ArcadeOddsTotal]):
    """Each reward's expected count per ball launched (`ArcadeOddsRepo`), totalled over its items; a reward that
    hands out one of several keeps each item's own."""

    place = Place("Arcade", plumbing=True)
    grouped = Grouped(ArcadeOddsRepo, by="reward", into="odds")
