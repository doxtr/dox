# Doxtr Documentation (`dox`)

**Live Documentation Site (HTML + Downloads):** https://doxtr.github.io/dox/

End-user documentation for the **Doxtr** ecosystem, styled with the **Aubergine** theme suite (`doxtr-theme-aubergine`) and built continuously on every push to `main` via GitHub Actions inside the latest released `doxtr/reactor` container (currently `0.1.25`).

## Direct Artifact Downloads

All offline editions are built alongside the HTML site and deployed to GitHub Pages:

- **HTML Documentation:** https://doxtr.github.io/dox/
- **PDF (Light Edition):** https://doxtr.github.io/dox/_static/downloads/doxtr-light.pdf
- **PDF (Dark Edition):** https://doxtr.github.io/dox/_static/downloads/doxtr-dark.pdf
- **EPUB3 (Adaptive Auto):** https://doxtr.github.io/dox/_static/downloads/doxtr.epub
- **EPUB3 (Light Edition):** https://doxtr.github.io/dox/_static/downloads/doxtr-light.epub
- **EPUB3 (Dark Edition):** https://doxtr.github.io/dox/_static/downloads/doxtr-dark.epub
- **Artifacts Checksums Manifest:** https://doxtr.github.io/dox/_static/downloads/artifacts.json

## Documentation Structure

1. **Part I — Doxtr Guide**: Introduction, container setup (`doxtr/reactor:0.1.25`), building HTML/PDF/EPUB, Aubergine smart search, theme configuration, and extension hooks.
2. **Part II — Basic Elements**: reStructuredText fundamentals (typography, sectioning, tables, lists, admonitions, containers, images, todos, code blocks).
3. **Part III — Extensions**: Complete reference and live examples for `doxtr-cli`, `doxtr-slice`, `doxtr-xlink`, `doxtr-data-core`, `doxtr-roadmap`, `doxtr-smart-table`, `doxtr-secops`, `doxtr-doto`, PDF theming, diagrams (`doxtr-d2`, `doxtr-drawio`, PlantUML, `sphinx-diagrams`), `doxtr-music`, `doxtr-prez`, `doxtr-hugo`, `doxtr-rag`, `doxtr-asciidoc`, `sphinx-needs`, HTTP/OpenAPI, and icons.
4. **Part IV — Mastery**: Complete guide to custom theming — separating color/font/brand `ThemeSpec` packages from HTML, LuaLaTeX PDF, and EPUB3 layout theme cores.

## Building Locally

Run builds inside `doxtr/reactor:0.1.25` using `doxtr-cli` (configured via `doxtr.toml`):

```bash
doxtr build --clean --verify   # Clean build of HTML, PDFs, EPUBs, downloads bundle, and verification
doxtr build --slice diagrams-primer --clean --verify  # Isolated curated slice build -> build/slices/diagrams-primer/
doxtr build html               # -> build/html/
doxtr build pdf                # -> build/latex/doxtr-light.pdf & doxtr-dark.pdf
doxtr build epub               # -> build/epub/doxtr*.epub (auto, light, dark)
doxtr bundle                   # Re-bundle PDFs/EPUBs into build/html/_static/downloads/ + artifacts.json
doxtr verify                   # Verify HTML, bundled fonts, PDFs, EPUB3 XML, and SHA-256 manifest
doxtr clean                    # Remove build/
```

Serve the built documentation locally with `doxtr-cli`:

```bash
doxtr serve --project-dir . --watch
```
