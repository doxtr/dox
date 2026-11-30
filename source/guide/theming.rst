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
family:

.. code-block:: python

   extensions = ["doxtr_theme_aubergine"]
   html_theme = "doxtr_aubergine"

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
