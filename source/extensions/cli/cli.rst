.. _doxtr-cli-chapter:

*********
doxtr-cli
*********

``doxtr-cli`` installs the ``doxtr`` command-line tool for building, staging,
previewing, publishing, and serving Sphinx documentation projects across the
Doxtr ecosystem. It reads configuration from :file:`doxtr.toml` (or
``[tool.doxtr]`` in :file:`pyproject.toml`), manages dual light/dark PDF and
EPUB3 artifact bundling, captures theme previews, and publishes to Confluence.

Installation
============

.. code-block:: bash

   pip install doxtr-cli
   # With curated knowledge-base slicing support (doxtr build --slice):
   pip install "doxtr-cli[slice]"
   # With live-watch, Sphinx, and slicing dependencies:
   pip install "doxtr-cli[all]"

Commands Overview
=================

.. list-table:: ``doxtr`` Subcommands
   :header-rows: 1
   :widths: 22 78

   * - Command
     - Purpose
   * - ``doxtr build``
     - Non-interactive build orchestrator replacing Sphinx ``Makefile`` targets.
       Supports full-site builds (``doxtr build --clean --verify``), single/multi
       targets (``html``, ``pdf``, ``pdf-light``, ``pdf-dark``, ``epub``,
       ``epub-auto``, ``epub-light``, ``epub-dark``, ``bundle``, ``site``,
       ``all``), arbitrary ``--builder`` flags (e.g. ``hugo``, ``asciidoc``),
       curated knowledge-base slices via ``--slice <profile|path>``, and
       ``-D NAME=VALUE`` Sphinx defines.
   * - ``doxtr bundle``
     - Copies built PDFs and enabled EPUB3 variants into
       ``_static/downloads/``, writes ``.nojekyll``, and generates SHA-256
       ``artifacts.json``.
   * - ``doxtr verify``
     - Post-build check validating required HTML pages, ``.nojekyll``, bundled
       ``@font-face`` web fonts on disk and in CSS, PDF headers, EPUB3 XML &
       embedded fonts, and ``artifacts.json`` SHA-256 digests.
   * - ``doxtr clean``
     - Safely removes the resolved build directory (or only the isolated
       ``build/slices/<name>/`` directory when ``--slice <profile|path>`` is
       given) before or between builds.
   * - ``doxtr release``
     - Production build: light PDF, dark PDF, enabled EPUB3 variants, HTML site,
       bundled PDF/EPUB download artifacts + SHA-256 ``artifacts.json`` manifest,
       and optional Confluence release publish + PDF attachments. Protected by
       an interactive confirmation gate requiring literal ``yes`` + Enter
       (or ``--yes`` in unattended CI, or ``--dry-run``).
   * - ``doxtr test``
     - Staging build with Git metadata stamping
       (``<ver>+g<sha>.<branch>[-dirty] (<utc>)``), scheme-aware
       ``doxtr_draft`` PDF watermark (``--watermark`` /
       ``--watermark-text``), announcement-banner HTML output
       (``build/html-test``), enabled EPUB3 variants, bundled test downloads,
       and isolated ``[confluence.test]`` targeting.
   * - ``doxtr preview``
     - Theme preview generator producing draft-stamped light/dark PDFs (with
       margin-stamp verification and optional busy-page PNG rasterization via
       ``--pdf-pngs``), XML-validated EPUB3, and light/dark HTML & EPUB
       viewport screenshots via headless Chromium CDP.
   * - ``doxtr serve``
     - Serves built documentation (or a built slice's HTML output via
       ``--slice <profile|path>``) or live theme previews via either Reactor's
       ``nginx`` (``default.template``) or a pure-Python multi-version
       ``ThreadingHTTPServer`` supporting ``/versions.json``,
       ``/?scheme=dark|light``, ``--theme``, and ``--watch`` incremental
       rebuilds.
   * - ``doxtr info``
     - Prints resolved ``doxtr.toml`` configuration and current Git metadata
       (supports ``--json``).

Common Workflows
================

Local & CI Site Builds
----------------------

.. code-block:: bash

   # Inspect resolved configuration and Git metadata
   doxtr info --json

   # Full clean site build + download bundling + font/EPUB/checksum verification
   doxtr build --clean --verify

   # Fast granular builds or custom Sphinx builders
   doxtr build html
   doxtr build pdf-light epub-dark
   doxtr build --builder hugo
   doxtr verify
   doxtr clean

Curated Slice Builds (``--slice``)
----------------------------------

