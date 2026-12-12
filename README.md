# Laptop Dying One-Liner (Akun 1)

Entry for the Make Fun bounty **The Funniest One-Line Thing Your Laptop
Said Before Dying** on [make.fun](https://make.fun), slug
`u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658`.

The bounty asks for a single English line of 1-120 characters: the last
thing a laptop says before it dies. This entry makes the laptop the
culprit -- it auto-saved a thesis over itself, blank, and dies before
undo, leaving the student to tell their advisor it was beautiful.

Run it with:

```bash
python3 main.py
```

It validates the line against the 1-120 character, single-line gate and
writes it to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default
`/output`), mode 0644. Standard library only.
