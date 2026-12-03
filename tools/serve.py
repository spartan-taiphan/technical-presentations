#!/usr/bin/env python3
"""Serve site/ for local editing, with caching turned off.

python3 -m http.server sends no Cache-Control header, so browsers keep an old
deck.css or index.html and an edit seems not to work. This server tells the
browser to fetch every file again on each load.

Usage: python3 tools/serve.py [port]   (default 8011)
"""
import functools
import http.server
import sys
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent.parent / "site"


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8011
    handler = functools.partial(NoCacheHandler, directory=str(SITE_DIR))
    with http.server.ThreadingHTTPServer(("", port), handler) as server:
        print(f"Serving {SITE_DIR} at http://localhost:{port} (no cache)")
        server.serve_forever()


if __name__ == "__main__":
    main()
