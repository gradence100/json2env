#!/usr/bin/env python3
"""json2env: JSON <-> .env bidirectional converter.

Single file, zero dependencies. Reads from stdin or file,
writes to stdout. Flattens nested JSON into KEY_SUBKEY format.
Handles .env comments, quoted values, and edge cases.
"""

import argparse
import json
import sys


def json_to_env(obj, prefix=""):
    """Flatten a JSON object into a list of KEY=VAL lines."""
    lines = []
    if isinstance(obj, dict):
        for key, val in obj.items():
            full_key = f"{prefix}{key}" if not prefix else f"{prefix}_{key}"
            if isinstance(val, (dict, list)):
                lines.extend(json_to_env(val, full_key))
            elif val is None:
                lines.append(f"{full_key}=")
            elif isinstance(val, bool):
                lines.append(f"{full_key}={"true" if val else "false"}")
            else:
                lines.append(f"{full_key}={val}")
    elif isinstance(obj, list):
        for i, val in enumerate(obj):
            full_key = f"{prefix}{i}"
            if isinstance(val, (dict, list)):
                lines.extend(json_to_env(val, full_key))
            elif val is None:
                lines.append(f"{full_key}=")
            elif isinstance(val, bool):
                lines.append(f"{full_key}={"true" if val else "false"}")
            else:
                lines.append(f"{full_key}={val}")
    else:
        lines.append(f"{prefix}={obj}")
    return lines


def parse_env_lines(env_lines):
    """Parse .env lines into a flat JSON dict."""
    result = {}
    for line in env_lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, _, val = line.partition("=")
        key = key.strip()
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
            val = val[1:-1]
        try:
            result[key] = json.loads(val)
        except (json.JSONDecodeError, ValueError):
            result[key] = val
    return result


def main():
    parser = argparse.ArgumentParser(
        description="Convert between JSON and .env format.",
        epilog="Examples:\n  cat config.json | json2env\n  cat .env | json2env --to-json\n  json2env config.json > .env")
    parser.add_argument("file", nargs="?",
                        help="Input file (default: stdin)")
    parser.add_argument("--to-json", "-j", action="store_true",
                        help="Convert .env to JSON instead of the default JSON-to-env")
    parser.add_argument("--pretty", "-p", action="store_true",
                        help="Pretty-print JSON output with indentation")
    args = parser.parse_args()

    source = sys.stdin
    if args.file:
        source = open(args.file, encoding="utf-8")

    with source as f:
        text = f.read()

    if args.to_json:
        parsed = parse_env_lines(text.split("\n"))
        indent = 2 if args.pretty else None
        print(json.dumps(parsed, ensure_ascii=False, indent=indent))
    else:
        try:
            data = json.loads(text)
        except json.JSONDecodeError as e:
            print(f"Error: invalid JSON - {e}", file=sys.stderr)
            sys.exit(1)
        lines = json_to_env(data)
        for line in lines:
            print(line)


if __name__ == "__main__":
    main()
