********************************
Creating a Color & Brand Theme
********************************

You do **not** need to write Jinja templates, CSS layout rules, or LuaLaTeX
``tcolorbox`` macros to create a brand-new Doxtr theme. Because layout cores
consume only semantic tokens, fonts, and branding metadata, you can build a
complete multi-format light/dark theme solely by defining a palette and
typography configuration.

Two Ways to Author a Color Theme
================================

- **Option 1 — Project-local palette in ``conf.py``**: Best for a single
  documentation repository where you want custom colors and fonts on top of an
  existing layout such as Aubergine or Core.
- **Option 2 — Installable ``doxtr-theme-<brand>`` Python package**: Best for
  reusable corporate identities or open color schemes (modeled directly on
  ``doxtr-theme-solarized``), installable via ``pip`` and usable across HTML,
  LuaLaTeX PDF, and EPUB3.

Option 1: Inline Customization in ``conf.py``
=============================================

Set ``doxtr_semantic_palette``, ``doxtr_fonts``, ``doxtr_branding``, and
optionally ``doxtr_title_page`` / ``doxtr_parts`` directly in :file:`conf.py`:

.. code-block:: python
   :caption: conf.py — Custom Nord-inspired palette on Aubergine layouts

   extensions = ["doxtr_pdf_theme_aubergine"]
   html_theme = "doxtr_aubergine"
   epub_theme = "doxtr_epub_aubergine"

   doxtr_semantic_palette = {
       "primary": "#2E3440",
       "secondary": "#5E81AC",
       "accent": "#BF616A",
       "info": "#5E81AC",
       "success": "#A3BE8C",
       "warning": "#D08770",
       "danger": "#BF616A",
       "page": "#ECEFF4",
       "surface": "#E5E9F0",
       "surface_alt": "#D8DEE9",
       "text": "#2E3440",
       "text_muted": "#4C566A",
       "border": "#CBD5E1",
       "dark": {
           "primary": "#88C0D0",
           "secondary": "#81A1C1",
           "accent": "#EBCB8B",
           "page": "#2E3440",
           "surface": "#3B4252",
           "surface_alt": "#434C5E",
           "text": "#ECEFF4",
           "text_muted": "#D8DEE9",
           "border": "#4C566A",
       },
   }

``doxtr-theme-core`` validates every foreground/background contrast pair
against ``doxtr_wcag_level`` (default ``4.5``) and emits matching CSS tokens,
EPUB3 styles, and LuaLaTeX colors automatically.

Option 2: Building a Reusable ``doxtr-theme-<brand>`` Package
=============================================================

Follow the exact architecture of ``doxtr-theme-solarized`` to create a clean
color-and-typography package without touching layout geometry.

Package Structure
-----------------

.. code-block:: text

   doxtr-theme-acme/
   ├── pyproject.toml
   ├── README.md
   ├── doxtr_theme_acme/
   │   ├── __init__.py
   │   ├── assets/
   │   │   ├── acme_logo_light.png
   │   │   ├── acme_logo_dark.png
   │   │   └── acme_favicon.png
   │   └── fonts/                  # Optional bundled TTF/OTF fonts + OFL.txt
   └── tests/
       └── test_theme_acme.py

Step 1: Define Light & Dark ``ColorPalette`` Instances
------------------------------------------------------

Provide explicit ``light`` and ``dark`` palettes (or omit ``dark`` to let
``compute_dark_palette`` synthesize a dark variant automatically). Put any
named brand swatches inside ``extra`` so ``dd:<swatch>`` and ``--dd-<swatch>``
are available everywhere:

.. code-block:: python
   :caption: doxtr_theme_acme/__init__.py (Part 1 — Palettes & Fonts)

   from pathlib import Path
   from typing import Any

   from doxtr_theme_core import (
       BrandConfig,
       ColorPalette,
       FontSpec,
       ThemeSpec,
       register_brand_theme,
       register_renderer,
       setup_brand_theme,
   )

   __version__ = "0.1.0"
   PACKAGE_DIR = Path(__file__).resolve().parent
   ASSETS_DIR = PACKAGE_DIR / "assets"
   FONTS_DIR = PACKAGE_DIR / "fonts"

   ACME_LIGHT = ColorPalette(
       primary="#0F4C81",
       secondary="#0E7490",
       accent="#EA580C",
       info="#0284C7",
       success="#15803D",
       warning="#B45309",
       danger="#B91C1C",
       page="#FFFFFF",
       text="#0F172A",
       text_muted="#475569",
       surface="#F8FAFC",
       surface_alt="#EEF2F7",
       border="#CBD5E1",
       extra={"link": "#0F4C81", "code_bg": "#F1F5F9", "code_fg": "#1E293B"},
   )

   ACME_DARK = ColorPalette(
       primary="#93C5FD",
       secondary="#67E8F9",
       accent="#FB923C",
       info="#38BDF8",
       success="#4ADE80",
       warning="#FBBF24",
       danger="#F87171",
       page="#0B1220",
       text="#E2E8F0",
       text_muted="#94A3B8",
       surface="#131C31",
       surface_alt="#1C2842",
       border="#2E3C5C",
       extra={"link": "#93C5FD", "code_bg": "#131C31", "code_fg": "#E2E8F0"},
   )

