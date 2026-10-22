import sys
import argparse
from .scanner import scan




def main():
    parser = argparse.ArgumentParser(
    prog="traceback",
    description="Detect regressions in web application workflows."
    )

    subparsers= parser.add_subparsers()

    scan_parser= subparsers.add_parser("scan")

    scan_parser.set_defaults(func=scan)

    args = parser.parse_args()
    args.func()


if __name__== "__main__":
    main()