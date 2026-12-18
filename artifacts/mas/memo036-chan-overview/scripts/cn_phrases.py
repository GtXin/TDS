"""Show the source lines behind wording that the Chinese edition quotes or paraphrases closely."""
import pathlib

S = pathlib.Path("/Users/coder/Public/EngineGit/TDS/references/chan_theory")
for ref in """17:29 17:43 17:57 17:59 17:63 17:65 17:67 18:40 20:66 20:74 20:76 21:18 21:38 21:40 21:52 24:14 24:18 24:20 24:28 24:42 27:16
28:416 29:35 29:331 29:41 30:27 30:35 30:41 33:16 35:24 35:28 37:18 38:20 38:30 44:34 45:28 49:54 54:53 65:107 69:41 69:45 69:47 72:35 72:39
77:99 81:117 84:63 88:28 88:50 92:36 99:37 99:41 99:43 99:45 100:31 101:42 101:54 105:597 105:599 105:609""".split():
    n, k = map(int, ref.split(":"))
    print(f"[{ref}]", (S / f"{n:03d}.md").read_text(encoding="utf-8").split("\n")[k - 1][:420])
