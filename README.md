# linux-ansi-clean

Strip terminal colors and CSI formatting from Linux log text.

Pipe a colored log to stdin or use --text. Removes CSI sequences only. Other terminal control codes may remain.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-ansi-clean.py --text plain
```

```text
plain
```

## Test

Run `python3 test_cli.py` to check the command line examples.
