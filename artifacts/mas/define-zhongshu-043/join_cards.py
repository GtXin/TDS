"""Join independent reader selections in source order. Run with Python 3."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ("role", "sense", "says")
READERS = ("one", "two")
ROLES = {"definition", "example", "claim", "advice"}


def indexed(name):
    with (ROOT / f"{name}.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    table = {r["id"]: r for r in rows}
    assert len(table) == len(rows)
    return table


def join():
    assert sha256((ROOT / "sentences.csv").read_bytes()).hexdigest() == (
        "5536e2eaef914fa2c6e6945e769639dbf82d0fb6c40adfeb51c9f03ff426507f"
    )
    source = indexed("sentences")
    cards = {reader: indexed(reader) for reader in READERS}
    union = set().union(*cards.values())
    assert union <= source.keys()
    joined = []
    for key, sentence in source.items():
        if key not in union:
            continue
        assert sentence["voice"] in ("body", "reply")
        owners = [reader for reader in READERS if key in cards[reader]]
        primary = owners[0]
        row = dict(sentence, readers="+".join(owners), primary=primary)
        for reader in READERS:
            annotation = cards[reader].get(key, {})
            if reader in owners:
                assert annotation["role"] in ROLES and all(annotation[f] for f in FIELDS)
            for field in FIELDS:
                row[f"{field}_{reader}"] = annotation.get(field, "")
                if reader == primary:
                    row[field] = annotation[field]
        joined.append(row)

    header = "id lesson line voice role sense text says readers primary".split()
    header.extend(f"{field}_{reader}" for reader in READERS for field in FIELDS)
    with (ROOT / "cards.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(joined)

    output = indexed("cards")
    assert output.keys() == union
    for key, row in output.items():
        assert all(row[k] == v for k, v in source[key].items())
        for reader in READERS:
            if key in cards[reader]:
                assert all(row[f"{f}_{reader}"] == cards[reader][key][f] for f in FIELDS)

    print("cards", len(joined))
    for field in ("readers", "voice", "role", "sense"):
        print(field, Counter(row[field] for row in joined))
    print("role differences", sum(
        row["role_one"] != row["role_two"] for row in joined if row["readers"] == "one+two"
    ))
    for roles in (("role",), ("role_one", "role_two")):
        print(roles, "definition/example", sum(
            any(row[f] in {"definition", "example"} for f in roles) for row in joined
        ))


if __name__ == "__main__":
    join()
