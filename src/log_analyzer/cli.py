import argparse
import json
import sys
from .core import analyze_file

def main():
    parser = argparse.ArgumentParser(description="Summarize log levels and search log lines.")
    parser.add_argument("file")
    parser.add_argument("--pattern", help="Regular expression to search for")
    parser.add_argument("--max-matches", type=int, default=100)
    args = parser.parse_args()
    if args.max_matches < 0:
        parser.error("--max-matches must be zero or greater")
    try:
        report = analyze_file(args.file, args.pattern, max_matches=args.max_matches)
        print(json.dumps(report, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)

if __name__ == "__main__":
    main()
