# Slidev talk

23 slides with 45 minutes of notes: hook 5m, Malaysian context 8m, stack 10m, controls 10m, live demo 7m, takeaways/Q&A 5m. The custom SVGs, CSS and fonts are local; no stock-image URLs or runtime font CDN. The speaker and event on slide 1 and the repository URL/QR on slide 22 are intentional placeholders.

## Prepare online

Node.js 22+ and npm:

```sh
cd slides
npm install
npm run check
npm run build
```

The first successful install creates a lockfile; retain it and use `npm ci` thereafter. This checkout's initial install/build could not complete in the restricted environment; see `../docs/verification.md`. Do not treat the static content checks as a successful Slidev build.

## Present locally

```sh
npm run dev -- --port 3030
```

Audience: <http://localhost:3030/1>. Presenter with notes and timing: <http://localhost:3030/presenter/1> (or press **P**). Use the second monitor for audience view. No `--remote` flag is needed for local presenter mode. Keep the prepared local server running when disconnecting Wi-Fi.

## Verify the real rendered deck

After installing dependencies and building:

```sh
# Download Chromium BEFORE the talk if not already installed.
npx playwright install chromium
# Keep npm run dev running in a separate terminal.
npm run verify:browser
```

The browser verifier visits all 23 pages, blocks external HTTP requests, checks image loads, catches console/page/Mermaid errors, verifies presenter notes and saves every slide to `.qa/`. Inspect those PNGs for clipping, spacing and readability; programmatic checks are only a first pass. `npm run export` creates `talk.pdf` once Chromium is installed. Rehearse the Mermaid slide offline because it renders in the browser, not just in Vite's build.

## Keep code examples synchronized

All five highlighted blocks are verbatim contiguous excerpts from `../demo`. The manifest `snippets.json` records source paths and line ranges. `npm run check` compares every block with its actual source, checks local SVG XML, enforces at most 50 visible words and under 12 code lines per slide, and verifies notes/timing.

The authoring source `../scripts/create_deck.py` regenerates the entire `slides.md` and its excerpt manifest. Edit that source if you want to regenerate. If you edit `slides.md` directly, do not regenerate without transferring those edits. There are Mermaid architecture and human-review flows, plus bento, illustration, timeline, big-number and source-code layouts.

The deck distinguishes implemented lexical RAG from a future pgvector/local-embedding upgrade; draft-only behaviour from a production authenticated review workflow; tamper evidence from administrator-proof immutability; and current law/guidance from the proposed AI Governance Bill. The primary source ledger is in `../docs/source-ledger.md`.