Step 2: Configure Typography (``FontSpec``), Web Font Bundling & Logos (``BrandConfig``)
----------------------------------------------------------------------------------------

End users reading your HTML or EPUB3 documentation in a browser or e-reader
will **not** have the ``doxtr/reactor`` container fonts installed locally on
their machine. Therefore, whenever your theme declares custom (non-system) font
families in ``css_body_stack``, ``css_heading_stack``, ``css_mono_stack``, or
``heading_fonts``, **always** bundle the ``.ttf`` / ``.otf`` / ``.woff`` /
``.woff2`` files inside your package and register every weight via
``registered_families`` (using ``extra_faces`` for additional weights such as
Light ``300`` or Medium ``500``) and ``fonts_dirs``. ``doxtr-html-theme-core``
copies all bundled font files into :file:`_static/fonts/`, emits ``@font-face``
declarations in :file:`_static/doxtr-tokens.css` so browsers download them
automatically, and warns at build time if a custom CSS font lacks bundled
files. ``doxtr-epub-theme-core`` likewise auto-embeds compatible
``.ttf`` / ``.otf`` / ``.woff`` faces into EPUB3 archives whenever a theme
bundles fonts (unless the user opts out with ``doxtr_epub_embed_fonts = False``):

.. code-block:: python
   :caption: doxtr_theme_acme/__init__.py (Part 2 — Fonts & Branding)

   ACME_FONTS = FontSpec(
       main_font="IBM Plex Serif",
       main_font_options="Ligatures=TeX",
       sans_font="IBM Plex Sans",
       sans_font_options="Scale=MatchLowercase",
       mono_font="IBM Plex Mono",
       mono_font_options="Scale=MatchLowercase",
       main_font_size="11pt",
       css_body_stack="'IBM Plex Serif', Georgia, serif",
       css_heading_stack="'IBM Plex Sans', system-ui, sans-serif",
       css_mono_stack="'IBM Plex Mono', ui-monospace, monospace",
       fonts_dirs=(str(FONTS_DIR),),
       registered_families={
           "IBM Plex Sans": {
               "dir": str(FONTS_DIR),
               "upright": "IBMPlexSans-Regular.ttf",
               "bold": "IBMPlexSans-Bold.ttf",
               "italic": "IBMPlexSans-Italic.ttf",
               "bold_italic": "IBMPlexSans-BoldItalic.ttf",
               "extra_faces": [
                   {"file": "IBMPlexSans-Light.ttf", "weight": 300, "style": "normal"},
                   {"file": "IBMPlexSans-Medium.ttf", "weight": 500, "style": "normal"},
               ],
               "options": "Scale=MatchLowercase",
           },
           # Add IBM Plex Serif and IBM Plex Mono similarly...
       },
       heading_fonts={
           "part": "IBM Plex Sans",
           "chapter": "IBM Plex Sans",
           "section": "IBM Plex Sans",
           "subsection": "IBM Plex Sans",
           "subsubsection": "IBM Plex Serif",
       },
   )

   ACME_BRANDING = BrandConfig(
       name="acme",
       display_name="Acme Docs",
       short_name="Acme",
       logo_light=str(ASSETS_DIR / "acme_logo_light.png"),
       logo_dark=str(ASSETS_DIR / "acme_logo_dark.png"),
       favicon=str(ASSETS_DIR / "acme_favicon.png"),
       tagline="Precision engineering documentation",
       footer_text="Acme Engineering Theme",
       repository_url="https://github.com/acme/doxtr-theme-acme",
   )

.. important::

   Always place brand logos (``logo_light``, ``logo_dark``, ``favicon``) on
   :class:`~doxtr_theme_core.BrandConfig`, **never** inside
   ``ThemeSpec.html_options``, so an end user's explicit ``html_logo`` in
   :file:`conf.py` continues to take precedence.

   Similarly, **never** set ``short_name``, ``brand_name``, or
   ``announcement_banner`` inside ``ThemeSpec.html_options``
   (enforced via ``doxtr_html_theme_core.THEME_SPEC_FORBIDDEN_HTML_OPTIONS``).
   Those options belong strictly to the end-user project's :file:`conf.py` and
   staging tools such as ``doxtr test``.

