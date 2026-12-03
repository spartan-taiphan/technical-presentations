# technical_presentation

One repo for every technical-sharing deck. The engine (styles, fonts, Reveal.js, diagram animations) is shared, and each talk is a folder of small HTML files, one per part. No build step, everything vendored, works offline.

```
technical_presentation/
├── README.md
├── tools/check_slides.py            checks every talk (notes, ids, colours, text length)
└── site/                            what gets served and deployed
    ├── index.html                   list of talks
    ├── engine/                      shared by every talk; don't copy it
    │   ├── css/deck.css             colour tokens (dark default, light override), layouts, diagrams
    │   ├── js/deck.js               slide loader, theme, footers, animated diagrams, Deck.audit()
    │   ├── icons.svg                icon sprite, inserted into every talk
    │   ├── fonts/                   IBM Plex Sans and Mono
    │   └── vendor/reveal.js/        reveal.js with the notes and highlight plugins
    └── talks/
        ├── _template/               copy this to start a talk
        └── swift-modules/           Swift modules & Package.swift
            ├── index.html           title + the list of slide files
            └── slides/
                ├── 00-opening.html
                ├── 01-modules.html
                ├── 02-access-control.html
                ├── 03-splitting-an-app.html
                ├── 04-package-swift.html
                └── 05-closing.html
```

## Run it

Serve `site/` over HTTP. The slide files are loaded with `fetch`, so opening `index.html` from disk does not work.

```bash
make serve
```

Then open <http://localhost:8011> and pick a talk. `make serve` runs `tools/serve.py`, which turns browser caching off, so every reload shows your latest edit. With plain `python3 -m http.server` the browser can keep an old `deck.css` and an edit seems to do nothing.

When you change `engine/`, also bump the `?v=` on the `deck.css` and `deck.js` links in each talk's `index.html`, so the deployed site drops its cached copy.

| Key | Action |
|---|---|
| `→` `Space` / `←` | Next / previous slide or step |
| `S` | Speaker view: notes, timer, next slide |
| `T` | Switch between the dark (default) and light theme. The choice is remembered. |
| `F` | Full screen |
| `O` | Overview of all slides |

Animated diagrams: click one to pause it; replay and resume buttons show while it is paused.

## Add a new talk

1. Copy `site/talks/_template/` to `site/talks/<talk-name>/`.
2. In its `index.html`, set the `<title>` and list the slide files in `data-slides`, in the order they play. `data-brand` sets the footer text.
3. Write the slides in `slides/`, one file per part (`00-opening.html`, `01-….html`, …). Copy any slide whose layout you need from another talk.
4. Add a link to the talk in `site/index.html`.
5. Run the checks below.

## Slide rules

Every slide uses the same frame: `<section class="l-…" data-section="Part N · …">` with `header.s-head` (eyebrow + `h2`), `div.s-body`, and `aside.notes`.

- Layouts: `l-cover`, `l-agenda` (`agenda is-five` for five blocks), `l-part`, `l-cards`, `l-two-col`, `l-figure` (+ `is-stacked`), `l-table`, `l-code` (+ `is-dense`), `l-closing`.
- Colours, sizes and radii come from the tokens in `engine/css/deck.css`. No `style="..."` and no colour values in slides; inside SVG use the `.dg` classes.
- Code blocks: `class="swift"`, `"kotlin"`, `"yaml"`, `"json"`, `"sql"`, `"plaintext"`. Swift and Kotlin also get call, type and constant colours from `deck.js`.
- Animated diagrams: inline `<svg class="dg dg-anim">`; see the comment above `dgStart` in `deck.js`. Ids are page-wide across all files of a talk, so prefix them per diagram (`cr-`, `ly-`, …).
- Speaker notes, in Vietnamese, two parts:

```html
<aside class="notes">
  <h4>Dàn ý</h4>
  <ul><li>⏱ 2 phút</li><li>…</li></ul>
  <h4>Full note</h4>
  <p>…</p>
</aside>
```

## Check

```bash
python3 tools/check_slides.py
```

Or one talk: `python3 tools/check_slides.py swift-modules`. Then open the talk in a browser and run `Deck.audit()` in the console: it lists any overflow, code wider than its box, or content reaching the footer, and must return `[]`.

## Deploy

`.github/workflows/pages.yml` publishes `site/` to GitHub Pages on every push to `main`.

To publish without a new commit, start a fresh run:

```bash
make deploy
```

Don't use "Re-run jobs" on an old run: every attempt uploads `site/` again into the same run, and the deploy step then fails with "Multiple artifacts named github-pages".

Shortcuts: `make serve` (local server on port 8011), `make check` (runs `tools/check_slides.py`).
