*******
Theming
*******

Doxtr separates visual identity (palettes, typography, guidance) from output
format renderers so one central configuration drives HTML, LuaLaTeX PDF, and
EPUB (plus future builders like Swift) consistently.

Architecture Overview
=====================

.. code-block:: text

   Brand Spec (e.g. doxtr-theme-aubergine / user ThemeSpec)
        │
        ▼
   doxtr-theme-core  ──► dd: color DSL, WCAG AA contrast, light/dark tokens,
        │                 fonts, .. stylebox:: directive, AI style guidance
        ├──► HTML Renderer:  doxtr-html-theme-aubergine  (fallback: doxtr-html-theme-core)
        ├──► PDF Renderer:   doxtr-pdf-theme-aubergine   (fallback: doxtr-pdf-theme-core)
        ├──► EPUB Renderer:  doxtr-epub-theme-aubergine  (fallback: doxtr-epub-theme-core)
        └──► Custom Override: doxtr-*-theme-user

When ``doxtr_theme_aubergine`` is listed in ``extensions``, it registers the
Aubergine specification and automatically loads available HTML, PDF, and EPUB
Aubergine renderers. Setting ``doxtr_autoload_renderers = False`` falls back to
the ``-core`` renderers while retaining Aubergine colors and Ubuntu fonts.

Central Theme Core (``doxtr-theme-core``)
=========================================

``doxtr-theme-core`` provides the shared foundation:

- **Semantic Palettes (Light & Dark)**: ``primary``, ``secondary``, ``accent``,
  ``info``, ``success``, ``warning``, ``danger``, ``page``, ``text``,
  ``text_muted``, ``surface``, ``surface_alt``, and ``border``.
- **``dd:`` Color DSL**: Expressions such as ``dd:primary``,
  ``dd:primary:lighten:20``, ``dd:secondary:darken:15``, and WCAG-guaranteed
  ``dd:primary:contrast:fg:page`` resolve dynamically for the active scheme.
- **CSS Custom Properties**: Emits ``--dd-*`` variables with modern
  ``light-dark()``, OS preference fallback, and persistent toggle selectors.
- **Shared Fonts & Dark File Swap**: Discovers and embeds font families, and
  swaps ``name_dark.<ext>`` artwork automatically when dark mode is active.

Universal Callout Boxes (``.. stylebox::``)
-------------------------------------------

Use ``.. stylebox::`` for portable callout boxes across HTML, LaTeX/PDF, and
Confluence:

.. code-block:: rst

   .. stylebox:: architecture-note
      :title: Cross-Builder Portability
      :tone: success

      Styleboxes automatically receive semantic Aubergine colors in HTML, PDF,
      and Confluence outputs.

.. stylebox:: architecture-note
   :title: Cross-Builder Portability
   :tone: success

   Styleboxes automatically receive semantic Aubergine colors in HTML, PDF,
   and Confluence outputs.

Aubergine Default Theme Suite
=============================

