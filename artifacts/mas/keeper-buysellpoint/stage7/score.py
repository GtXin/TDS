"""Keeper-side validation, gate checks and comparison. Never sends feedback to reviewers."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from papers import ACTIONS, AUTHORS, BASE, LABELS, PHASES, SIDES, check, dump, form, index, read_csv, sha, source, table, write_csv


def validate(fields, rows, expected, cols):
    check(fields == form(cols), "unexpected verdict header")
    answers = index(rows, "token")
    missing, extra = set(expected)-answers.keys(), answers.keys()-set(expected)
    check(not missing and not extra, f"missing tokens {sorted(missing)} unexpected tokens {sorted(extra)}")
    ordered = [answers[t] for t in expected]
    for row in ordered:
        for tag in cols:
            label, inherited = row[tag], row[tag+"_inherited"]
            reason = row[tag+"_reason"].strip()
            check(label in LABELS, f"{row['token']} {tag}: unknown verdict")
            check(inherited in ("0","1"), f"{row['token']} {tag}: inherited must be 0/1")
            if label != "outside" or inherited == "1":
                check(reason, f"{row['token']} {tag}: needs reason")
    return ordered


def stage_result(keys, ordered, cols):
    check([k["token"] for k in keys] == [r["token"] for r in ordered], "order mismatch")
    if tuple(cols) == ("V",):
        faults = {k["V"]: bool(r["V"] == k["V"]) for k, r in zip(keys, ordered) if k["V"] in ("silent","swallowed")}
        check(len(keys) == 10 and set(faults) == {"silent", "swallowed"}, "calibration coverage")
        return {"passed": all(faults.values()), "faults": faults, "reviewed": len(keys),
                "matched": sum(k["V"]==r["V"] for k,r in zip(keys,ordered))}, []
    misses = {t:0 for t in cols}
    wrong = 0
    real = []
    for k, r in zip(keys, ordered):
        if k["source"]:
            check(all(not k[t] for t in cols), "nonempty key on real row")
            real.append({"id": k["source"], **{name:value for name,value in r.items() if name!="token"}})
        else:
            mismatches = {t for t in cols if k[t] != r[t]}
            for t in mismatches:
                misses[t] += 1
            wrong += int(bool(mismatches))
    check(len(keys)==645 and len(real)==635, "control or source count")
    return {"passed":wrong<=1, "reviewed":len(real), "mismatch_rows":wrong, "mismatch_by_candidate":misses}, real


def grade(side, task, submission):
    root = BASE / "release"
    private = root / side / task
    cols = ("A","B") if task in PHASES else ("V",)
    _, keys = read_csv(private/"private.csv")
    expected = list(index(keys,"token"))
    header, payload = read_csv(submission)
    ranked = validate(header, payload, expected, cols)
    check([r["token"] for r in read_csv(private/"paper"/"text.csv")[1]] == expected, "packet differs from key")
    result, real = stage_result(keys,ranked,cols)
    out = BASE / "submissions" / side / task / sha(submission)
    out.mkdir(parents=True, exist_ok=True)
    table(out / "received.csv",ranked)
    details = {"side":side, "task":task, "sha256":sha(submission), **result}
    dump(out/"private-result.json", details)
    if real:
        table(out / "source.csv", real)
    return details


def assemble(side, ledger):
    root = BASE / "release" / side
    entries = {p.name for p in root.iterdir() if p.is_dir()}
    check(entries == set(ledger), "all calibration and main grades required")
    result = []
    for phase in PHASES:
        pages = sorted(p for p in entries if p.startswith(phase+"-page"))
        check(pages, "no calibration")
        for task in [*pages,phase]:
            key = ledger[task]
            check(len(key)==64 and all(c in "0123456789abcdef" for c in key),"invalid grade hash")
            path = BASE / "submissions" / side / task / key
            validated = json.loads((path/"private-result.json").read_text())
            check(validated["sha256"] == key and validated["side"]==side and validated["task"]==task, "grade identity")
            check(validated["passed"], "use the replacement reader protocol for a missed gate")
            if task==phase:
                result.extend(read_csv(path / "source.csv")[1])
    rows, _, _ = source()
    check([r["id"] for r in result] == [r["id"] for r in rows if r["voice"] in AUTHORS], "real coverage")
    return index(result,"id")


def compare():
    ledger = json.loads((BASE/"inputs"/"accepted.json").read_text())
    decisions = {s:assemble(s, ledger[s]) for s in SIDES}
    check(list(decisions["left"])==list(decisions["right"]), "unequal coverage")
    output = BASE/"compared"
    output.mkdir(exist_ok=True)
    counts = {}
    disputed = []
    inherited = []
    for s in SIDES:
        table(output/f"{s}.csv", list(decisions[s].values()))
        for t in ("A","B"):
            counts[f"{s}_{t}"] = dict(Counter(r[t] for r in decisions[s].values()))
    for k in decisions["left"]:
        for t in ("A","B"):
            row = {"id":k, "candidate":t}
            for s in SIDES:
                r=decisions[s][k]
                row.update({s:r[t],s+"_reason":r[t+"_reason"],s+"_inherited":r[t+"_inherited"]})
                if r[t+"_inherited"]=="1" and r[t] in ACTIONS:
                    inherited.append({"id":k,"candidate":t,"side":s,"verdict":r[t],"reason":r[t+"_reason"]})
            if row["left"]!=row["right"] or row["left_inherited"]!=row["right_inherited"]:
                row["reread"] = "1" if {row["left"],row["right"]} & ACTIONS else "0"
                disputed.append(row)
    write_csv(output/"differences.csv", ["id","candidate","left","left_reason","left_inherited","right","right_reason","right_inherited","reread"], disputed)
    write_csv(output/"inherited.csv", ["id","candidate","side","verdict","reason"], inherited)
    counts["verdict_differences"] = sum(x["left"] != x["right"] for x in disputed)
    counts["inherited_flag_differences"] = sum(x["left_inherited"] != x["right_inherited"] for x in disputed)
    counts["requested_rereads"] = sum(x["reread"]=="1" for x in disputed)
    dump(output/"counts.json", counts)
    return counts


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    commands = ap.add_subparsers(dest="mode",required=True)
    gr=commands.add_parser("grade")
    gr.add_argument("side",choices=SIDES)
    gr.add_argument("task",choices=[*PHASES,*(f"{p}-page{n}" for p in PHASES for n in (1,2))])
    gr.add_argument("submission",type=Path)
    commands.add_parser("compare")
    args=ap.parse_args()
    if args.mode=="grade":
        result=grade(args.side,args.task,args.submission)
        print(json.dumps({k:result[k] for k in ("side","task","sha256","passed")}, indent=2))
    else:
        print(json.dumps(compare(), indent=2))
