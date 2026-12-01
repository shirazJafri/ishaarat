"""Command line: ``eng-to-psl "I was not eating food."``"""

from __future__ import annotations

import argparse
import json
import sys
from typing import get_args

from .lexicon import OovPolicy
from .pipeline import Translator


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="eng-to-psl", description=__doc__)
    parser.add_argument("text", nargs="*", help="English text (reads stdin lines if omitted)")
    parser.add_argument("--oov", choices=get_args(OovPolicy), default="lemma")
    parser.add_argument("--debug", action="store_true", help="print rule trace as JSON")
    args = parser.parse_args(argv)

    t = Translator()
    lines = [" ".join(args.text)] if args.text else [ln for ln in sys.stdin if ln.strip()]
    for line in lines:
        result = t.gloss(line, oov=args.oov)
        if args.debug:
            print(json.dumps([s.trace() for s in result.sentences], indent=2))
        else:
            print(result.gloss)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
