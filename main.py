"""BTC call entrypoint: write the price call to MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Reads the call text from call.txt next to this script and
copies it verbatim to the output directory the grader provides.
"""

import os
import sys


def _script_dir():
    return os.path.dirname(os.path.abspath(__file__))


def _output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return out or "/output"


def main():
    src = os.path.join(_script_dir(), "call.txt")
    with open(src, "r", encoding="utf-8") as fh:
        text = fh.read()
    text = text.strip()
    if not text:
        print("call.txt is empty", file=sys.stderr)
        return 1
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d chars)" % (dst, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
