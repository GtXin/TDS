"""Optional verification of the intermediate XD checkpoint against the saved complete archive."""

import gzip
import json

from prefixes import OUT, digest

st = json.loads(gzip.decompress((OUT / "prefixes.json.gz").read_bytes()))
p = OUT / "checkpoint.jsonl"
q = OUT.parent / "build" / "checkpoint.jsonl.gz"
blob = p.read_bytes() if p.exists() else gzip.decompress(q.read_bytes())
keys = {}
for line in blob.splitlines():
    items, x = json.loads(line)
    for b, j, m in items:
        k = (b, j, m)
        assert k not in keys and st["segments"][b + "/" + m][str(j)] == x
        keys[k] = True
assert len(keys) == sum(len(v) for v in st["segments"].values()) == 5244
assert len(blob.splitlines()) == 5030
if not q.exists():
    q.write_bytes(gzip.compress(blob, mtime=0))
assert blob == gzip.decompress(q.read_bytes())
if p.exists():
    p.unlink()
print("5030 solves; 5244 placements; archived", len(blob), q.stat().st_size, digest(q))
