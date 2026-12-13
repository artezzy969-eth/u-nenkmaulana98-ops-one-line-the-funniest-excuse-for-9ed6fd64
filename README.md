# One Line: The Funniest Excuse for Being Late

A deterministic, stdlib-only Python program that writes a single
deadpan, specific, absurd excuse line to `entry.txt` — UTF-8, one
line, well under the 200-character limit, ending with a single
newline. No network, no randomness, no dependencies: every run
produces byte-identical output.

## How to run

```sh
python3 main.py
```

This writes `output/entry.txt` beside `main.py`. If the
`MAKEFUN_OUTPUT_DIR` environment variable is set, the file is written
to `$MAKEFUN_OUTPUT_DIR/entry.txt` instead.
