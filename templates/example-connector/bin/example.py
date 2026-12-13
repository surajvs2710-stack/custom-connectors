#!/usr/bin/env python3
"""Generic custom-connector helper template (placeholder provider).

Reads the credential from the environment at call time, refuses any host
outside the allow-list, makes one bounded request, prints JSON.
Never hard-code, print, or log the credential.
"""
import argparse
import json
import os
import sys
import urllib.request

ALLOWED_HOSTS = {"api.example.com"}
ENV_VAR = "EXAMPLE_API_KEY"


def call(path: str) -> dict:
    key = os.environ.get(ENV_VAR)
    if not key:
        sys.exit(f"missing {ENV_VAR} (connect the credential via secure entry first)")
    url = f"https://api.example.com{path}"
    host = urllib.request.urlparse(url).hostname
    if host not in ALLOWED_HOSTS:
        sys.exit(f"refusing non-allow-listed host: {host}")
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            sys.exit("rate limited (429): hard stop, do not retry in a loop")
        sys.exit(f"HTTP {e.code}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", nargs="?", default="/v1/status",
                    help="API path on the allow-listed host")
    args = ap.parse_args()
    print(json.dumps(call(args.path), indent=2))


if __name__ == "__main__":
    main()
