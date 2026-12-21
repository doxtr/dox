.. Doxtr Documentation master file

###################
Doxtr Documentation
###################

Welcome to **Doxtr** — an integrated documentation framework built on top of
`Sphinx <https://www.sphinx-doc.org/>`_.  Doxtr combines a unified multi-target
theming engine (with built-in **Aubergine**, **Grid**, **LCARS**, **Solarized**,
and **Core** themes), visual diagram pipelines (D2 multi-board, Draw.io,
PlantUML), structured tables, roadmaps, and security remediation tracking
(``doxtr-data-core``, ``doxtr-smart-table``, ``doxtr-roadmap``,
``doxtr-secops``), synced task management (``doxtr-doto``), cross-linking
(``doxtr-xlink``), sheet-music engraving (``doxtr-music``), embedded and Beamer
presentations (``doxtr-prez``), Hugo, AsciiDoc, and
Confluence exporters, curated document/section slicing (``doxtr-slice``),
fail-closed RAG indexing, a project orchestration CLI (``doxtr-cli``), and
containerised builds in ``doxtr/reactor``.

.. only:: html and not epub

   .. rubric:: Offline & Printable Editions

   Every build deploys the complete documentation in HTML, light/dark LuaLaTeX
   PDF, and adaptive/themed EPUB3 formats.

   .. raw:: html

      <div class="dox-download-grid" role="region" aria-label="Downloadable documentation formats">
        <a class="dox-download-card" href="_static/downloads/doxtr-light.pdf" download>
          <span class="dox-download-badge">PDF</span>
          <strong>Light Edition</strong>
          <span class="dox-download-meta">Aubergine print &amp; daylight reading (LuaLaTeX)</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxtr-dark.pdf" download>
          <span class="dox-download-badge">PDF</span>
          <strong>Dark Edition</strong>
          <span class="dox-download-meta">Obsidian-aubergine low-glare reading (LuaLaTeX)</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxtr.epub" download>
          <span class="dox-download-badge">EPUB3</span>
          <strong>Adaptive Edition</strong>
          <span class="dox-download-meta">Auto light/dark e-reader package (EPUB3)</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxtr-light.epub" download>
          <span class="dox-download-badge">EPUB3</span>
          <strong>Light Edition</strong>
          <span class="dox-download-meta">Explicit light EPUB3 palette &amp; artwork</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxtr-dark.epub" download>
          <span class="dox-download-badge">EPUB3</span>
          <strong>Dark Edition</strong>
          <span class="dox-download-meta">Explicit dark EPUB3 palette &amp; artwork</span>
        </a>
        <a class="dox-download-card dox-download-card-meta" href="_static/downloads/artifacts.json" download>
          <span class="dox-download-badge">JSON</span>
          <strong>Checksums Manifest</strong>
          <span class="dox-download-meta">SHA-256 digests, build commit, and file sizes</span>
        </a>
      </div>

.. rubric:: Quick Start

Inside the ``doxtr/reactor:0.1.31`` container, use ``doxtr-cli`` (driven by
:file:`doxtr.toml`) to build, verify, bundle, and serve the HTML site, dual
light/dark PDFs, and EPUB3 editions from any Doxtr project:

.. code-block:: bash

   doxtr build --clean --verify   # HTML + light/dark PDFs + auto/light/dark EPUBs + verified bundle
   doxtr build html               # HTML output only -> build/html/
   doxtr build pdf                # Light/dark PDFs -> build/latex/
   doxtr build epub               # Adaptive/light/dark EPUB3 -> build/epub/
   doxtr serve --watch            # Serve locally via nginx or multi-version Python server

See :doc:`guide/getting-started` for container setup, build targets, and the
Aubergine smart search language, :doc:`guide/theming` for configuring built-in
themes, :doc:`extensions/extensions` for the complete extension catalog, and
:doc:`mastery/mastery` to build custom color themes or custom layout theme cores.

.. toctree::
   :maxdepth: 5

   guide/guide
   basics/basics
   extensions/extensions
   mastery/mastery
