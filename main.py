"""One Line, One Excuse — make.fun entry.

Holds the one-line excuse for why a game studio delayed its biggest
game yet again (at most 200 characters), validates it, writes it to
entry.txt, then reads the file back and verifies the content matches
the entry exactly.
"""

import os

ENTRY = "We're delaying our biggest game again because the final boss, defeated 40,000 times a day, just filed for workers' comp — and HR approved it."

MAX_CHARS = 200


def pick_output():
    """Return the output path, preferring /output when it exists."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./output/entry.txt"


def main():
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    text = ENTRY.encode("utf-8").decode("utf-8")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS}-character limit"
        )
    path = pick_output()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # newline="" keeps the write byte-exact: no newline is translated or
    # added, so the file holds exactly the 141-character entry and nothing
    # else — the gate counts every character, including a trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise SystemExit("verification failed: output does not match the entry")
    print(f"wrote {path} ({len(ENTRY)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
