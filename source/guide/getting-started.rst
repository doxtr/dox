***************
Getting Started
***************

This guide explains what Doxtr is, how the **Doxtr Reactor** container runtime
is structured, and how to build HTML, dual light/dark PDFs, EPUB3 books, and
query the built-in smart full-text search engine.

What is Doxtr?
==============

Doxtr layers four capabilities cleanly over standard Sphinx:

1. **Universal Theming & Brand Orchestration** (``doxtr-theme-core``,
   ``doxtr-theme-aubergine``, ``doxtr-theme-grid``, ``doxtr-theme-lcars``,
   ``doxtr-theme-hslu``, ``doxtr-theme-solarized``): Define light/dark
   semantic palettes, typography, ``.. stylebox::`` callouts, and AI authoring
   guidance in one central ``ThemeSpec`` and render HTML, LuaLaTeX PDF, and
   EPUB3 consistently. Setting ``html_theme = "doxtr_atlas"`` auto-loads
   the Atlas HTML layout without any ``extensions`` entry (see :doc:`theming`),
   while Part IV (:doc:`../mastery/mastery`) explains how to build custom color
   themes and custom format layouts.
2. **Rich Domain Extensions**:

   - **Data & Planning**: ``doxtr-data-core`` (shared CSV/TSV/XLSX/XLSM/ODS/FODS/RST
     readers, period calendars, restricted AST queries), ``doxtr-smart-table``
     (computed formulas, interactive sorting/filtering, conditional light/dark
     tones, CSV/XLSX/ODS exports), ``doxtr-roadmap`` (PlantUML Gantt charts from
     CSV and spreadsheets), ``doxtr-secops`` (multi-team vulnerability/remediation
     tracker with Hub-and-Spoke CLI/TUI, scoped ``.xlsx`` round-trip, YAML asset
     catalog, and offline SAFe views), and ``doxtr-doto`` (synced RST/JSON task
     boards, RACI matrices, work-time/leave tracking, TUI, and Confluence output).
   - **Diagrams & Linking**: ``doxtr-d2`` (interactive HTML/SVG multi-board
     drill-down and static PDF/EPUB level-by-level expansion), ``doxtr-drawio``
     (multi-page/layer Draw.io export), ``sphinxcontrib.plantuml``,
     ``sphinx-diagrams``, and ``doxtr-xlink`` (cross-referenced link vaults,
     regex tag patterns, BibTeX generation, and VS Code snippet export).
   - **Publishing**: ``doxtr-music`` (ChordPro, MusicXML, ABC notation, and
     transposition across HTML/PDF/EPUB) and ``doxtr-prez`` (embedded Reveal.js
     HTML presentations with fullscreen deep-linking, interactive diagram
     layer-zoom, LuaLaTeX Beamer PDFs, EPUB3 cards, and Confluence flattening).
3. **Slicing, Exporters, CLI & AI Tooling**: Extract curated HTML/PDF/EPUB3
   excerpts or standalone Sphinx projects (``doxtr-slice``,
   :doc:`../extensions/slice/slice`), export documentation trees to Hugo
   (``doxtr-hugo``), AsciiDoc/Antora (``doxtr-asciidoc``), Confluence
   (``sphinxcontrib-confluencebuilder``), or fail-closed dual-store ChromaDB RAG
   indices (``doxtr-rag``), and orchestrate release/test/preview/serve/slice
   pipelines with ``doxtr-cli`` (:doc:`../extensions/cli/cli`).
4. **Doxtr Reactor Container** (``doxtr/reactor:0.1.32``): Pre-packages Python,
   Sphinx 9, full TeX Live with LuaLaTeX, Ubuntu/Lato/Spectral/IBM Plex fonts,
   PlantUML, D2, Draw.io + Xvfb, Hugo, Pandoc, Chromium, and Node.js in a single
   reproducible image.

Installation & Container Workflow
=================================

Run builds directly inside the ``doxtr/reactor:0.1.32`` container or locally in
a Python virtual environment:

.. code-block:: bash

   alias dx='podman run --rm -it -v "$(pwd):/workspaces" doxtr/reactor:0.1.32'
   pip install doxtr-theme-aubergine doxtr-html-layout-atlas \
       doxtr-pdf-layout-atlas doxtr-epub-layout-atlas doxtr-cli

Repository Conventions
----------------------

