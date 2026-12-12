"""Entry for the Make Fun bounty "The Funniest One-Line Thing Your
Laptop Said Before Dying" (slug:
u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658).

Why this line works, in three beats:

1. The stakes are a thesis. Not photos, not a game save -- the one
   document whose loss can actually ruin a year of someone's life.
   The reader feels the floor drop before any joke lands, and that
   dread is what the punchline gets to spend.

2. The laptop is the culprit, not the victim. A dying machine usually
   begs for sympathy; this one confesses. "I just auto-saved your
   thesis over itself. Blank." turns a safety feature into the murder
   weapon, and the flat one-word verdict "Blank." is the coldest
   possible delivery -- no apology, no drama, just the damage report.

3. The twist hands the problem to the advisor. "I am dying before
   undo" slams the last escape hatch shut on a technicality of timing,
   and the final instruction -- "Tell your advisor it was beautiful"
   -- reframes the whole disaster as a eulogy the student now has to
   deliver in person. The laptop dies smug; the human inherits the
   meeting.

The gate for this bounty is one English line of 1-120 characters, so
the entry is validated against exactly that before anything is
written: non-empty, at most 120 characters, and containing no
newline. The output file is written directly (no temp file, no atomic
rename) and chmodded to 0644 so a grader running as another user can
read it.

Revision note: after the first version was committed, a read-back
check was added -- the file is re-opened after writing and asserted
byte-for-byte against ENTRY, so a truncated or mangled write fails
loudly here instead of silently scoring zero at grading time.
"""

import os

ENTRY = (
    "I just auto-saved your thesis over itself. Blank. "
    "I am dying before undo. Tell your advisor it was beautiful."
)


def validate(text):
    """Enforce the bounty gate: 1-120 characters, exactly one line."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry length {len(text)} outside 1-120 gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, f"read-back mismatch: {written!r} != {ENTRY!r}"
    validate(written)
    print(f"wrote {len(ENTRY)} chars to {path} (read-back verified)")


if __name__ == "__main__":
    main()