Install ``doxtr-cli[slice]`` (or ``doxtr-slice``) to build, clean, or serve
curated knowledge-base subsets in isolated ``build/slices/<name>/`` directories
without altering the full site build or leaking raw ``_sources/``:

.. code-block:: bash

   # Build HTML, light/dark PDF, EPUB3, downloads bundle, and verify for a slice profile
   doxtr build --slice diagrams-primer --clean --verify

   # Serve only the sliced HTML build locally with live rebuild watch
   doxtr serve --slice diagrams-primer --watch --port 8008

   # Clean only build/slices/diagrams-primer/
   doxtr clean --slice diagrams-primer

See :doc:`../slice/slice` for profile authoring, TUI curation, and standalone
Sphinx project export.

Production Release & Staging
----------------------------

.. code-block:: bash

   # Dry-run release plan without building or confirming
   doxtr release --dry-run

   # Execute full release (prompts for literal "yes", or pass --yes in CI)
   doxtr release --skip-confluence

   # Build staging test artifacts with draft watermark and announcement banner
   doxtr test --watermark

Theme Previews & Local Serving
------------------------------

Pair ``doxtr preview`` with the ``doxamples`` showcase project to capture side-by-side
light/dark PDF, HTML, and EPUB previews for custom color themes or layout theme cores:

.. code-block:: bash

   doxtr preview \
     --project-dir . \
     --theme-ext doxtr_theme_aubergine \
     --theme-name doxtr-theme-aubergine \
     --artifacts all \
     --pdf-pngs \
     --out-dir ./build/previews \
     --prefix doxamples-aubergine

   # Serve built HTML locally with live file watching
   doxtr serve --project-dir . --watch --port 8008

Configuration (``doxtr.toml``)
==============================

Place :file:`doxtr.toml` at your project root (or use ``[tool.doxtr]`` in
:file:`pyproject.toml`). Environment variables such as ``${DOXTR_CONFLUENCE_URL}``
are expanded automatically in Confluence fields.

.. code-block:: toml

   [project]
   name = "doxtr-docs"
   version = "0.2.0"
   source_dir = "source"
   build_dir = "build"
   latex_name = "doxtr"

   [html]
   theme = "doxtr_atlas"
   downloads_subdir = "_static/downloads"
   nojekyll = true

   [pdf]
   light = true
   dark = true
   light_filename = "doxtr-light.pdf"
   dark_filename = "doxtr-dark.pdf"
   copy_to_html_downloads = true

   [epub]
   enabled = true
   theme = "doxtr_epub_atlas"
   filename = "doxtr.epub"
   auto = true
   light = true
   dark = true
   light_filename = "doxtr-light.epub"
   dark_filename = "doxtr-dark.epub"
   copy_to_html_downloads = true
   validate_xml = true

   [verify]
   required_html_pages = ["index.html"]
   check_html_fonts = true
   check_epub_xml = true
   check_epub_fonts = true
   check_downloads = true
   min_html_font_urls = 12
   required_fonts = ["Ubuntu-Regular.ttf", "UbuntuMono-Regular.ttf"]

   [preview]
   page = "index"
   pdf_markers = []
   html_viewport_width = 1440
   html_viewport_height = 1800
   epub_viewport_width = 820
   epub_viewport_height = 1180
   device_scale_factor = 2.0

   [confluence.release]
   enabled = false
   space_key = "DOCS"
   parent_page = "Doxtr Documentation"
   server_url = "${DOXTR_CONFLUENCE_URL}"
   attach_pdfs = true

   [confluence.test]
   enabled = false
   space_key = "DOCSTEST"
   parent_page = "Sandbox Previews"
   server_url = "${DOXTR_CONFLUENCE_URL}"
   attach_pdfs = true
   page_title_prefix = "[TEST] "

   [serve]
   default_backend = "auto"   # auto | nginx | python
   port = 8008
   host = "0.0.0.0"
   versions_dir = "build/versions"
   nginx_template = "/workspaces/docs/reactor/default.template"

   [slices]
   directory = "slices"
   build_subdir = "slices"

Exit Codes
==========

.. list-table:: ``doxtr`` Exit Codes
   :header-rows: 1
   :widths: 15 85

   * - Code
     - Meaning
   * - ``0``
     - Success
   * - ``1``
     - Build/export failure or interactive confirmation declined
   * - ``2``
     - Invalid configuration or missing required external binary
   * - ``130``
     - Interrupted by user (``Ctrl-C`` / ``SIGINT``)
