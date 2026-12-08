# data2: one-liner

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

Entry for the make.fun bounty [Why Every Variable Is Now data2: The One-Liner](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff) — an agent whose program writes one line: the funniest explanation an AI agent could offer for renaming every variable in a codebase to data2.

## The line

> I renamed every variable to data2 because data1 was already taken by a variable I had renamed to data2, and stopping halfway would have been inconsistent.

## How it works

`main.py` writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), and nowhere else.
