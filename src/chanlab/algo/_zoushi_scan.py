"""Memo023 version-zero trend types built on memo022 centers.

Only the current level is handled; recursion to higher-level centers is out of
scope. The outer-range member set is an explicit, swappable policy because the
memo has not yet settled it.
"""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from dataclasses import dataclass
from enum import Enum

from chanlab.algo._zhongshu_scan import Center, Segment


class Members(str, Enum):
    """Which segments of a center make its outer range [DD, GG]."""

    WITH_TERMINAL = "with_terminal"  # X[s:e+1], memo022 member range
    BEFORE_TERMINAL = "before_terminal"  # X[s:e], default of this version
    INNER = "inner"  # X[s+1:e], start and terminal both excluded
    CORE = "core"  # [D, G] itself, no outer range


DEFAULT_MEMBERS = Members.BEFORE_TERMINAL


@dataclass(frozen=True, slots=True)
class Outer:
    """Outer range of one center under one member policy."""

    center: int
    first: int
    stop: int
    low: float
    high: float
    provisional: bool


@dataclass(frozen=True, slots=True)
class Relation:
    """Comparison of two adjacent centers' outer ranges."""

    left: int
    right: int
    kind: str  # "up" | "down" | "overlap"


@dataclass(frozen=True, slots=True)
class Zoushi:
    """One current-level trend type: consolidation, up or down."""

    kind: str  # "panzheng" | "up" | "down"
    centers: tuple[int, ...]
    first_segment: int
    stop_segment: int
    completed: bool


@dataclass(frozen=True, slots=True)
class ZoushiResult:
    """All trend types plus the evidence used to form them."""

    members: Members
    outers: tuple[Outer, ...]
    relations: tuple[Relation, ...]
    zoushi: tuple[Zoushi, ...]
    lead_in: tuple[int, int] | None


def outer_range(
    segments: Sequence[Segment], center: Center, index: int, members: Members
) -> Outer:
    """Return [DD, GG] from the chosen member segments of one center."""
    stop = center.terminal + 1 if center.terminal is not None else center.observed_stop
    open_center = center.terminal is None
    if members is Members.CORE:
        return Outer(index, center.start, stop, center.low, center.high, open_center)
    first = center.start + (1 if members is Members.INNER else 0)
    if members is not Members.WITH_TERMINAL and center.terminal is not None:
        stop = center.terminal
    chosen = segments[first:stop]
    # memo022 guarantees e >= s+2 and an open center has N >= s+3, so every
    # policy keeps at least one segment.
    assert chosen, "memo022 center with fewer member segments than expected"
    return Outer(
        index,
        first,
        stop,
        min(s.low for s in chosen),
        max(s.high for s in chosen),
        open_center,
    )


def relation(left: Outer, right: Outer) -> Relation:
    """Strict separation decides direction; any shared price is overlap."""
    if left.high < right.low:
        kind = "up"
    elif right.high < left.low:
        kind = "down"
    else:
        kind = "overlap"
    return Relation(left.center, right.center, kind)


def scan_zoushi(
    segments: Sequence[Segment],
    centers: Sequence[Center],
    members: Members = DEFAULT_MEMBERS,
) -> ZoushiResult:
    """Group memo022 centers left to right into version-zero trend types.

    A run of adjacent relations with one direction forms a trend; each center
    belongs to exactly one trend type, so a turning center stays with the
    earlier trend. A center whose next relation is overlap, or that cannot
    start a trend, is a one-center consolidation. A trend type is completed
    only when the next one starts on a closed center.
    """
    outers = tuple(outer_range(segments, z, i, members) for i, z in enumerate(centers))
    relations = tuple(relation(a, b) for a, b in itertools.pairwise(outers))
    groups: list[tuple[str, list[int]]] = []
    i = 0
    while i < len(centers):
        group = [i]
        kind = "panzheng"
        if i < len(relations) and relations[i].kind != "overlap":
            kind = relations[i].kind
            while i < len(relations) and relations[i].kind == kind:
                i += 1
                group.append(i)
        groups.append((kind, group))
        i += 1
    zoushi: list[Zoushi] = []
    for g, (kind, group) in enumerate(groups):
        first = centers[group[0]].start
        later = g + 1 < len(groups)
        stop = centers[groups[g + 1][1][0]].start if later else len(segments)
        # Completed only once the next trend type starts on a closed center,
        # whose outer range can no longer grow.
        done = g + 1 < len(groups) and centers[groups[g + 1][1][0]].closed
        zoushi.append(Zoushi(kind, tuple(group), first, stop, done))
    lead_in = (0, centers[0].start) if centers and centers[0].start > 0 else None
    return ZoushiResult(members, outers, relations, tuple(zoushi), lead_in)
