# STATUS — Ollama Models: A Beginner's Manual

## What was built

A beginner manual for finding, installing, and running Ollama models on any computer, written plain-English, step by step, for Dylan Asdale / Asdale Dynamics, LLC. Tone is warm and friendly ("like a friend would"), never condescending.

- `docs/` — the manual in Markdown (7 pages):
  - `index.md` — overview, who it's for, 30-second quick start, credit
  - `what-is-ollama.md` — what Ollama is, why local models matter, what you need
  - `finding-models.md` — browsing ollama.com/library without an account
  - `installing-models.md` — install Ollama, `ollama pull`, verify with `ollama list`
  - `running-models.md` — `ollama run`, useful commands, try-it-out prompts
  - `model-selection-chart.md` — printable model-selection chart (9 models, size/RAM/use cases)
  - `faq.md` — common questions (no account, no keys, offline, privacy, not medical advice)
- `site/` — a static HTML version of the same manual (7 pages + shared CSS)
  - `site/assets/style.css` — includes `@media print` styles that hide navigation so the chart prints cleanly
- `README.md` — project overview, audience, what's inside, how to use, quick start, credit, license
- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`
- `verify.py` — verification script
- `STATUS.md` — this file

No account, no API keys, no secrets. No `.github/workflows` files. No personal data.

## How to run it

Open any file in `site/` in a web browser — no build step, no local server required:

```
site/index.html
```

To read the printable chart, open `site/model-selection-chart.html` and use your browser's Print command; navigation and headers hide automatically when printed.

The Markdown source lives in `docs/` and mirrors the HTML.

## Verification results

Ran `python3 verify.py` (118 checks): **118 passed, 0 failed**.

Verified:
- All expected files exist (LICENSE, README.md, 7 docs, 7 HTML pages, CSS, verify.py)
- `LICENSE` contains the exact line `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` credits Asdale Dynamics, LLC
- Every HTML page has a `<title>`, `<main>`, and a stylesheet link
- Every internal link resolves to an existing file
- Every HTML page serves with HTTP 200 from a local server and contains `<main>`
- Print (`@media print`) stylesheet present
- Ollama CLI present: `ollama version is 0.40.14`; `ollama list` works (pre-loaded models: nomic-embed-text, qwen3.5:4b, qwen3.5:4b-64k, granite4.2:3b)

## Known gaps

- Ollama `pull`/`run` could not be end-to-end tested in this sandbox: the model registry storage (Cloudflare R2) resolves to a non-public IP, so downloads fail at the network layer. This is an environment limitation, not a defect in the manual. The documented commands (`ollama pull <name>`, `ollama run <name>`, `ollama list`, `ollama rm`, `ollama ps`) are the real Ollama CLI commands.
- The manual uses example model names (e.g., `qwen3:4b`); users should substitute actual names from ollama.com/library.
- No automated spellcheck or Markdown-to-HTML build pipeline; docs and HTML are hand-maintained mirrors.
