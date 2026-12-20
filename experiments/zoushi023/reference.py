"""Separately coded check of memo023 grouping (default members only).

It shares the memo022 scanner and the same left-to-right rule, so it checks the
outer-range and grouping code, not the rule itself.
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
from chanlab.algo._zoushi_scan import Zoushi


def _outer(
    segments: Sequence[Segment], s: int, e: int | None, n: int
) -> tuple[float, float]:
    stop = e if e is not None else n
    part = [(x.low, x.high) for x in segments[s:stop]]
    return min(p[0] for p in part), max(p[1] for p in part)


def reference_zoushi(segments: Sequence[Segment]) -> tuple[Zoushi, ...]:
    """Recompute version-zero grouping (default members) without the scanner."""
    centers = scan_zhongshus(segments).centers
    rng = [_outer(segments, c.start, c.terminal, len(segments)) for c in centers]
    signs = []
    for (l1, h1), (l2, h2) in itertools.pairwise(rng):
        signs.append("up" if h1 < l2 else "down" if h2 < l1 else "overlap")
    owner = [-1] * len(centers)
    kinds: list[str] = []
    for i in range(len(centers)):
        if owner[i] >= 0:
            continue
        kinds.append("panzheng")
        owner[i] = len(kinds) - 1
        if i < len(signs) and signs[i] != "overlap":
            kinds[-1] = signs[i]
            j = i
            while j < len(signs) and signs[j] == kinds[-1]:
                owner[j + 1] = owner[i]
                j += 1
    out = []
    for g, kind in enumerate(kinds):
        members = tuple(i for i, o in enumerate(owner) if o == g)
        first = centers[members[0]].start
        nxt = [centers[i] for i, o in enumerate(owner) if o == g + 1]
        stop = nxt[0].start if nxt else len(segments)
        out.append(Zoushi(kind, members, first, stop, bool(nxt) and nxt[0].closed))
    return tuple(out)
