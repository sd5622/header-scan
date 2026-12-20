#!/usr/bin/env python3
"""header-scan — check HTTP security headers of many URLs at once."""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request

VERSION = "0.1.0"

CHECKS = [
    ("strict-transport-security", "HSTS", "warn"),
    ("content-security-policy", "CSP", "warn"),
    ("x-content-type-options", "XCTO", "warn"),
    ("x-frame-options", "XFO", "warn"),
    ("referrer-policy", "RP", "info"),
    ("permissions-policy", "PP", "info"),
]


def scan(url: str, timeout: float) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": f"header-scan/{VERSION}"})
    entry = {"url": url, "status": "-", "latency": "-", "headers": {}}
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            entry["status"] = resp.status
            entry["headers"] = {k.lower(): v for k, v in resp.headers.items()}
    except urllib.error.HTTPError as exc:
        entry["status"] = exc.code
        entry["headers"] = {k.lower(): v for k, v in exc.headers.items()}
    except (urllib.error.URLError, OSError) as exc:
        entry["status"] = "ERR"
        entry["error"] = str(exc)[:100]
        return entry
    import time
    return entry


def evaluate(entry: dict) -> list[str]:
    found = entry.get("headers", {})
    marks = []
    for name, label, _ in CHECKS:
        marks.append(f"{label}={'✓' if name in found else '✗'}")
    return marks


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="header-scan")
    parser.add_argument("urls", nargs="+")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    results = [scan(u, args.timeout) for u in args.urls]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    print(f"{'url':<44} {'status':<6} " + " ".join(f"{l:<5}" for _, l, _ in CHECKS))
    for entry in results:
        marks = evaluate(entry)
        print(f"{entry['url']:<44} {entry['status']:<6} " + " ".join(f"{m:<5}" for m in marks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