Doxtr extension repositories use a twin-directory layout:

- ``<project>-dev/``: Active private development repository containing tests,
  tooling, and local scripts.
- ``<project>-dev/master-repo/``: Git-ignored clean checkout of the public
  package without internal AI agent configuration artifacts.

End-user documentation projects such as ``dox`` live directly in a standard
single Sphinx repository.

Building HTML, Dual Light/Dark PDFs, and EPUB3
==============================================

In a Doxtr project configured with ``doxtr.toml``, ``doxtr_theme_aubergine``,
``html_theme = 'doxtr_atlas'``, and ``epub_theme = 'doxtr_epub_atlas'``,
``doxtr-cli`` is the single entry point for local and CI builds:

.. code-block:: bash

   # Build everything cleanly, bundle downloads + artifacts.json, and verify all outputs
   doxtr build --clean --verify

   # Build an isolated curated slice excerpt -> build/slices/diagrams-primer/
   doxtr build --slice diagrams-primer --clean --verify

   # Build HTML with live light/dark CSS tokens and smart search index
   doxtr build html

   # Build BOTH light and dark PDFs -> build/latex/doxtr-light.pdf & doxtr-dark.pdf
   doxtr build pdf

   # Build adaptive, light, and dark EPUB3 -> build/epub/*.epub
   doxtr build epub

   # Re-bundle downloads, verify outputs, serve locally, or orchestrate a release
   doxtr bundle
   doxtr verify
   doxtr serve --project-dir . --watch
   doxtr release --dry-run

You can also target a single PDF, EPUB, or Sphinx builder during fast iteration:

.. code-block:: bash

   doxtr build pdf-light
   doxtr build pdf-dark
   doxtr build epub-auto
   doxtr build epub-light
   doxtr build epub-dark
   doxtr build --builder hugo
   doxtr clean

.. stylebox:: tip
   :title: Visual Verification Tip
   :tone: info

   Press ``t`` (or click the ``◐`` header button) to toggle light and dark mode
   live in any browser, press ``/`` (or ``Ctrl+K`` / ``Cmd+K``) to open the
   smart search modal, and press ``Cmd+/`` (or ``Ctrl+/``) from any page to open
   the site-wide XLink bookmark search.

Smart Search Engine (Atlas)
===========================

``doxtr-html-layout-atlas`` compiles a build-time positional inverted index
(``_static/doxtr-search-index.json`` and ``_static/doxtr-search-index.js``) and
ships a zero-dependency client engine that supports German/diacritic orthography
folding and rich proximity & boolean query operators.

Diacritic & Orthography Folding
-------------------------------

Tokens are folded both by stripping combining marks and by expanding German
umlaut digraphs (and ``ß`` to ``ss``). For example, documenting European
cultural heritage:

   Der König besuchte ein altes Café an der Schlossstraße.

Matches seamlessly whether you search for ``konig``, ``koenig``, ``König``,
``schlossstrasse``, or ``cafe``.

Proximity & Boolean Operators
-----------------------------

Use proximity operators (``NEAR/n``, ``NEAR``, ``BEFORE/n``,
``AFTER/n``) alongside boolean combinators, wildcards (``*``, ``?``), exact
phrases (``"..."``), and field prefixes (``title:``, ``heading:``, ``body:``).

For instance, consider this brewing note:

   Traditional wheat beer across southern Germany uses pure regional malt.

Searching ``beer NEAR/5 Germany`` or ``beer BEFORE/5 Germany`` matches this
sentence immediately, whereas unrelated pages where ``beer`` and ``Germany``
appear more than five words apart are excluded.

.. list-table:: Smart Search Syntax Reference
   :header-rows: 1
   :widths: 30 70

   * - Query Example
     - Behaviour
   * - ``konig`` / ``koenig``
     - Matches ``König`` (orthography & umlaut folding)
   * - ``strasse`` / ``cafe``
     - Matches ``Straße`` and ``Café``
   * - ``beer NEAR/5 Germany``
     - Words within 5 positions in either order (``NEAR`` defaults to 10)
   * - ``beer BEFORE/4 Germany``
     - First term precedes second within 4 tokens (``AFTER/n`` reverses order)
   * - ``"dark mode" AND -legacy``
     - Exact adjacent phrase excluding documents containing ``legacy``
   * - ``title:theming brew*``
     - Prefix wildcard combined with title-field scoping
