"""Command-line interface for fibonacci_tdd_kata."""

import argparse

from fibonacci_tdd_kata.core import fibonacci


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fibonacci-kata",
        description="Print a Fibonacci number, or a range of Fibonacci numbers.",
    )

    parser.add_argument(
        "n",
        type=int,
        nargs="?",
        help="An index to calculate (ignored if --start/--end are given).",
    )

    parser.add_argument(
        "--start",
        type=int,
        help="Start of the index range (inclusive).",
    )

    parser.add_argument(
        "--end",
        type=int,
        help="End of the index range (inclusive).",
    )

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.start is not None and args.end is not None:
        if args.start < 0 or args.end < 0:
            parser.error("Range indices must be non-negative.")

        if args.start > args.end:
            parser.error("--start must be less than or equal to --end.")

        for n in range(args.start, args.end + 1):
            print(fibonacci(n))

    elif args.start is not None or args.end is not None:
        parser.error("Provide both --start and --end.")

    elif args.n is not None:
        if args.n < 0:
            parser.error("The index must be non-negative.")

        print(fibonacci(args.n))

    else:
        parser.error("Provide either an index, or both --start and --end.")


if __name__ == "__main__":
    main()