Step 3: Add Optional Color/Font ``pdf_defaults``, ``html_options``, and ``epub_options``
----------------------------------------------------------------------------------------

Keep ``pdf_defaults`` strictly scoped to colors, fonts, and ``dd:``
expressions — do **not** hardcode container dimensions, margins, or TikZ box
geometry, so whichever PDF layout core the user pairs with your color theme
keeps its structural design:

.. code-block:: python
   :caption: doxtr_theme_acme/__init__.py (Part 3 — ThemeSpec & Registration)

   ACME_PDF_DEFAULTS = {
       "semantic_palette": {
           **ACME_LIGHT.to_semantic_dict(),
           "dark": ACME_DARK.to_semantic_dict(),
       },
       "title_page": {
           "page_color": "dd:primary:darken:30",
           "title_color": "dd:this:page_color:contrast:fg:page",
           "subtitle_color": "dd:accent",
           "author_color": "dd:this:page_color:contrast:fg:page",
           "date_color": "dd:this:page_color:contrast:fg:page",
           "release_version_color": "dd:secondary",
       },
       "admonitions": {
           "generic": {
               "title_background_color": "dd:primary",
               "title_icon_box_background_color": "dd:primary:darken:20",
               "title_font_color": "dd:primary:contrast:fg:page",
               "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
               "content_background_color": "dd:surface",
               "content_background_color_nested": "dd:surface_alt",
               "content_font_color": "dd:text",
           },
       },
   }

   ACME_THEME_SPEC = ThemeSpec(
       name="acme",
       light=ACME_LIGHT,
       dark=ACME_DARK,
       fonts=ACME_FONTS,
       branding=ACME_BRANDING,
       dark_strategy="auto",
       wcag_level=4.5,
       ai_guidance="Use cobalt primary headers and amber accents; keep diagrams in light/dark pairs.",
       html_options={
           "navigation_depth": 4,
           "navigation_expand": "current_subtree",
           "show_search_button": True,
       },
       pdf_defaults=ACME_PDF_DEFAULTS,
       epub_options={
           "embed_fonts": True,
           "auto_cover": True,
           "dark_images": True,
       },
       pygments_style="friendly",
       pygments_dark_style="monokai",
   )

   register_brand_theme(ACME_THEME_SPEC)

   # Choose which layout renderers this brand rides on by default.
   # Omit these register_renderer() calls to default to -core renderers,
   # or bind them to Aubergine (as doxtr-theme-solarized does):
   register_renderer("html", "acme", "doxtr_html_theme_aubergine", html_theme_name="doxtr_aubergine")
   register_renderer("epub", "acme", "doxtr_epub_theme_aubergine", html_theme_name="doxtr_epub_aubergine")
   register_renderer("pdf", "acme", "doxtr_pdf_theme_aubergine")


   def setup(app: Any) -> dict[str, Any]:
       setup_brand_theme(app, "acme")
       return {"version": __version__, "parallel_read_safe": True, "parallel_write_safe": True}

Step 4: Package Metadata (``pyproject.toml``)
---------------------------------------------

.. code-block:: toml
   :caption: pyproject.toml

   [build-system]
   requires = ["setuptools>=68.0"]
   build-backend = "setuptools.build_meta"

   [project]
   name = "doxtr-theme-acme"
   version = "0.1.0"
   requires-python = ">=3.10"
   dependencies = [
       "doxtr-theme-core>=0.5.0",
       "Sphinx>=7.0",
   ]

   [project.optional-dependencies]
   aubergine = [
       "doxtr-html-theme-aubergine>=0.4.2",
       "doxtr-pdf-theme-aubergine>=0.3.2",
       "doxtr-epub-theme-aubergine>=0.3.2",
   ]

   [tool.setuptools]
   include-package-data = true

   [tool.setuptools.packages.find]
   include = ["doxtr_theme_acme*"]

   [tool.setuptools.package-data]
   doxtr_theme_acme = ["assets/*.png", "fonts/*.ttf", "fonts/*.woff*", "fonts/*.txt"]

How End Users Combine Your Color Theme With Any Layout
------------------------------------------------------

Once installed, users can either accept your registered default layout renderers
or swap in Core or a custom layout renderer per builder while keeping Acme's
colors and fonts:

.. code-block:: python

   # Default (uses registered Aubergine layouts with Acme palette & fonts):
   extensions = ["doxtr_theme_acme"]

   # Or pair Acme colors with minimal Core HTML + EPUB and Aubergine PDF:
   extensions = ["doxtr_theme_acme"]
   html_theme = "doxtr_core"
   epub_theme = "doxtr_epub_core"

   # Or fall back entirely to -core layouts for every format:
   extensions = ["doxtr_theme_acme"]
   doxtr_autoload_renderers = False
