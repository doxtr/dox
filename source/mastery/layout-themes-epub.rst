******************************************************
Creating an EPUB3 Layout Theme Core (& Future Targets)
******************************************************

An **EPUB3 format layout** (such as ``doxtr-epub-layout-atlas`` or a
custom ``doxtr-epub-layout-user``) styles reflowable e-books across desktop and
mobile e-readers while inheriting static-hex token compilation, Apple Books dark
mode selectors, WCAG-checked Pygments highlighting, font embedding, SVG cover
generation, and ``_dark`` image adaptation from ``doxtr-epub-layout-core``.

EPUB3 Constraints Handled by ``doxtr-epub-layout-core``
=======================================================

E-readers (including Apple Books, Calibre, Kindle Previewer, and Foliate) impose
stricter rules than web browsers:

- **Zero JavaScript**: ``doxtr-epub-layout-core`` never loads ``doxtr-core.js``
  or ``doxtr-search.js``. Dark/light switching uses pure CSS.
- **No CSS4 ``light-dark()`` or ``color-mix()``**: ``generate_epub_tokens_css``
  emits explicit static hex ``--dd-*`` variables scoped to ``:root``,
  ``@media (prefers-color-scheme: dark)``, reader classes
  (``body.doxtr-scheme-dark``, ``html[data-theme="dark"]``), and standalone
  Apple Books selectors (``:root[__ibooks_internal_theme*="Night"]``, plus
  ``ibooks-dark-theme-use-custom-text-color`` on ``<html>``).
- **Clean links**: Sets ``epub_show_urls = "no"`` by default so e-readers do not
  append long inline bracketed URLs after links.
- **Self-contained fonts & SVG cover**: ``doxtr_epub_layout_core``
  automatically enables ``doxtr_epub_embed_fonts = True`` whenever the active
  theme bundles fonts (copying ``.ttf`` / ``.otf`` / ``.woff`` files into
  :file:`_static/fonts/`, emitting EPUB-safe ``@font-face`` rules, and
  omitting unsupported formats such as ``.woff2`` unless explicitly opted out),
  and ``doxtr_epub_auto_cover = True`` creates a WCAG AA verified 600×900 SVG
  cover.

Package Structure & Entry Points
================================

.. code-block:: text

   doxtr-epub-layout-serif/
   ├── pyproject.toml
   └── doxtr_epub_layout_serif/
       ├── __init__.py
       ├── theme.conf
       └── static/
           └── doxtr-epub-serif.css

.. code-block:: ini
   :caption: doxtr_epub_layout_serif/theme.conf

   [theme]
   inherit = doxtr_epub_core
   stylesheet = doxtr-epub-serif.css
   pygments_style = friendly
   pygments_dark_style = monokai

Declare **both** ``sphinx.html_themes`` and ``doxtr.layouts`` entry points in
:file:`pyproject.toml`:

.. code-block:: toml
   :caption: pyproject.toml

   [project.entry-points."sphinx.html_themes"]
   doxtr_epub_serif = "doxtr_epub_layout_serif"
   doxtr_epub_layout_serif = "doxtr_epub_layout_serif"

   [project.entry-points."doxtr.layouts"]
   epub_serif = "doxtr_epub_layout_serif"

   [tool.setuptools]
   include-package-data = true

   [tool.setuptools.package-data]
   doxtr_epub_layout_serif = ["theme.conf", "static/*"]

Writing the EPUB Extension & CSS
================================

Guard builder callbacks with ``_is_epub_builder(app)`` (checking
``builder.name.startswith("epub")`` and verifying ``THEME_DIR`` is in
``builder.theme.get_theme_dirs()``), and only inject default
``doxtr_epub_cover_style`` keys when not overridden by the user or a foreign
brand:

.. code-block:: python
   :caption: doxtr_epub_layout_serif/__init__.py

   from pathlib import Path
   from typing import Any

   from doxtr_theme_core import register_layout

   __version__ = "0.1.0"
   THEME_DIR = Path(__file__).resolve().parent

   register_layout("epub", "serif", "doxtr_epub_layout_serif", html_theme_name="doxtr_epub_serif")


   def _is_epub_builder(app: Any) -> bool:
       builder = getattr(app, "builder", None)
       if builder is None or not str(getattr(builder, "name", "") or "").lower().startswith("epub"):
           return False
       theme = getattr(builder, "theme", None)
       if theme is not None and hasattr(theme, "get_theme_dirs"):
           return THEME_DIR.resolve() in {Path(str(d)).resolve() for d in theme.get_theme_dirs()}
       return True


   def _on_builder_inited(app: Any) -> None:
       if _is_epub_builder(app):
           app.add_css_file("doxtr-epub-serif.css", priority=200)


   def setup(app: Any) -> dict[str, Any]:
       app.setup_extension("doxtr_epub_layout_core")
       app.add_html_theme("doxtr_epub_serif", str(THEME_DIR))
       app.add_html_theme("doxtr_epub_layout_serif", str(THEME_DIR))
       app.connect("builder-inited", _on_builder_inited, priority=100)
       return {"version": __version__, "parallel_read_safe": True, "parallel_write_safe": True}

In :file:`static/doxtr-epub-serif.css`, consume ``--dd-*`` variables with safe
static fallbacks (avoiding CSS4 functions such as ``light-dark()``):

.. code-block:: css
   :caption: doxtr_epub_layout_serif/static/doxtr-epub-serif.css

   body {
     background-color: var(--dd-bg, #ffffff);
     color: var(--dd-text, #111318);
     font-family: var(--dd-font-sans, Georgia, serif);
     line-height: 1.55;
   }

   h1 {
     color: var(--dd-primary, #183060);
     border-bottom: 2px solid var(--dd-accent, #1e3a8a);
   }

   div.admonition {
     background-color: var(--dd-surface, #f8fafc);
     border-left: 4px solid var(--dd-primary, #183060);
   }

Adding Future Target Cores (e.g. Swift)
=======================================

The same registry mechanism supports non-Sphinx native output targets such as a
future ``doxtr-swift-layout-core``:

1. Register the layout in ``doxtr_theme_core`` via
   ``register_layout("swift", "<layout>", "doxtr_swift_layout_<layout>")``.
2. Consume ``ThemeSpec.light``, ``ThemeSpec.dark``, ``ThemeSpec.fonts``, and
   ``ThemeSpec.swift_options`` to emit SwiftUI ``Color`` / ``Font`` asset
   catalogs or design tokens cleanly from the same single source of truth.
