"""WX043 — enumerate established objects on one confirmed prefix."""


def _scan_a(path):
    n = len(path)
    records = []
    r = 0
    while r + 2 < n:
        triples = (
            (i, max(x[2] for x in path[i:i + 3]), min(x[3] for x in path[i:i + 3]))
            for i in range(r, n - 2)
        )
        first = next((row for row in triples if row[1] <= row[2]), None)
        if first is None:
            break
        s, d, g = first
        t = s + 2

        def trial(i):
            a, b, _, _ = path[i]
            return (b > a and b > g) or (b < a and b < d)

        def confirmed(i):
            a, b, _, _ = path[i]
            _, _, low, high = path[i + 1]
            return trial(i) and (low > g if b > a else high < d)

        e = next((i for i in range(t, n - 1) if confirmed(i)), None)
        if e is None:
            q = None
            m = max(t, n - 2) if trial(n - 1) else n - 1
        else:
            q = e + 1
            m = max(t, e - 1)

        # Alternation makes every second member point in the initial direction.
        same = path[s:m + 1:2]
        records.append(dict(s=s, d=d, g=g, m=m, e=e, q=q,
                            dd=min(x[2] for x in same), gg=max(x[3] for x in same)))
        if q is None:
            break
        r = m + 2
    return records


def _scan_b(path):
    lows = [x[2] for x in path]
    highs = [x[3] for x in path]
    rising = [b > a for a, b, _, _ in path]
    n = len(path)
    records = []
    left = 0
    while True:
        s = next((i for i in range(left, n - 2)
                  if max(lows[i:i + 3]) <= min(highs[i:i + 3])), None)
        if s is None:
            break
        d = max(lows[s:s + 3])
        g = min(highs[s:s + 3])
        q = next((i for i in range(s + 3, n)
                  if lows[i] > g or highs[i] < d), None)
        e = None if q is None else q - 1
        stop = n if q is None else q
        z = [i for i in range(s, stop) if rising[i] == rising[s]]
        m = z[-1]
        records.append(dict(s=s, d=d, g=g, m=m, e=e, q=q,
                            dd=min(lows[i] for i in z), gg=max(highs[i] for i in z)))
        if q is None:
            break
        left = m + 2
    return records


def scan(path, candidate):
    """Return only the records already formed in path, in order of formation."""
    return {"A": _scan_a, "B": _scan_b}[candidate](path)
