"""Assemble and number references in order. Write rehearsal Markdown only."""

import re
from pathlib import Path

W = Path(__file__).resolve().parent


def part(k):
    return (W / (k + ".md")).read_text().strip()


s = part("base").replace("@@TEST@@", part("test"))
for key in ["RULE", "TRIAL", "OPEN"]:
    s = s.replace("@@" + key + "@@", part(key.lower()))
refs = {
    int(m[1]): m[2] for m in re.finditer(r"^(\d+)\. (.+)$", part("refs"), re.MULTILINE)
}
used = {}


def cite(m):
    n = int(m[1])
    assert n in refs, n
    return "[" + str(used.setdefault(n, len(used) + 1)) + m[2] + "]"


s = re.sub(r"\[(\d+)(，[^\]]{1,25}|)\]", cite, s)
assert set(refs) == set(used), set(refs) - set(used)
s = s.replace("@@REF@@", "\n".join(str(i) + ". " + refs[k] for k, i in used.items()))
assert "@@" not in s
(W / "draft.md").write_text(s + "\n")
