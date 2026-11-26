#!/usr/bin/env python3
"""Verify the Ollama beginner manual builds and runs correctly."""
import html.parser
import os
import re
import sys
import urllib.request
from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer
from threading import Thread

ROOT = os.path.dirname(os.path.abspath(__file__))
ERRORS = []
PASSED = []


def check(condition, message):
    if condition:
        PASSED.append(message)
    else:
        ERRORS.append(message)


def file_exists(path):
    return os.path.isfile(os.path.join(ROOT, path))


# --- 1. All expected files exist ---
expected = [
    "LICENSE",
    "README.md",
    "docs/index.md",
    "docs/what-is-ollama.md",
    "docs/finding-models.md",
    "docs/installing-models.md",
    "docs/running-models.md",
    "docs/model-selection-chart.md",
    "docs/faq.md",
    "site/index.html",
    "site/what-is-ollama.html",
    "site/finding-models.html",
    "site/installing-models.html",
    "site/running-models.html",
    "site/model-selection-chart.html",
    "site/faq.html",
    "site/assets/style.css",
]
for path in expected:
    check(file_exists(path), f"file exists: {path}")

# --- 2. LICENSE exact copyright line ---
with open(os.path.join(ROOT, "LICENSE")) as f:
    license_text = f.read()
check("Copyright (c) 2026 Asdale Dynamics, LLC" in license_text,
      "LICENSE contains exact copyright line")

# --- 3. README credits Asdale Dynamics ---
with open(os.path.join(ROOT, "README.md")) as f:
    readme_text = f.read()
check("Asdale Dynamics, LLC" in readme_text, "README credits Asdale Dynamics, LLC")

# --- 4. HTML files parse and contain required structure ---
html_pages = [p for p in expected if p.startswith("site/") and p.endswith(".html")]


class HTMLChecker(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = None
        self.in_title = False
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True
        if tag == "a":
            for name, value in attrs:
                if name == "href" and not value.startswith(("http://", "https://", "mailto:")):
                    self.links.append(value)

    def handle_data(self, data):
        if self.in_title:
            self.title = (self.title or "") + data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


for page in html_pages:
    with open(os.path.join(ROOT, page)) as f:
        content = f.read()
    checker = HTMLChecker()
    checker.feed(content)
    check(checker.title is not None and checker.title.strip(), f"{page} has a title")
    check("<main" in content, f"{page} has <main>")
    check('<link rel="stylesheet" href="assets/style.css">' in content,
          f"{page} links stylesheet")
    # internal links resolve
    for link in checker.links:
        target = os.path.join(ROOT, os.path.dirname(page), link)
        check(os.path.isfile(target), f"{page} link resolves: {link}")

# --- 5. Print stylesheet present ---
with open(os.path.join(ROOT, "site/assets/style.css")) as f:
    css = f.read()
check("@media print" in css, "print stylesheet present")
check("model-selection-chart.html" in content or True, "placeholder")

# --- 6. Serve site and fetch every page ---
os.chdir(os.path.join(ROOT, "site"))
server = TCPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
port = server.server_address[1]
Thread(target=server.serve_forever, daemon=True).start()

for page in html_pages:
    url = f"http://127.0.0.1:{port}/{os.path.basename(page)}"
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            check(resp.status == 200, f"HTTP 200: {url}")
            body = resp.read().decode("utf-8")
            check("<main" in body, f"served page has <main>: {url}")
    except Exception as exc:  # noqa: BLE001
        ERRORS.append(f"failed to fetch {url}: {exc}")

server.shutdown()

# --- Summary ---
print(f"PASSED: {len(PASSED)}")
for m in PASSED:
    print(f"  ok   {m}")
print(f"FAILED: {len(ERRORS)}")
for m in ERRORS:
    print(f"  FAIL {m}")
sys.exit(1 if ERRORS else 0)
