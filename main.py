"""Left on Read, One Sentence: Your Funniest Excuse.

Writes the one-sentence entry to /output/entry.txt, falling back to
output/entry.txt when /output is not writable (local runs).
"""

import os

ENTRY = (
    "Sorry I left you on read since 8:12; I opened your message in the "
    "dentist's chair, mouth stuffed with cotton, nodded yes at the "
    "hygienist as if she had asked your question, and only realized "
    "over dinner that she had not."
)


def write_entry() -> str:
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


if __name__ == "__main__":
    path = write_entry()
    print(ENTRY)
    print(f"wrote {path}")
