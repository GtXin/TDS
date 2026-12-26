"""Assemble the self-contained conversation fragment from local inputs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name: str) -> str:
    return (ROOT / name).read_text().strip()


def assemble() -> str:
    source = read("skin.html.in")
    for identifier, part in {
        "__APPLE__": read("apple.json"),
        "/* MATH */": read("returns.js"),
        "/* ART */": read("art.js") + "\n" + read("course.js"),
        "/* CONTROLS */": read("interact.js"),
    }.items():
        assert source.count(identifier) == 1
        source = source.replace(identifier, part)
    assert len(source.encode()) < 1_000_000
    return source + "\n"


if __name__ == "__main__":
    fragment = assemble()
    (ROOT / "strategy-playground.html").write_text(fragment)
    print("Assembled", len(fragment.encode()), "bytes")
