"""Memo023 version-zero trend types on memo022 centers."""

from __future__ import annotations

import random
from datetime import UTC, datetime, timedelta
from itertools import pairwise

import pytest

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
from chanlab.algo._zoushi_scan import Members, scan_zoushi
from experiments.zoushi023.reference import reference_zoushi

UP3 = [12, 10, 13, 11, 20, 16, 19, 17, 28, 24, 27, 25, 35, 31]


def legs(prices: list[float]) -> tuple[Segment, ...]:
    """Illustrative completed segments built from endpoint prices."""
    epoch = datetime(2024, 1, 1, tzinfo=UTC)
    return tuple(
        Segment(
            i,
            "fixture",
            i * 3,
            (i + 1) * 3,
            float(i),
            float(i + 1),
            epoch + timedelta(hours=i),
            epoch + timedelta(hours=i + 1),
            a,
            b,
            min(a, b),
            max(a, b),
            1 if b > a else -1,
            epoch + timedelta(hours=i + 3),
        )
        for i, (a, b) in enumerate(pairwise(prices))
    )


def run(prices: list[float], members: Members = Members.BEFORE_TERMINAL):
    items = legs(prices)
    return items, scan_zoushi(items, scan_zhongshus(items).centers, members)


def test_three_centers_with_separated_outer_ranges_are_one_up_trend() -> None:
    _, result = run(UP3)
    assert [(o.low, o.high) for o in result.outers] == [(10, 13), (16, 20), (24, 28)]
    assert [r.kind for r in result.relations] == ["up", "up"]
    (only,) = result.zoushi
    assert (only.kind, only.centers, only.completed) == ("up", (0, 1, 2), False)
    assert (only.first_segment, only.stop_segment) == (0, 13)


def test_down_trend_is_the_mirror_image() -> None:
    _, result = run([-p for p in UP3])
    assert [z.kind for z in result.zoushi] == ["down"]


def test_core_separated_but_outer_overlap_is_not_a_trend() -> None:
    prices = UP3[:5] + [12.5] + UP3[6:]
    _, result = run(prices)
    assert result.outers[1].low == 12.5
    assert [r.kind for r in result.relations] == ["overlap", "up"]
    assert [(z.kind, z.centers) for z in result.zoushi] == [
        ("panzheng", (0,)),
        ("up", (1, 2)),
    ]
    assert result.zoushi[0].completed and not result.zoushi[1].completed
    _, core = run(prices, Members.CORE)
    assert [r.kind for r in core.relations] == ["up", "up"]


def test_terminal_member_makes_adjacent_outer_ranges_touch() -> None:
    _, result = run(UP3, Members.WITH_TERMINAL)
    assert [r.kind for r in result.relations] == ["overlap", "overlap"]
    assert [z.kind for z in result.zoushi] == ["panzheng"] * 3


def test_single_center_is_open_consolidation_and_lead_in_is_reported() -> None:
    _, result = run([20, 30, 10, 13, 11, 20, 16])
    assert [(z.kind, z.completed) for z in result.zoushi] == [("panzheng", False)]
    assert result.lead_in == (0, 1)


def test_empty_input() -> None:
    result = scan_zoushi((), ())
    assert result.zoushi == () and result.lead_in is None


@pytest.mark.parametrize("seed", range(300))
def test_random_paths_match_reference_cover_and_stay_stable(seed: int) -> None:
    rng = random.Random(seed)
    prices = [100.0]
    for i in range(rng.randint(3, 40)):
        step = rng.choice([1, 2, 3, 5, 8, 13]) * (1 if i % 2 == 0 else -1)
        prices.append(prices[-1] + step)
    items = legs(prices)
    full = scan_zoushi(items, scan_zhongshus(items).centers)
    assert full.zoushi == reference_zoushi(items)
    covered = [i for z in full.zoushi for i in range(z.first_segment, z.stop_segment)]
    start = full.lead_in[1] if full.lead_in else 0
    assert covered == (list(range(start, len(items))) if full.zoushi else [])
    for z in full.zoushi:
        if z.kind == "panzheng":
            assert len(z.centers) == 1
        else:
            for a, b in pairwise(z.centers):
                assert full.relations[a].kind == z.kind and b == a + 1
    keys = {(z.kind, z.centers, z.first_segment, z.stop_segment) for z in full.zoushi}
    for n in range(len(items) + 1):
        part = scan_zoushi(items[:n], scan_zhongshus(items[:n]).centers)
        for z in part.zoushi:
            if z.completed:
                assert (z.kind, z.centers, z.first_segment, z.stop_segment) in keys


def test_equal_outer_edges_are_overlap() -> None:
    # Z0 outer [10,13]; Z1 dips to exactly 13 so 前.GG == 后.DD.
    prices = UP3[:5] + [13] + UP3[6:]
    _, result = run(prices)
    assert result.outers[0].high == result.outers[1].low == 13
    assert result.relations[0].kind == "overlap"


def test_all_policies_keep_member_segments() -> None:
    for members in Members:
        _, result = run(UP3, members)
        assert all(o.stop > o.first for o in result.outers)


@pytest.mark.parametrize("seed", range(200))
def test_memo022_closed_centers_are_stable_under_appending(seed: int) -> None:
    """Completed-trend stability relies on this property of the memo022 scan."""
    rng = random.Random(1000 + seed)
    prices = [100.0]
    for i in range(rng.randint(3, 40)):
        step = rng.uniform(0.5, 13) * (1 if i % 2 == 0 else -1)
        prices.append(prices[-1] + step)
    items = legs(prices)
    final = set(scan_zhongshus(items).centers)
    for n in range(len(items) + 1):
        for c in scan_zhongshus(items[:n]).centers:
            if c.closed:
                assert c in final
