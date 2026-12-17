"""`studio` command-line entry point."""

import argparse
import sys
from pathlib import Path

from studio import scan


def _cmd_scan(args) -> int:
    src = Path(args.input)
    if not src.is_file():
        print(f"error: input file not found: {src}", file=sys.stderr)
        return 2
    dst = Path(args.output) if args.output else src.with_name(f"{src.stem}_lines.png")
    out = scan.scan_file(src, dst, width=args.width, binary=args.binary, straighten=not args.no_straighten)
    print(f"wrote {out}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="studio", description="AI-assisted manhwa studio tools")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("scan", help="phone photo of a paper sketch -> transparent PNG line layer")
    p.add_argument("input", help="photo (jpg/png) of the sketch")
    p.add_argument("-o", "--output", help="output PNG (default: <input>_lines.png)")
    p.add_argument("--width", type=int, help="resize output to this width in px (e.g. 1600)")
    p.add_argument("--binary", action="store_true", help="pure black/transparent (ink); default keeps pencil greys")
    p.add_argument("--no-straighten", action="store_true", help="skip sheet detection / perspective correction")
    p.set_defaults(func=_cmd_scan)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
