"""WX043 observed-prefix scans from A-test.md and B-test.md."""


def _scan_a(path):
    n = len(path)
    rows = []
    u = 0
    while u + 2 < n:
        d = max(path[i][2] for i in range(u, u + 3))
        g = min(path[i][3] for i in range(u, u + 3))
        if d > g:
            u += 1
            continue

        s = u
        t = s + 2
        m = t  # The third segment is a member even when it initiates an exit.
        e = q = None
        for j in range(t, n):
            a, b, _, _ = path[j]
            up = b > a and b > g
            down = b < a and b < d
            if up or down:
                if j + 1 == n:
                    break
                if (up and path[j + 1][2] > g) or (down and path[j + 1][3] < d):
                    e, q = j, j + 1
                    break
            m = j

        z = range(s, m + 1, 2)
        dd = min(path[i][2] for i in z)
        gg = max(path[i][3] for i in z)
        rows.append(dict(s=s, d=d, g=g, m=m, e=e, q=q, dd=dd, gg=gg))
        if q is None:
            break
        u = m + 2
    return rows


def _scan_b(path):
    n = len(path)
    rows = []
    s = 0
    while s + 2 < n:
        d = max(path[s][2], path[s + 1][2], path[s + 2][2])
        g = min(path[s][3], path[s + 1][3], path[s + 2][3])
        if d > g:
            s += 1
            continue

        m = s + 2
        dd = min(path[s][2], path[m][2])
        gg = max(path[s][3], path[m][3])
        j = s + 3
        while j < n and path[j][2] <= g and path[j][3] >= d:
            if (j - s) % 2 == 0:  # Admit the pair together.
                m = j
                dd = min(dd, path[j][2])
                gg = max(gg, path[j][3])
            j += 1

        e, q = (None, None) if j == n else (j - 1, j)
        rows.append(dict(s=s, d=d, g=g, m=m, e=e, q=q, dd=dd, gg=gg))
        if q is None:
            break
        s = m + 2
    return rows


def scan(path, candidate):
    """Return all formed records on this confirmed prefix."""
    if candidate == "A":
        return _scan_a(path)
    if candidate == "B":
        return _scan_b(path)
    raise ValueError("candidate must be 'A' or 'B'")
