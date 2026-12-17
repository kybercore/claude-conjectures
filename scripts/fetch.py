# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Download the public Claude Conjectures data files into .cache/ (gitignored).

The site is a thin client over static JSON:

    /data/index.json                 catalogs, chapters, one record per conjecture
    /data/c/<id>/v<version>/page.json  full text of one conjecture version
    /data/c/<id>/v<version>/files/...  figures (content-addressed)

Page and figure paths are versioned, so a cached file never goes stale; only
index.json is downloaded on every run. Requests are sequential and throttled.

    uv run scripts/fetch.py               # index, pages and figures
    uv run scripts/fetch.py --no-figures  # index and pages only
"""

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = "https://conjectures.claude.com/data/"
CACHE = Path(__file__).resolve().parent.parent / ".cache"
USER_AGENT = "conjectures-mirror/1.0 (user-initiated; sequential)"
SAFE_PATH = re.compile(r"^(index\.json|c/\d{1,8}/v\d{1,4}/[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*)$")


def fetch(path: str, delay: float, refresh: bool = False) -> bytes:
    """Return the file at `path`, from the cache when possible."""
    if not SAFE_PATH.match(path) or ".." in path:
        raise ValueError(f"unexpected path from the server: {path!r}")
    target = CACHE / path
    if target.exists() and not refresh:
        return target.read_bytes()
    request = urllib.request.Request(BASE + path, headers={"User-Agent": USER_AGENT})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                data = response.read()
            break
        except urllib.error.HTTPError as error:
            if error.code != 429 and error.code < 500:
                raise
            wait = int(error.headers.get("Retry-After") or 0) or 2 ** (attempt + 1)
        except (urllib.error.URLError, TimeoutError):
            wait = 2 ** (attempt + 1)
        if attempt == 4:
            raise RuntimeError(f"giving up on {path}")
        time.sleep(wait)
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_name(target.name + ".part")
    partial.write_bytes(data)
    partial.replace(target)
    time.sleep(delay)
    return data


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--no-figures", action="store_true", help="skip figure files")
    parser.add_argument("--delay", type=float, default=0.15, help="seconds between requests")
    args = parser.parse_args()

    index = json.loads(fetch("index.json", args.delay, refresh=True))
    entries = index["conjectures"]
    figures = 0
    for number, entry in enumerate(entries, 1):
        version = next(v for v in entry["versions"] if v["version"] == entry["current_version"])
        page = json.loads(fetch(version["path"], args.delay))
        if not args.no_figures:
            for file in page["files"]:
                if file["name"] != "share.png":  # social preview card, not content
                    fetch(file["path"], args.delay)
                    figures += 1
        if number % 25 == 0 or number == len(entries):
            print(f"{number}/{len(entries)} conjectures, {figures} figures", flush=True)


if __name__ == "__main__":
    sys.exit(main())
