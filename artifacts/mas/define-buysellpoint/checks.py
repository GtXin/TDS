"""Read-only audit. Run from the TDS root with .venv/bin/python after the data trial."""

import csv
import gzip
import json
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from runpy import run_path

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
T = D / "trials"


def hashed(p):
    return sha256(p.read_bytes()).hexdigest()


def rows(name, folder=T):
    with (folder / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def obj(name, folder=T):
    return json.loads((folder / (name + ".json")).read_bytes())


def hashes():
    counts = []
    for name, root in [
        ("before-proposals", D),
        ("before-trials", D),
        ("programs", D),
        ("inputs/sources", ROOT),
        ("outputs", D),
    ]:
        lines = (D / (name + ".sha256")).read_text().splitlines()
        for line in lines:
            sha, path = line.split("  ", 1)
            assert hashed(root / path) == sha, path
        counts.append(len(lines))
    assert counts == [48, 9, 4, 21, 30], counts
    for path, sha in obj("ownership")["programs"].items():
        assert hashed(ROOT / path) == sha
    print(
        "Locked inputs, rule/test sources, project dependencies and data outputs",
        counts,
    )


def readings():
    public = rows("public.csv", D)
    assert len(public) == 1914 == len({t["id"] for t in public})
    assert Counter(t["voice"] for t in public) == {
        "body": 500,
        "reply": 770,
        "question": 480,
        "editor": 164,
    }
    authors = {t["id"]: t for t in public if t["voice"] in ("body", "reply")}
    assert {int(t["lesson"]) for t in public} == {
        14,
        17,
        18,
        20,
        21,
        42,
        45,
        53,
        61,
        101,
    }
    joined = rows("reading/joined.csv", D)
    cards = rows("cards.csv", D)
    all_ids = {t["id"] for t in joined if t["scope"] == "card"}
    assert len(joined) == 745 and len(all_ids) == len(cards) == 731
    assert all_ids == {t["id"] for t in cards}
    assert len(set(authors) - all_ids) == 539
    for t in cards:
        src = authors[t["id"]]
        assert (
            src["voice"] == t["voice"]
            and src["text"] == t["text"]
            and t["sense"]
            and t["says"]
        )
    meet = rows("case-trace.csv", D)
    assert len(meet) == 328
    assert {t["id"] for t in meet} == {
        t["id"]
        for t in joined
        if t["scope"] == "card"
        and {t["one_role"], t["two_role"]} & {"example", "definition"}
    }
    assert sum(bool(t["direct_citation_in"]) for t in meet) == 21
    for t in meet:
        assert t["one"] or t["two"]
        for key in ["ref_one", "ref_two"]:
            if ref := t[key]:
                src, sep, idx = ref.partition("#L")
                assert sep and 0 < int(idx) <= len((D / src).read_text().splitlines())
    print(
        "Author sentences, cards, case links, directly cited",
        len(authors),
        len(cards),
        len(meet),
        21,
    )


def cases():
    facts = rows("cases.csv", D)
    out = rows("outcomes.csv")
    assert len(out) == len(facts) == 80
    assert Counter(t["rank"] for t in out) == {
        "check": 53,
        "open": 22,
        "owner": 1,
        "probe": 3,
        "anchors": 1,
    }
    for src, r in zip(facts, out, strict=True):
        assert (src["id"], src["rank"], src["answer"], src["source"]) == (
            r["case"],
            r["rank"],
            r["comparison"],
            r["source"],
        )
    for name in "AB":
        assert [
            r["case"]
            for r in out
            if r["rank"] in {"check", "anchors", "owner"} and r["comparison"] != r[name]
        ] == ["H74a"]
        assert all(
            t[name] in t["comparison"].split("|") for t in out if t["rank"] == "open"
        )
        assert all(t[name] == "N" for t in out if t["rank"] == "probe")
    assert {t["case"] for t in out if t["A"] != t["B"]} == {
        "T17",
        "T18",
        "T27",
        "S09",
        "S10",
        "S19",
        "S21",
        "S23",
        "S26",
    }
    book = rows("book.csv")
    assert len(book) == 107 and sum(t["A"] != t["B"] for t in book) == 5
    effects = rows("effects.csv")
    assert len(effects) == 255
    keys = Counter()
    for row in effects:
        keys[row["candidate"], row["kind"], row["change"]] += int(
            row["inputs_affected"]
        )
    assert [k for k, v in keys.items() if not v] == [
        ("A", "3", "omit_exit_if_complete")
    ]
    print(
        "80 cases, 54/55 constrained, 9/22 open disagreements, 3 probes. 107 supplemental calls. 255 clause groups."
    )


def trials():
    counts = obj("verification")
    orig = obj("randomized", D / "inputs")
    raw = gzip.decompress((D / "inputs/randomized.jsonl.gz").read_bytes())
    assert sha256(raw).hexdigest() == orig["payload_sha256"]
    paths = [json.loads(s)[0] for s in raw.splitlines()]
    assert len(paths) == 10000 == len({str(x) for x in paths})
    assert sum(len(x) + 1 for x in paths) == 170429
    assert sum(n * (n - 1) * (n - 2) // 3 for n in map(len, paths)) == 19130298
    results = counts["synthetic"]
    assert results["between_candidates"] == {
        "answers": 71544,
        "chains_finished_differently": 6106,
        "conditional_1": 0,
        "conditional_2": 703,
    }
    for name, yes, wait in [("A", 93396, 49766), ("B", 47216, 24402)]:
        v = results["programs"][name]
        assert (
            v["snapshots"] == 170429
            and v["queries"] == 19130298
            and v["P"] == wait == v["pairs_of_witnesses"]
            and v["Y"] == yes
        )
        fixed = counts["fixed"]["programs"][name]
        assert fixed["snapshots"] == 282 and fixed["queries"] == 490658
        replay = counts["rolling"]["sum"][name]
        assert replay["snapshots"] == 40240 and replay["queries"] == 61815940
    p = obj("prices")
    assert (
        p["synthetic"]["counts"]["A_adjacent"],
        p["synthetic"]["counts"]["B_adjacent"],
    ) == (11267, 5986)
    events = p["rolling"]["observed"]
    assert len(events) == 68 and {tuple(v[6]) for v in events} == {
        (2803, 2735, 2735, 2803)
    }
    assert {v[2] for v in events} == set(range(6650, 6667))
    assert obj("rewrites")["total"] == p["rolling"]["direct"]["previous"] == 122
    assert p["rolling"]["direct"]["total"] == 141
    assert obj("shorter")["fact_grid"]["fills_checked_per_candidate"] == 864864
    print(
        "Random, fixed and raw query counts, exact half-step tests and direct replays match."
    )


def market():
    closing = obj("diagnostics")["combined"]
    assert closing["closed"] == 41 and closing["third_as_exit"] == 7
    assert obj("matched")["sum"] == {
        "full022": 41,
        "full043": 36,
        "visible": 35,
        "same_core": 27,
        "same_start": 20,
    }
    all5 = obj("ownership")["sum"]["all5"]
    assert (all5["owners"], all5["points"], all5["ambiguous"]) == (192, 42, 39)
    orig = obj("restart")["real"]
    assert [
        orig[k + "_" + kind]
        for k in "AB"
        for kind in ("common", "same_start", "gained", "lost")
    ] == [34, 1, 4, 0, 7, 1, 5, 10]
    events = rows("label-events.csv")
    final = rows("labels-final.csv")
    modes = obj("real", D / "inputs")
    results = obj("verification")["rolling"]["final"]
    actual = []
    for mode, parts in modes.items():
        ab = Counter((r["candidate"], r["side"]) for r in final if r["mode"] == mode)
        pending = [sum(v[-1] == "P" for v in results[mode][c]) for c in "AB"]
        assert pending[0] == pending[1]
        actual.append([len(parts), *(ab[c, b] for c in "AB" for b in "BS"), pending[0]])
    assert actual == [
        [53, 5, 2, 4, 0, 0],
        [57, 5, 2, 2, 0, 0],
        [79, 6, 3, 2, 3, 1],
        [89, 6, 5, 2, 4, 0],
    ], actual
    for c, appeared, losses, earlier in [("A", 39, 5, 21), ("B", 21, 4, 11)]:
        hist = Counter(v["event"] for v in events if v["candidate"] == c)
        assert (
            hist["new"] + hist["back"] == appeared
            and hist["back"] == 1
            and hist["lost"] == losses
        )
        focus = [v for v in final if v["candidate"] == c]
        assert len(focus) == appeared - losses
        assert sum(int(v["first_n"]) - 1 < int(v["ev"]) for v in focus) == earlier
    trace = obj("trace")
    for n, e in [
        (1811, None),
        (1812, 1811),
        (1813, 1812),
        (1814, 1812),
        (1815, 1814),
        (10060, 1814),
    ]:
        v = trace[str(n)]
        answers = [c[4] for c in v["closures"] if c[:3] == ["B", 1607, 2820]]
        assert answers == ([] if e is None else [e])
        assert len(v["segments"]) == (9 if n == 1811 else 53 if n == 10060 else 11)
    assert trace["1812"]["certificates"][9]["fx"][1] == 1809
    assert trace["1815"]["certificates"][9]["fx"][1] == 1813
    assert len(rows("rewrites.csv")) == len(rows("raw-changes.csv")) == 12
    print(
        "Four settings, owners, classifications, first readings and segment changes verified."
    )


def review():
    table = rows("text/checks/comparison.csv")
    public = {
        t["id"]: t for t in rows("public.csv", D) if t["voice"] in ("body", "reply")
    }
    assert len(table) == 2 * len(public) == 2540
    assert len(rows("text/checks/reread.csv")) == 76
    assert len(rows("text/checks/count-only.csv")) == 97
    assert len(rows("text/checks/pending.csv")) == 59
    assert len(rows("text/checks/split.csv")) == 8
    assert all(t["status"] == "通过" for t in rows("text/checks/gates.csv"))
    actions = {"conflicts", "swallowed", "silent"}
    for cand, common, initial, neutral in [("A", 27, 70, 49), ("B", 24, 69, 48)]:
        part = [t for t in table if t["candidate"] == cand]
        assert len(part) == len(set(public)) == 1270
        assert [t["id"] for t in part] == list(public)
        assert all(t["text"] == public[t["id"]]["text"] for t in part)
        assert sum(t["left_original"] != t["right_original"] for t in part) == initial
        for t in part:
            for side in ("left", "right"):
                for suffix in ("", "_inherited"):
                    assert t[side + "_current" + suffix] == (
                        t[
                            side + "_review_verdict"
                            if not suffix
                            else side + "_review_inherited"
                        ]
                        or t[side + "_original" + suffix]
                    )
        pairs = Counter((t["left_current"], t["right_current"]) for t in part)
        assert pairs["conflicts", "conflicts"] == common
        assert sum(v for k, v in pairs.items() if "silent" in k) == 0
        assert sum(v for k, v in pairs.items() if k[0] == "swallowed") == 1
        assert (
            sum(
                v
                for k, v in pairs.items()
                if k[1] == "conflicts" and k[0] != "conflicts"
            )
            == 3
        )
        assert sum(v for k, v in pairs.items() if actions.intersection(k)) == common + 4
        assert sum(v for k, v in pairs.items() if k[0] != k[1]) == neutral + 4
        assert {
            t["id"]
            for t in part
            if t["left_current"] != t["right_current"]
            and actions.intersection((t["left_current"], t["right_current"]))
        } == {"L17:535-2", "L20:66-7", "L20:66-8", "L53:30-1"}
    hand = obj("review/calls")
    assert len(hand) == 20 and hand["3a_None"][-1] == hand["4b_None"][-1] == "M"
    assert [hand[k][-1] for k in ("5t", "5a", "5b")] == ["P", "Y@13", "N"]
    bounds = obj("bounds")
    assert (
        bounds["real"]["core_changed_at_original_start"] == 3
        and bounds["real"]["selected"] == 43
    )
    assert bounds["real"]["A_full_diff"] == bounds["real"]["B_full_diff"] == 0
    assert bounds["illustration"]["changed"] == [[0, 4, 8, 4, 10]]
    print(
        "Recounted open reading verdicts, 20 conditional replay results and 43 core comparisons."
    )


def seal():
    key = "seal/checks/"
    original = rows(key + "source.csv")
    replies = rows(key + "replies.csv")
    judged = rows(key + "comparison.csv")
    assert len(original) == 307 and len(replies) == len(judged) == 198
    assert [r for r in original if r["voice"] == "reply"] == replies
    assert all(
        x["text"] == y["text"] and x["id"] == y["id"]
        for x, y in zip(replies, judged, strict=True)
    )
    assert len({s["text"] for s in replies}) == 170
    assert len({s["line"] for s in replies}) == 97
    assert (ROOT / "references/chan_theory/014.md").read_text().splitlines()[
        102
    ] == "回复："
    assert Counter((row["voice"], int(row["line"]) < 103) for row in original) == {
        ("reply", True): 30,
        ("editor", True): 2,
        ("reply", False): 168,
        ("editor", False): 5,
        ("question", False): 102,
    }
    assert Counter((r["left"], r["right"]) for r in judged) == {
        ("outside", "outside"): 179,
        ("fits", "outside"): 2,
        ("fits", "fits"): 16,
        ("follows", "follows"): 1,
    }
    assert all(
        t["left_inherited"] == t["right_inherited"] == "0"
        and t["left_reason"]
        and t["right_reason"]
        for t in judged
    )
    figures = rows(key + "figures.csv")
    assert len(figures) == 14 and all(
        hashed(ROOT / t["file"]) == t["sha256"] for t in figures
    )
    gates = rows(key + "gates.csv")
    assert len(gates) == 6 and all(t["status"] == "通过" for t in gates)
    with (D / "sources.tsv").open() as f:
        sources = list(csv.DictReader(f, delimiter="\t"))
    assert len(sources) == 10
    for t in sources:
        source = ROOT / t["source"]
        assert hashed(source) == t["sha256"] and len(
            source.read_text().splitlines()
        ) == int(t["lines"])
    with (D / "writing/research/sources.tsv").open() as f:
        research = list(csv.DictReader(f, delimiter="\t"))
    assert len(research) == 30
    for t in research:
        assert hashed(ROOT / t["相对仓库根目录的路径"]) == t["文件SHA256"]
    print(
        "Ten lesson files, 30 research sources, 198 author sentences (30 daily + 168 replies) and 14 image sources checked."
    )


def revision():
    """Independent inputs used to investigate review questions, never alter the scored fixtures."""
    staged = {r["id"]: r for r in rows("cases.csv", D)}
    s09 = staged["S09"]
    assert json.loads(s09["facts"])["phase"] is True
    trace = obj("trace")
    for impl in ["rule", "test"]:
        methods = run_path(str(T / "data" / f"from_{impl}.py"))
        ask = methods["conditional"]
        for name in "AB":
            for side, p, x in [
                ("B", 8, [[8, 15, 8, 15], [15, 9, 9, 15]]),
                ("S", 22, [[22, 15, 15, 22], [15, 21, 15, 21]]),
            ]:
                for extra in [{}, {"trend": "range", "div": "none"}]:
                    assert ask(
                        name, 2, side, p, x, {"phase": True, "change": side, **extra}
                    ) == ("Y", x[1][1])
            # In the worked variation the two independently supplied phase readings differ.
            f = json.loads(s09["facts"])
            f["phase"] = name == "A"
            assert ask(name, 2, "B", 8, json.loads(s09["x"]), f) == (
                ("Y", 17) if name == "A" else ("N", None)
            )
            for n in [1811, 1812, 1813, 1814, 1815, 10060]:
                x = [t[:4] for t in trace[str(n)]["segments"]]
                third = methods["third"](name, x)
                assert third[4, 8, "B"] == (("P", None) if n == 1811 else ("Y", 2820))
            # All gates except the number of segments hold in the four-segment near miss.
            x = json.loads(staged["H74d"]["x"])
            assert x[-1] == [10, 15, 10, 15]
            x[-1] = [10, 14, 10, 14]
            assert (0, 2, "S") not in methods["third"](name, x)
    print(
        "Both implementations verified independent turns, distinct phase readings, 2820 and the four-segment counterexample."
    )


def selected_prices():
    """Figure 2 omits two internal pen ends and the confirming pens on each side."""
    sys.path.insert(0, str(ROOT / "src"))
    try:
        from chanlab.algo.xianduan import recognize
    finally:
        sys.path.pop(0)
    prices = [20, 17, 19, 18.5, 19.5, 18, 20, 19, 21]
    for seq, plotted, extreme in [
        (prices, [20, 17, 19, 18], min),
        ([30 - v for v in prices], [10, 13, 11, 12], max),
    ]:
        assert [seq[i] for i in (0, 1, 2, 5)] == plotted
        assert seq[1] == extreme(seq[:6]) != seq[5]
        actual = recognize(seq, "weak")
        assert actual["confirmed"] == [(0, 5)]
        assert actual["witnesses"][0]["dep_endpoint"] == 8
        assert not recognize(plotted + seq[6:], "weak")["confirmed"]
    print("Figure 2: both weak segments need omitted pen ends in these examples.")


def handoff():
    """Every pending reviewer item has one home, even where it has two reasons."""
    page = (T / "referee.md").read_text()
    groups = {}
    for number, refs in re.findall(r"^\|(\d)　[^|]+\|([^|]+)\|", page, re.MULTILINE):
        for item in refs.split("、"):
            assert re.fullmatch("R[0-9]{3}(–[0-9]{3})?", item)
            limits = item[1:].split("–")
            for i in range(int(limits[0]), int(limits[-1]) + 1):
                tag = f"R{i:03}"
                assert tag not in groups
                groups[tag] = int(number)
    assert set(groups.values()) == set(range(1, 10))
    for key, size, coverage in [
        ("pending", 59, set(range(1, 10))),
        ("inherited-pending", 18, {1, 2, 3}),
        ("split", 8, {2, 3, 7}),
    ]:
        ids = {r["reread_id"] for r in rows(f"text/checks/{key}.csv")}
        assert len(ids) == size and {groups[k] for k in ids} == coverage
        if key == "pending":
            assert ids == groups.keys()
    cases = {r["case"]: r for r in rows("outcomes.csv")}
    refs = set(re.findall(r"\b(?:[TFS]\d{2}|H\d{2}[a-f]?)\b", page))
    assert refs <= cases.keys()
    different = {k for k, r in cases.items() if r["A"] != r["B"]}
    assert len(different) == 9 and different <= refs
    print(
        "Referee handoff: all 59 items once, 18 inherited, 8 split, 9 different answers."
    )


if __name__ == "__main__":
    assert __debug__
    hashes()
    readings()
    cases()
    trials()
    market()
    review()
    seal()
    revision()
    selected_prices()
    handoff()
