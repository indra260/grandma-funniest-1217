"""Grandma's funniest one-liner.

A grandma matchmaking by text: accidental caps, a grandson sold like a
well-trained pet, and widows bidding in casserole currency. Written to
/output/entry.txt, at most 120 characters including the newline,
deterministic, and self-checked against the gate before writing.
"""
import os

LINE = (
    "Dear, I told the bridge club you're SINGLE, housebroken, and own "
    "a drill. The widows are bidding with casseroles."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 120, len(text)
    assert text.count("\n") == 1 and text.endswith("\n")
    for need in ("bridge club", "SINGLE", "housebroken", "casseroles"):
        assert need in text, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
