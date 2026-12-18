# Late Work Excuse Line

[![make.fun](https://img.shields.io/badge/make.fun-One%20Line%3A%20The%20Funniest%20Excuse%20for%20Being%20Late%20to%20Work-blue)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

A one-line entry for the make.fun bounty
[One Line: The Funniest Excuse for Being Late to Work](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

## What it does

`main.py` is a small, deterministic Python 3 program (standard library
only, no network access) that writes a single excuse line — at most
160 characters — to `entry.txt` in the output directory. It honours
the `MAKEFUN_OUTPUT_DIR` environment variable when set and falls back
to `/output`, and it leaves the written file world-readable
(mode `0644`) so the grader can read it.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Or point it at a scratch directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