The official default suite balances deep black ink, cobalt blue links, warm
orange highlights, and rich aubergine violet across light (``#FFFFFF``) and dark
(``#111015``) surfaces, paired with the Ubuntu / Ubuntu Sans / Ubuntu Mono font
family.

Loading Themes
==============

Doxtr supports three ways to activate themes in ``conf.py`` depending on which
output formats you build:

1. **Auto-Loading HTML or EPUB (like ``pydata_sphinx_theme``)**

   HTML and EPUB themes register Sphinx ``sphinx.html_themes`` entry points, so
   no ``extensions`` entry is required when you only need HTML or EPUB:

   .. code-block:: python

      # HTML only (aliases: "doxtr_aubergine", "doxtr_html_theme_aubergine", "aubergine")
      html_theme = "doxtr_aubergine"

      # Or EPUB only (aliases: "doxtr_epub_aubergine", "doxtr_epub_theme_aubergine")
      epub_theme = "doxtr_epub_aubergine"

      # Or minimal Core HTML / Core EPUB
      # html_theme = "doxtr_core"       # alias: "doxtr_html_theme_core"
      # epub_theme = "doxtr_epub_core"  # alias: "doxtr_epub_theme_core"

   Setting ``html_theme = "doxtr_aubergine"`` automatically activates the
   Aubergine color palette and typography for HTML without pulling in PDF or EPUB
   renderers.

2. **Full Multi-Format Orchestration (HTML + PDF + EPUB)**

   Sphinx only has native theme entry points for HTML and EPUB (there is no
   built-in ``latex_theme`` setting in Sphinx). Whenever you build LaTeX/PDF
   alongside HTML and EPUB from a single unified suite, enable the brand
   orchestrator in ``extensions``:

   .. code-block:: python

      extensions = ["doxtr_theme_aubergine"]

   ``doxtr_theme_aubergine`` registers the Aubergine brand spec and autoloads the
   installed HTML, PDF, and EPUB Aubergine renderers (setting ``html_theme`` and
   ``epub_theme`` automatically when you leave them at Sphinx defaults).

3. **Standalone PDF Loading**

   Load a PDF renderer directly when you only want LuaLaTeX PDF theming (or when
   pairing it with another HTML/EPUB theme):

   .. code-block:: python

      extensions = ["doxtr_pdf_theme_aubergine"]  # or ["doxtr_pdf_theme_core"]

Mixing and Matching Themes per Output Format
============================================

Because HTML, PDF, and EPUB renderers only activate on their matching builder
and active Sphinx theme, you can freely combine different themes per output
format in the same ``conf.py``:

- **Third-Party HTML (e.g. ``pydata_sphinx_theme``) + Aubergine PDF**

  .. code-block:: python

     extensions = ["doxtr_pdf_theme_aubergine"]
     html_theme = "pydata_sphinx_theme"

  HTML output renders cleanly with PyData without importing any Doxtr HTML
  stylesheets or scripts, while ``make latexpdf`` renders with Aubergine PDF
  styling.

- **Aubergine HTML + Minimal Core PDF (or Core EPUB)**

  .. code-block:: python

     extensions = ["doxtr_pdf_theme_core"]
     html_theme = "doxtr_aubergine"
     epub_theme = "doxtr_epub_core"

- **Per-Format Overrides on Top of ``doxtr_theme_aubergine``**

  Use ``html_theme``, ``epub_theme``, or the ``doxtr_*_renderer`` settings (set a
  format to ``"none"`` to skip Doxtr for that target, or disable all autoloading
  with ``doxtr_autoload_renderers = False``):

  .. code-block:: python

     extensions = ["doxtr_theme_aubergine"]
     doxtr_pdf_renderer = "doxtr_pdf_theme_core"   # Core PDF structure
     doxtr_epub_renderer = "none"                  # keep plain Sphinx EPUB
     html_theme = "pydata_sphinx_theme"            # third-party HTML

Sharing One Color Theme Across Different Layout Themes
======================================================

Because color palettes, dark-mode resolution, WCAG contrast checks, and fonts
live in ``doxtr-theme-core``, two completely different layout themes (such as
``doxtr_core`` HTML and ``doxtr_pdf_theme_aubergine`` PDF) can share the exact
same color theme:

- **Shared Aubergine Palette Across Mixed Layouts**

  .. code-block:: python

     # Uses Aubergine light/dark colors across every format, but renders HTML with
     # the clean Core HTML chrome and PDF with the full Aubergine LaTeX layout:
     extensions = ["doxtr_theme_aubergine"]
     html_theme = "doxtr_core"
     epub_theme = "doxtr_epub_core"

  Or keep Aubergine HTML chrome while switching PDF to the Core LaTeX layout in
  Aubergine colors:

  .. code-block:: python

     extensions = ["doxtr_theme_aubergine", "doxtr_pdf_theme_core"]

- **Shared Inline Custom Palette Across Mixed Layouts**

  Configure ``doxtr_semantic_palette`` once in ``conf.py`` and pick any mix of
  Doxtr HTML, PDF, and EPUB layout themes:

  .. code-block:: python

     extensions = ["doxtr_pdf_theme_aubergine"]
     html_theme = "doxtr_core"
     epub_theme = "doxtr_epub_core"

     doxtr_semantic_palette = {
         "primary": "#0F4C81",
         "secondary": "#0E7490",
         "accent": "#EA580C",
         "dark": {
             "primary": "#93C5FD",
             "secondary": "#67E8F9",
             "accent": "#FB923C",
             "page": "#0F172A",
         },
     }

  ``doxtr-core`` (HTML), ``doxtr_epub_core`` (EPUB), and
  ``doxtr_pdf_theme_aubergine`` (LuaLaTeX PDF) all resolve their headings, links,
  admonitions, syntax highlighting, and covers from the same `#0F4C81` /
  `#93C5FD` palette.

- **Shared Custom ``ThemeSpec`` Brand Extension**

  For reusable company branding across repositories, register a ``ThemeSpec``
  extension once and pair it with any combination of layout renderers (see
  :doc:`extending`):

  .. code-block:: python

     extensions = ["my_acme_brand", "doxtr_html_theme_aubergine", "doxtr_pdf_theme_core"]

HTML Theme (``doxtr-html-theme-aubergine``)
-------------------------------------------

Inheriting ``doxtr_core`` (``doxtr-html-theme-core``), ``doxtr_aubergine`` adds
a PyData-inspired three-column reading layout, top navigation bar, persistent
light/dark toggle (zero FOUC), accessible copy-code controls, CSS scrollspy TOC,
and the DevonTHINK-capable smart search modal.

PDF Theme (``doxtr-pdf-theme-aubergine``)
-----------------------------------------

Built on ``doxtr-pdf-theme-core`` and ``doxtr-theme-aubergine``, every chapter
header, admonition, code block, table, sidebar, and container resolves against
``dd:`` expressions so both ``doxtr_color_scheme = 'light'`` and
``doxtr_color_scheme = 'dark'`` compile cleanly through LuaLaTeX.

EPUB Theme (``doxtr-epub-theme-aubergine``)
-------------------------------------------

Inheriting ``doxtr_epub_core`` (``doxtr-epub-theme-core``),
``doxtr_epub_aubergine`` generates EPUB3-compatible hex CSS variables,
WCAG-checked Pygments rules, light/dark image pairs, and branded SVG covers
across ``light``, ``dark``, and ``auto`` color schemes.

Using Custom ``-user`` Renderers
================================

If you supply your own Sphinx extension named ``doxtr_html_theme_user``,
``doxtr_pdf_theme_user``, or ``doxtr_epub_theme_user`` (or set
``doxtr_html_renderer`` / ``doxtr_pdf_renderer`` / ``doxtr_epub_renderer`` in
``conf.py``), ``doxtr-theme-core`` keeps your custom layout/container renderer
active while automatically injecting the active brand's light/dark palettes,
``--dd-*`` CSS tokens, and fonts.
