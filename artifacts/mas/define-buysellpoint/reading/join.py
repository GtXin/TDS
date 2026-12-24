"""Rebuild public.csv and the full union after the two independent reports close."""
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parent
D = R.parent
AUTHORS = {"body", "reply"}
EXTRA = ("L53:66-2", "L53:66-3")
FIELDS = ("role", "sense", "says", "case")
ROLE = {"定义": "definition", "例证": "example", "命题": "claim", "操作": "advice"}
READERS = ("one", "two")


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def read(file):
    with file.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(file, data):
    with file.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(data[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(data)
    assert data == read(file)


def index(data):
    by_id = {row["id"]: row for row in data}
    assert len(by_id) == len(data)
    return by_id


def publish():
    assert digest((D / "open.csv").read_bytes()) == "8fa63e5785d11766efd0c9b49e77d307c0510d2e1ff7937d609a918e1d63b128"
    assert digest((D / "voices.md").read_bytes()) == "b36e32e2aa849250fdb28f01ecc8bf7749ac3f04286d8b42a5de388b4e29d08e"
    rows = index(read(D / "open.csv"))
    text = "".join(rows[key]["text"] for key in EXTRA)
    # Digests of the quotation and its containing paragraph read from Sina on 2026-12-24.
    assert digest(text.encode()) == "04a4ecf54410487053ef4f72500558cfb7fa99b879499dec7dfb32590c169671"
    assert digest(("而且，" + text).encode()) == "552043a642b3ef3f92da2662bce47717ac5abb63f2b2861253b5f2ca2e44ae80"
    for key in EXTRA:
        assert rows[key]["voice"] == "editor"
        rows[key]["voice"] = "body"
    assert Counter(r["voice"] for r in rows.values()) == dict(body=500, reply=770, question=480, editor=164)
    write(D / "public.csv", list(rows.values()))
    return rows


def audit_cases(name, cards):
    lines = (R / name / "cases.md").read_text().splitlines()
    recorded = {}
    headings = {m[1] for l in lines if (m := re.match(r"^#{2,3}\s+([A-Z]\d+)\s+", l))}
    group = None
    for line in lines:
        prefix = r"^##\s+([A-Z]\d+)\s+" if name == "one" else r"^####\s+([A-Z]\d+)$"
        if m := re.match(prefix, line):
            group = m[1]
        if name == "one":
            if not line.startswith("关联卡"):
                continue
        else:
            if not group or not (m := re.match(r"^- (定义|例证|命题|操作)\s+", line)):
                continue
        for key in re.findall(r"L\d+:\d+-\d+", line):
            assert group and key not in recorded, (name, key, group)
            assert cards[key]["case"] == group, (name, key, group)
            if name == "two":
                assert cards[key]["role"] == ROLE[m[1]]
            recorded[key] = group
    assert recorded.keys() == cards.keys(), (name, recorded.keys() ^ cards.keys())
    assert set(recorded.values()) == headings, (name, headings ^ set(recorded.values()))
    print(name, len(cards), "cards,", len(headings), "case groups")


def audit_reader(name, initial, public):
    raw = read(R / name / "cards.csv")
    extra = read(R / name / "extra.csv")
    assert [c["id"] for c in extra] == list(EXTRA)
    cards = index(raw + extra)
    for key, c in cards.items():
        assert c["role"] in ROLE.values() and all(c[f].strip() for f in FIELDS)
        assert c["text"] == initial[key]["text"] == public[key]["text"]
        expected = public[key]["voice"] if key in EXTRA else initial[key]["voice"]
        assert c["voice"] == expected and expected in AUTHORS
    assert [c["id"] for c in raw] == [k for k in initial if k in cards and k not in EXTRA]
    audit_cases(name, cards)
    return cards


def main():
    public = publish()
    assert all((R / name / "report.md").is_file() for name in READERS)
    initial = index(read(D / "sentences.csv"))
    assert list(initial) == list(public)
    readers = {n: audit_reader(n, initial, public) for n in READERS}
    result = []
    for key, source in public.items():
        if not any(key in cards for cards in readers.values()):
            continue
        row = dict(source)
        row["scope"] = "card" if source["voice"] in AUTHORS else "context"
        for name, cards in readers.items():
            for field in FIELDS:
                row[f"{name}_{field}"] = cards.get(key, {}).get(field, "")
        result.append(row)
    joined = index(result)
    assert joined.keys() == set().union(*readers.values())
    for name, cards in readers.items():
        assert cards.keys() == {k for k, r in joined.items() if r[name + "_role"]}
        for key, c in cards.items():
            assert all(c[f] == joined[key][name + "_" + f] for f in FIELDS)
    write(R / "joined.csv", result)
    active = [x for x in result if x["scope"] == "card"]
    print(Counter(x["scope"] for x in result), "body/reply", Counter(x["voice"] for x in active))
    print("one, two, both, one only, two only, union, context, neither, role differences")
    for n in [*dict.fromkeys(r["lesson"] for r in public.values()), "all"]:
        scope = [x for x in active if n in (x["lesson"], "all")]
        one = {x["id"] for x in scope if x["one_role"]}
        two = {x["id"] for x in scope if x["two_role"]}
        outside = sum(x["scope"] == "context" and n in (x["lesson"], "all") for x in result)
        total = sum(x["voice"] in AUTHORS and n in (x["lesson"], "all") for x in public.values())
        diff = sum(joined[k]["one_role"] != joined[k]["two_role"] for k in one & two)
        print(n, len(one), len(two), len(one & two), len(one - two), len(two - one), len(scope), outside, total - len(scope), diff)
    print("roles", Counter((x["one_role"], x["two_role"]) for x in active))


if __name__ == "__main__":
    main()
