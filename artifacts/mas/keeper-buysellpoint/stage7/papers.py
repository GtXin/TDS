"""Keeper-side staging for WX041. Nothing here distributes a packet or reads a proposal."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import secrets
from tempfile import TemporaryDirectory
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
SRC = BASE.parents[1] / "define-buysellpoint"
SIDES = ("left", "right")
PHASES = ("first", "second")
AUTHORS = {"body", "reply"}
LABELS = {"swallowed", "outside", "conflicts", "silent", "follows", "fits"}
CHECKS = {"conflicts", "follows", "outside"}
ACTIONS = {"swallowed", "conflicts", "silent"}
RAW_ID = re.compile(r"L\d+:\d+(?:-\d+)?")
PUBLIC_HASH = "8f792598b80e4fef974fbd28e06d8c047c6dad35bd750bf0739f3f315d693503"
CLAIM_HASH = "0573f74d820b54e6ddda409ddeb43f6fe8f84d0f74385d8c5fd936a16454b436"
PROCEDURE = (
    "# 逐句核读\n\n"
    "只读本次提供的材料，独立完成。按 pages.md 顺序读题，兼看前后文。"
    "text.csv 同卷，before、after 列保留相邻语境。"
    "只有带代号的正文和答复需要判断，提问和编注只供参照。"
    "P 号提示登记命题，原句的其他部分仍须分开看。"
    "其他同义命题也请在理由中注 P 号。不要从未见到价格推出冲突或成立。\n\n"
    "按给定审查顺序逐条填写 verdicts.csv，保持表头及 token 不变。"
    "判词为 swallowed、outside、conflicts、silent、follows、fits 之一。"
    "inherited 填 0 或 1，只有上游约定本身已决定的判断才填 1。"
    "reason 写本句所据的条件、依据或反例，outside 可简记范围。"
    "若发现未登记的经验性断言被规则写死，请在理由中注明。"
    "不得查原课、研究稿、他人的卷或其他资料。\n"
)


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        rows = list(reader)
    check(len(fields) == len(set(fields)), f"duplicate fields in {path.name}")
    check(all(None not in r and None not in r.values() for r in rows), f"uneven rows in {path.name}")
    return fields, rows


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def table(path, rows):
    check(rows, f"empty table {path.name}")
    write_csv(path, list(rows[0]), rows)


def put(path, text):
    path.write_text(text, encoding="utf-8")


def dump(path, obj):
    put(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def index(rows, column):
    d = {r[column]: r for r in rows}
    check(len(d) == len(rows), f"duplicate {column}")
    return d


def source():
    check(sha(SRC / "public.csv") == PUBLIC_HASH, "public.csv changed")
    check(sha(SRC / "claims.md") == CLAIM_HASH, "claims.md changed")
    fields, rows = read_csv(SRC / "public.csv")
    check(fields == ["id", "lesson", "line", "voice", "text"], "public schema")
    by_id = index(rows, "id")
    check(len(rows) == 1914, "unexpected sentence count")
    check(Counter(r["voice"] for r in rows) == dict(body=500, reply=770, question=480, editor=164), "voices")
    claims = {}
    refs = {k: [] for k in by_id}
    for line in (SRC / "claims.md").read_text().splitlines():
        if not line.startswith("|P"):
            continue
        pid, text, cited = line.strip("|").split("|")
        claims[pid] = text
        for key in RAW_ID.findall(cited):
            check(key in by_id and by_id[key]["voice"] in AUTHORS, "claim points outside open text")
            refs[key].append(pid)
    check(len(claims) == 10 and sum(map(len, refs.values())) == 60, "claims list")
    for row in rows:
        row["claims"] = " ".join(refs[row["id"]])
    statement = "# 另验命题\n\n以下只列后验陈述。若一条兼具定义和后果，只把列明的后果作为命题。" \
                "同类主张一并留意，判断时注明对应编号。保留给定点的类别、三类与中枢结束、" \
                "二三之间的命名及中阴阶段限制的实质核验。\n\n"
    statement += "".join(f"- **{n}**　{body}\n" for n, body in claims.items())
    return rows, by_id, statement


def form(columns):
    return ["token", *(f"{key}{s}" for key in columns for s in ("", "_inherited", "_reason"))]


def alias(salt, side, phase, position):
    # Same encoding and length for every target, independent of source ID, voice, claim or status.
    material = f"{salt}/{side}/{phase}/{position}".encode()
    return hashlib.sha256(material).hexdigest()[:12].upper()


def label(row):
    prefix = {"body": "正文", "reply": "答复", "question": "提问", "editor": "编注"}[row["voice"]]
    return f"〔{prefix}〕{row['text']}"


def neighbors(rows):
    # Pad each target with the two nearest author sentences on both sides (within its lesson)
    # and every intervening question/editor. Do not bridge consecutive lessons.
    result = {}
    for i, row in enumerate(rows):
        if row["voice"] not in AUTHORS:
            continue
        bounds = []
        for step in (-1, 1):
            j = i
            authors = 0
            while 0 <= j + step < len(rows) and rows[j + step]["lesson"] == row["lesson"]:
                j += step
                if rows[j]["voice"] in AUTHORS:
                    authors += 1
                    if authors == 2:
                        break
            bounds.append(j)
        result[i] = tuple(bounds)
    return result


def render(book, targets, side, phase, salt, folder, cols, claim_text, fragmented=False):
    bounds = neighbors(book)
    check(len(targets) == len(set(targets)), "duplicated positions")
    aliases = {p: alias(salt, side, phase, j) for j, p in enumerate(targets)}
    check(len(aliases) == len(set(aliases.values())), "alias collision")
    folder.mkdir(parents=True, exist_ok=False)
    rows = []
    covered = set()
    for p in targets:
        a, b = bounds[p]
        row = book[p]
        covered.update(range(a, b + 1))
        rows.append({
            "token": aliases[p], "voice": row["voice"], "claims": row["claims"],
            "before": " ".join(label(r) for r in book[a:p]), "text": row["text"],
            "after": " ".join(label(r) for r in book[p+1:b+1]),
        })
    table(folder / "text.csv", rows)
    check(read_csv(folder / "text.csv")[1] == rows, "context export")
    # Main booklet is one continuous stream. Margins are repeated only at page transitions.
    # Calibration uses one excerpt per selected target. No target neighbors are redacted.
    parts = []
    size = 1 if fragmented else 31 if side == "left" else 29
    for j in range(0, len(targets), size):
        selection = targets[j:j + size]
        selected = set(selection)
        lo, hi = bounds[selection[0]][0], bounds[selection[-1]][1]
        parts.append(f"## {j // size + 1}\n")
        for p in range(lo, hi + 1):
            row = book[p]
            token = aliases[p] if p in selected else "·"
            note = ("　" + row["claims"]) if row["claims"] and p in selected else ""
            parts.append(f"{token}{note}　{label(row)}")
        parts.append("")
    pages = "\n".join(parts)
    check(re.findall(r"^([A-F0-9]{12})[　 ]", pages, re.M) == list(aliases.values()), "wrong reading order")
    put(folder / "pages.md", pages)
    put(folder / "claims.md", claim_text)
    put(folder / "read.md", PROCEDURE)
    write_csv(folder / "verdicts.csv", form(cols), [{"token": k} for k in aliases.values()])
    for path in folder.iterdir():
        check(not RAW_ID.search(path.read_text()), f"source address leaked to {path.name}")
    return aliases, covered


def validate_controls(controls, pool, by_id):
    check(len(controls) == 10, "ten controls required per phase")
    anchors = set()
    occupied = set(by_id[k]["text"] for k in by_id)
    for c in controls:
        anchor = c["after"]
        check(anchor in pool and anchor not in anchors, "anchor outside phase or duplicated")
        anchors.add(anchor)
        original = by_id[c["source"]]
        check(original["voice"] in AUTHORS, "invalid control provenance")
        check(c["text"].strip() == c["text"] and c["text"] and c["text"] not in occupied, "unchanged or duplicate")
        check(not RAW_ID.search(c["text"]) and "\n" not in c["text"], "unusable control text")
        occupied.add(c["text"])
        check(c["source"] != anchor, "do not put a control adjacent to its source")
        for tag in ("A", "B"):
            check(c[tag] in CHECKS and c["why_" + tag].strip(), "control requires unambiguous key and rationale")
    for tag in ("A", "B"):
        check({c[tag] for c in controls} == CHECKS, f"three control classes needed for {tag}")


def assemble(rows, phases, by_id, controls):
    extra = {}
    if controls is not None:
        for phase in PHASES:
            validate_controls(controls[phase], phases[phase], by_id)
            for j, c in enumerate(controls[phase]):
                key = c["after"]
                extra[key] = {**by_id[key], "id": f"extra-{phase}-{j}", "text": c["text"], "claims": ""}
        check(len({v["text"] for v in extra.values()}) == len(extra) == 20, "overlapping controls")
    stream = []
    marked = {phase: [] for phase in PHASES}
    for row in rows:
        key = row["id"]
        if row["voice"] not in AUTHORS:
            stream.append(row)
            continue
        phase = next(tag for tag, pool in phases.items() if key in pool)
        marked[phase].append(len(stream))
        stream.append(row)
        if key in extra:
            marked[phase].append(len(stream))
            stream.append(extra[key])
    return stream, marked


def matter(*, root, draft, config=None, salt="draft-v1"):
    rows, by_id, statement = source()
    authors = [r["id"] for r in rows if r["voice"] in AUTHORS]
    phases = {"first": set(authors[:635]), "second": set(authors[635:])}
    check(all(len(v) == 635 for v in phases.values()), "split size")
    controls = None if draft else config["controls"]
    stream, marked = assemble(rows, phases, by_id, controls)
    counts = 635 if draft else 645
    check(all(len(v) == counts for v in marked.values()), "batch size")
    root.mkdir(parents=True, exist_ok=False)
    experiment = {}
    used = set()
    for side in SIDES:
        covered = set()
        seen = []
        for phase in PHASES:
            dest = root / side / phase
            aliases, access = render(stream, marked[phase], side, phase, salt, dest / "paper", ("A", "B"), statement)
            check(not used.intersection(aliases.values()), "side overlap")
            used.update(aliases.values())
            covered |= access
            positions = [p for p in marked[phase] if stream[p]["id"] in by_id]
            seen += [stream[p]["id"] for p in positions]
            check([stream[p] for p in positions] == [r for r in rows if r["id"] in phases[phase]], "order changed")
            experiment[f"{side}/{phase}"] = {
                "source_count": len(positions), "stream_count": len(aliases),
                "overlap_rows_included": len(access),
                "book_sha256": sha(dest / "paper" / "pages.md"),
                "table_sha256": sha(dest / "paper" / "text.csv"),
            }
            if not draft:
                keys = []
                for p, t in aliases.items():
                    sid = stream[p]["id"]
                    if sid in by_id:
                        keys.append({"token": t, "source": sid, "A": "", "B": ""})
                    else:
                        c = controls[phase][int(sid.split("-")[-1])]
                        keys.append({"token": t, "source": "", "A": c["A"], "B": c["B"]})
                table(dest / "private.csv", keys)
        check(seen == authors and len(set(seen)) == len(authors), "scored coverage")
        check(covered == set(range(len(stream))), "missing context")
        experiment[side] = {"author_rows": len(seen), "context_rows": len(rows)-len(seen), "visible": len(covered)}
    dump(root / "coverage.json", experiment)
    return experiment


def prepare_to(root):
    config = load(BASE / "inputs" / "schedule.json")
    check(config.get("stage") == "step6_complete", "awaiting step 6")
    # Later, only the keeper supplies the anonymized finalized payload directly, never a path to proposals.
    salt = secrets.token_hex(24)
    matter(root=root, draft=False, config=config, salt=salt)
    rows, by_id, claims = source()
    lookup = {r["id"]: i for i, r in enumerate(rows)}
    for side in SIDES:
        for phase in PHASES:
            assignments = config["calibrations"][side][phase]
            check(len(assignments) in (1, 2), "one or two individual sheets per phase")
            for number, test in enumerate(assignments, 1):
                chosen = test["items"]
                check(len(chosen) == 10 and len({x["source"] for x in chosen}) == 10, "ten distinct excerpts")
                points = [lookup[x["source"]] for x in chosen]
                check(all(rows[i]["voice"] in AUTHORS for i in points), "non-author target")
                check(Counter(c["V"] for c in chosen)["silent"] == Counter(c["V"] for c in chosen)["swallowed"] == 1,
                      "one missing answer and one swallowed claim")
                for x in chosen:
                    check(x["V"] in LABELS and x["reason"].strip(), "invalid calibration key")
                    if x["V"] == "swallowed":
                        check(by_id[x["source"]]["claims"], "use a registered claim")
                tag = f"{phase}-page{number}"
                dest = root / side / tag
                sample = [dict(r) for r in rows]
                for i, item in zip(points, chosen):
                    if "text" in item:
                        check(item["text"].strip() and not rows[i]["claims"], "adapted focus must not replace claim")
                        sample[i]["text"] = item["text"]
                aliases, _ = render(sample, points, side, tag, salt, dest / "paper", ("V",), claims, fragmented=True)
                check(test["anonymous_rule"].strip() and not RAW_ID.search(test["anonymous_rule"]), "anonymous text required")
                put(dest / "paper" / "rule.md", test["anonymous_rule"])
                keys = [{"token": aliases[i], "source": item["source"], "V": item["V"]} for i,item in zip(points,chosen)]
                table(dest / "private.csv", keys)
    dump(root / "private-setup.json", {"salt":salt,"schedule_sha256":sha(BASE/"inputs"/"schedule.json")})


def prepare():
    out = BASE / "release"
    check(not out.exists(), "release already exists, never change assigned tokens")
    with TemporaryDirectory(dir=BASE, prefix="new-") as tmp:
        root = Path(tmp) / "release"
        prepare_to(root)
        root.rename(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("draft", "prepare"))
    args = ap.parse_args()
    if args.mode == "draft":
        result = matter(root=BASE / "draft", draft=True)
        print("Draft only. No changes or calibration items.", result["left"], result["right"])
    else:
        prepare()


if __name__ == "__main__":
    main()
