"""Write the funniest pet excuse entry to /output/entry.txt."""
import os

PARTS = [
    "The vase fell because gravity has been",
    "targeting this household for years,",
    "and I, a goldfish,",
    "was simply the only witness brave enough to stay.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    assert ENTRY_TEXT.strip(), "excuse must not be empty"
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
