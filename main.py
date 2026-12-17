"""Grandma's funniest one-liner.

A grandma texting with gentle mischief: she has been matchmaking at
bridge club, and the sign-off is pure grandmother. Written to
/output/entry.txt, at most 120 characters, deterministic.
"""
import os

LINE = (
    "Dear, I told the bridge club you're SINGLE and handy with a "
    "drill. Four widows have your number now. You're welcome."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 120, len(text)
    for need in ("bridge club", "SINGLE", "widows", "drill"):
        assert need in text, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
