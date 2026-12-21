*******
Theming
*******

Doxtr separates visual identity (color palettes, typography, branding, AI style
guidance) from output format structural layouts so one central configuration
drives **HTML**, **LuaLaTeX PDF**, and **EPUB3** (plus future builders such as
Swift) consistently.

.. seealso::

   This chapter covers **using and configuring** built-in themes in ``conf.py``.
   To build your own reusable color theme or create an entirely new structural
   layout theme core, read Part IV: :doc:`../mastery/mastery`.

Architecture Overview
=====================

.. code-block:: text

   Brand ThemeSpec (e.g. doxtr-theme-aubergine, doxtr-theme-solarized, user ThemeSpec)
        │
        ▼
   doxtr-theme-core  ──► dd: color DSL, WCAG AA contrast, light/dark tokens,
        │                 fonts, .. stylebox:: directive, AI style guidance
        ├──► HTML Layout:  doxtr-html-layout-atlas  (fallback: doxtr-html-layout-core)
        ├──► PDF Layout:   doxtr-pdf-layout-atlas   (fallback: doxtr-pdf-layout-core)
        ├──► EPUB Layout:  doxtr-epub-layout-atlas  (fallback: doxtr-epub-layout-core)
        └──► Custom Override: doxtr-*-layout-user

When a brand orchestrator such as ``doxtr_theme_aubergine`` or
``doxtr_theme_solarized`` is listed in ``extensions``, it registers its
``ThemeSpec`` (with ``default_layout``) and automatically loads its HTML, PDF,
and EPUB layouts. Setting ``doxtr_autoload_layouts = False`` falls back to the
``-core`` layouts while retaining the active brand's colors and fonts (or set
``doxtr_layout = "atlas"`` directly alongside ``extensions = ["doxtr_theme_core"]``).

Built-In Themes
===============

.. note::

   **Configuration Naming Convention:** All user-facing theme-specific
   ``conf.py`` variables and theme-specific ``html_theme_options`` keys are
   prefixed with ``doxtr_theme_<theme>_`` (e.g. ``doxtr_theme_hslu_*``,
   ``doxtr_theme_grid_*``, ``doxtr_theme_lcars_*``) to prevent collisions with
   other Sphinx extensions.

Aubergine (Default Suite)
-------------------------

``doxtr-theme-aubergine`` balances deep black ink (``#111318``), cobalt blue
links (``#1D4ED8``), warm orange highlights (``#C2410C`` / ``#EA580C``), and
rich aubergine violet (``#5B21B6`` / ``#772953``) across light (``#FFFFFF``) and
dark (``#111015``) surfaces, and bundles the Ubuntu and Ubuntu Mono font
family directly for HTML, EPUB3, and PDF outputs.

Grid (Futuristic HUD Suite & Light Cycle Easter Egg)
----------------------------------------------------

`thegridcn-ui <https://github.com/educlopez/thegridcn-ui>`_-inspired theme
set pairing bright neon orange (``#FF8300``) and cool neon cyan-blue
(``#00D8FF``) on deep space-navy surfaces (``#060912`` / ``#0C1421``) in dark
mode with a crisp architectural blueprint palette in light mode (``#B83D00`` /
``#00648A`` on ``#F7F9FC`` / ``#EDF2F8``). Bundles static **Orbitron**,
**Rajdhani**, and **Geist Mono** fonts across HTML, EPUB3, and LuaLaTeX PDF
with sharp ``0px`` / ``0pt`` HUD corner-bracket geometry:

.. code-block:: python

   # Automatically applies Grid Light/Dark + Orbitron/Rajdhani/Geist Mono across Grid HTML, PDF & EPUB
   extensions = ["doxtr_theme_grid"]

The Grid HTML layout (``doxtr_html_layout_grid`` / ``doxtr_grid``) also embeds a
playable **Light Cycle Arena** Easter egg: type ``tron`` anywhere on the website
outside text fields to launch the game modal (and use ``Arrow`` / ``WASD`` keys
to steer, ``Enter`` to start, and ``Esc`` to exit). Single-key ``t`` continues
toggling light/dark mode normally without interference. In
``html_theme_options``, ``doxtr_theme_grid_intensity`` (``"low"`` /
``"medium"`` / ``"high"``) adjusts HUD glow intensity and
``doxtr_theme_grid_enable_tron_easter_egg`` (``True`` / ``False``) toggles the
Easter egg:

.. code-block:: python

   html_theme_options = {"doxtr_theme_grid_enable_tron_easter_egg": False}


LCARS (Star Trek PADD Suite & Red Alert Mode)
---------------------------------------------

``doxtr-theme-lcars`` pairs Star Trek PADD/LCARS styling across light and dark
modes: a deep space void palette (``#05060A`` / ``#0E111A``) with Okuda amber
(``#FF9C33``), galactic lilac (``#CC99FF``), ice blue (``#7FB8FF``), warm peach
(``#FFCC99``), and science teal (``#52D9A8``) in dark mode, and a Starfleet
Daylight Technical Manual palette (``#F6F3EC`` / ``#ECE6DA``) with ochre amber
(``#964500``), Starfleet violet (``#61348C``), cobalt blue (``#1F4B99``), and
science emerald (``#0A644C``) in light mode. Bundles static **Antonio**,
**Barlow**, and **Share Tech Mono** fonts across HTML
(``doxtr-html-layout-lcars`` / ``doxtr_lcars``), LuaLaTeX PDF
(``doxtr-pdf-layout-lcars``, featuring a full-bleed PADD title cover and
mirrored ``twoside`` running LCARS rails), and EPUB3 (``doxtr-epub-layout-lcars``):

.. code-block:: python

   # Automatically applies LCARS Light/Dark + Antonio/Barlow/Share Tech Mono across LCARS HTML, PDF & EPUB
   extensions = ["doxtr_theme_lcars"]

In HTML builds using ``doxtr_html_layout_lcars`` / ``doxtr_lcars``,
``html_theme_options`` supports ``doxtr_theme_lcars_bezel`` (``True`` / ``False``),
``doxtr_theme_lcars_palette`` (``"classic"`` / ``"picard"``), and
``doxtr_theme_lcars_enable_red_alert`` (``True`` / ``False``). Type ``redalert``
anywhere outside text inputs to toggle Starfleet **Red Alert** mode.


HSLU (Academic Scientific Writing Suite)
----------------------------------------

``doxtr-theme-hslu`` implements the formal academic writing guidelines of
Hochschule Luzern (HSLU) across HTML5 (``doxtr-html-layout-hslu`` /
``doxtr_hslu``), LuaLaTeX PDF (``doxtr-pdf-layout-hslu``), and EPUB3
(``doxtr-epub-layout-hslu`` / ``doxtr_epub_hslu``), covering both the Wirtschaft
**Eulenskript (Ausgabe 2023)** and the **HSLU Technik & Architektur Bibliothek
eBook**:

.. code-block:: python

   # Automatically applies HSLU light/dark palettes + Liberation/IBM Plex Mono across HTML, PDF & EPUB
   extensions = ["doxtr_theme_hslu"]
   doxtr_theme_hslu_department = "wirtschaft"  # or technik-architektur, informatik, soziale-arbeit, design-film-kunst, musik
   doxtr_theme_hslu_show_logo = True           # Set False for strict logo-free submission
   html_theme_options = {"doxtr_theme_hslu_show_badge": True}

It bundles static **Liberation Serif**, **Liberation Sans**, and **IBM Plex
Mono** fonts, custom ``pybtex`` styles (``hslu_apa7``, ``hslu_din``,
``hslu_ieee``), and academic directives (``hslu-titlepage``, ``hslu-toc``,
``hslu-frontmatter``, ``hslu-mainmatter``, ``hslu-backmatter``,
``hslu-source``, ``hslu-interviews``, ``hslu-abbreviations``, and
``hslu-declaration``). See the full Swiss High German reference handbook at
`doxtr/doxience <https://github.com/doxtr/doxience>`_.


Solarized (Color & Typography Showcase)
---------------------------------------

``doxtr-theme-solarized`` implements Ethan Schoonover's exact 16-color
Solarized palette (`base3` ``#FDF6E3`` / `base2` ``#EEE8D5`` in light mode and
`base03` ``#002B36`` / `base02` ``#073642`` in dark mode, paired with the eight
shared accent tones) and bundles IBM Plex Serif, IBM Plex Sans Condensed, and
IBM Plex Mono. Crucially, ``doxtr-theme-solarized`` defines **zero layout CSS or
LaTeX box geometry** — it renders on top of the Atlas HTML, PDF, and EPUB
layouts purely via ``ThemeSpec`` tokens and ``pdf_defaults``:

.. code-block:: python

   extensions = ["doxtr_theme_solarized"]
   # Automatically applies Solarized Light/Dark + IBM Plex across Atlas HTML, PDF & EPUB

Core (Minimal Structural Base)
------------------------------

``doxtr_core`` (``doxtr-html-layout-core``), ``doxtr_pdf_layout_core``, and
``doxtr_epub_core`` (``doxtr-epub-layout-core``) provide clean, WCAG-verified,
accessible defaults using Spectral, Montserrat, and FiraCode Nerd Font.

Central Theme Core (``doxtr-theme-core``)
=========================================

``doxtr-theme-core`` provides the shared foundation consumed by all themes and
extensions:

- **Semantic Palettes (Light & Dark)**: ``primary``, ``secondary``, ``accent``,
  ``info``, ``success``, ``warning``, ``danger``, ``page``, ``text``,
  ``text_muted``, ``surface``, ``surface_alt``, ``border``, plus WCAG-checked
  ``on_<token>`` foregrounds and ``tint_<semantic>`` backgrounds.
- **``dd:`` Color DSL**: Expressions such as ``dd:primary``,
  ``dd:primary:lighten:20``, ``dd:secondary:darken:15``,
  ``dd:info:tint:15``, and WCAG-guaranteed ``dd:primary:contrast:fg:page``
  resolve dynamically for the active scheme.
- **CSS Custom Properties**: Emits ``--dd-*`` variables with modern
  ``light-dark()``, OS preference fallback, and persistent toggle selectors.
- **Shared Fonts & Dark File Swap**: Discovers and embeds font families, and
  swaps ``name_dark.<ext>`` artwork automatically when dark mode is active.

Universal Callout Boxes (``.. stylebox::``)
-------------------------------------------

Use ``.. stylebox::`` for portable callout boxes across HTML, LaTeX/PDF, EPUB,
and Confluence:

.. code-block:: rst

   .. stylebox:: architecture-note
      :title: Cross-Builder Portability
      :tone: success

      Styleboxes automatically receive semantic palette colors in HTML, PDF,
      EPUB, and Confluence outputs.

.. stylebox:: architecture-note
   :title: Cross-Builder Portability
   :tone: success

   Styleboxes automatically receive semantic palette colors in HTML, PDF,
   EPUB, and Confluence outputs.

Loading Themes
==============

Doxtr supports three ways to activate themes in ``conf.py`` depending on which
output formats you build:

1. **Auto-Loading HTML or EPUB (like ``pydata_sphinx_theme``)**

   HTML and EPUB themes register Sphinx ``sphinx.html_themes`` entry points, so
   no ``extensions`` entry is required when you only need HTML or EPUB:

   .. code-block:: python

      # HTML only (aliases: "doxtr_atlas", "doxtr_html_layout_atlas", "atlas")
      html_theme = "doxtr_atlas"

      # Or EPUB only (aliases: "doxtr_epub_atlas", "doxtr_epub_layout_atlas")
      epub_theme = "doxtr_epub_atlas"

      # Or minimal Core HTML / Core EPUB
      # html_theme = "doxtr_core"       # alias: "doxtr_html_layout_core"
      # epub_theme = "doxtr_epub_core"  # alias: "doxtr_epub_layout_core"

   Setting ``html_theme = "doxtr_atlas"`` automatically activates the
   Atlas HTML layout cleanly without pulling in PDF or EPUB layouts (or pair
   any brand extension with it).

2. **Full Multi-Format Orchestration (HTML + PDF + EPUB)**

   Sphinx only has native theme entry points for HTML and EPUB (there is no
   built-in ``latex_theme`` setting in Sphinx). Whenever you build LaTeX/PDF
   alongside HTML and EPUB from a single unified suite, enable a brand
   orchestrator (or ``doxtr_theme_core`` + ``doxtr_layout``) in ``extensions``:

   .. code-block:: python

      extensions = ["doxtr_theme_aubergine"]  # or ["doxtr_theme_solarized"]

   The brand extension registers its ``ThemeSpec`` and autoloads installed HTML,
   PDF, and EPUB layouts for its ``default_layout`` (setting ``html_theme`` and
   ``epub_theme`` when left at Sphinx defaults).

3. **Standalone PDF Loading**

   Load a PDF layout directly when you only want LuaLaTeX PDF theming (or when
   pairing it with another HTML/EPUB theme):

   .. code-block:: python

      extensions = ["doxtr_pdf_layout_atlas"]  # or ["doxtr_pdf_layout_core"]

Mixing and Matching Themes and Layouts per Format
=================================================

Because HTML, PDF, and EPUB layouts only activate on their matching builder
and active Sphinx theme, you can freely combine different themes and layouts per
output format in the same ``conf.py``:

- **Third-Party HTML (e.g. ``pydata_sphinx_theme``) + Atlas PDF**

  .. code-block:: python

     extensions = ["doxtr_pdf_layout_atlas"]
     html_theme = "pydata_sphinx_theme"

- **Atlas HTML + Minimal Core PDF (or Core EPUB)**

  .. code-block:: python

     extensions = ["doxtr_pdf_layout_core"]
     html_theme = "doxtr_atlas"
     epub_theme = "doxtr_epub_core"

- **Per-Format Overrides on Top of a Brand Orchestrator**

  Use ``html_theme``, ``epub_theme``, ``doxtr_layout``, or the
  ``doxtr_*_layout`` settings (set a format to ``"none"`` to skip Doxtr for
  that target, or disable all autoloading with ``doxtr_autoload_layouts = False``):

  .. code-block:: python

     extensions = ["doxtr_theme_aubergine"]
     doxtr_pdf_layout = "doxtr_pdf_layout_core"    # Core PDF structure
     doxtr_epub_layout = "none"                    # keep plain Sphinx EPUB
     html_theme = "pydata_sphinx_theme"            # third-party HTML

Sharing One Color Theme Across Different Layout Packages
========================================================

Because color palettes, dark-mode resolution, WCAG contrast checks, and fonts
live in ``doxtr-theme-core``, different layouts (such as ``doxtr_core`` HTML
and ``doxtr_pdf_layout_atlas`` PDF) share one color specification:

- **Shared Brand Palette Across Mixed Layouts**

  .. code-block:: python

     # Uses Solarized light/dark colors & IBM Plex across every format,
     # rendered with minimal Core HTML/EPUB chrome and Atlas PDF geometry:
     extensions = ["doxtr_theme_solarized"]
     html_theme = "doxtr_core"
     epub_theme = "doxtr_epub_core"

- **Shared Inline Custom Palette Across Mixed Layouts**

  Configure ``doxtr_semantic_palette`` once in ``conf.py`` and pick any mix of
  Doxtr HTML, PDF, and EPUB layouts:

  .. code-block:: python

     extensions = ["doxtr_pdf_layout_atlas"]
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

Key Theme Configuration Options
===============================

HTML Options (``html_theme_options``)
-------------------------------------

All Doxtr HTML themes inherit ``doxtr_core`` options in ``conf.py``:

.. list-table:: Common HTML Theme Options
   :header-rows: 1
   :widths: 28 18 54

   * - Option
     - Default
     - Purpose
   * - ``announcement_banner``
     - ``""``
     - Optional HTML banner rendered above the header (used by user ``conf.py`` or ``doxtr test`` staging builds).
   * - ``navigation_expand``
     - ``"current"``
     - Sidebar expansion: ``"current"``, ``"current_subtree"``, or ``"all"`` (also ``doxtr_navigation_expand``).
   * - ``header_links``
     - ``[]``
     - Extra links injected into the top header bar.
   * - ``repo_url``
     - ``""``
     - Fallback repository URL used to seed the header social dropdown when ``social_links`` is unset.
   * - ``social_links``
     - ``[]``
     - Configurable list of ``{"name": ..., "url": ..., "icon": ...}`` entries rendered as a compact header network dropdown with service icons.
   * - ``show_full_width_toggle``
     - ``True``
     - Show the content full-width toggle button in the header.
   * - ``show_sidebar_toggles``
     - ``True``
     - Allow folding the left navigation and right on-this-page sidebars.
   * - ``logo_light`` / ``logo_dark``
     - ``""``
     - Explicit light/dark brand logos (takes precedence over ``html_logo``).
   * - ``color_scheme_toggle`` / ``color_scheme_shortcut``
     - ``True`` / ``"t"``
     - Enable the live light/dark switcher (``◐``) and single-key toggle shortcut (``t`` by default) with zero-FOUC persistence.
   * - ``show_search_button`` / ``search_shortcut``
     - ``True`` / ``"/"``
     - Enable the Atlas smart search modal trigger and keyboard shortcut (``/`` opens smart search; ``Cmd+/`` or ``Ctrl+/`` opens global XLink search when enabled).
   * - ``lightbox_max_zoom``
     - ``800``
     - Maximum image lightbox zoom percentage (also configurable via ``doxtr_lightbox_max_zoom`` in ``conf.py``; ``100``% upward). Supports zoom-to-fit on open, mouse-wheel zoom in/out, keyboard shortcuts, and drag-to-pan across all HTML layouts.

``doxtr-html-layout-core`` provides centralized image lightbox zoom
(``doxtr-lightbox.js`` with zoom-to-fit, mouse-wheel zoom, and
``doxtr_lightbox_max_zoom`` / ``lightbox_max_zoom``), wide-media containment,
and dark-mode transparent embedded SVG handling across all Doxtr HTML layouts,
while ``doxtr-html-layout-atlas`` adds automatic WCAG-checked ``sphinx-needs``
card styling (``doxtr-atlas-needs.css``) and light/dark ``doxtr-doto``
synchronization.

PDF Options (``conf.py``)
-------------------------

- **Title Page (``doxtr_title_page``)**: Customize ``background_image``,
  ``background_image_mode``, ``page_color``, ``color_opacity``, ``top_line``,
  ``subtitle``, and per-element fonts/sizes/colors across ``"light"`` and
  ``"dark"`` keys.
- **Part Dividers (``doxtr_parts``)**: Map 1-based part numbers inside
  ``"light"`` and ``"dark"`` dicts to full-page background ``image`` paths,
  ``background_color``, and typography overrides (requires
  ``latex_toplevel_sectioning = "part"``).
- **Draft Watermark (``doxtr_draft``)**: Add a vertical margin stamp with
  ``{date}``, ``{project_version}``, and ``{ext_version}`` placeholders.
- **Image Adaptation Exclusions (``doxtr_image_exclude_patterns``)**: Glob
  patterns (e.g. ``["title_bg*.png"]``) skipped by dark-mode pixel inversion and
  page background adaptation.

EPUB3 Options (``conf.py``)
---------------------------

- **Color Scheme (``doxtr_color_scheme``)**: Set to ``"auto"`` (prefers-color-scheme
  + reader theme selectors including Apple Books), ``"light"``, or ``"dark"``.
- **Embedded Fonts (``doxtr_epub_embed_fonts``)**: Auto-enabled whenever the
  active theme bundles fonts (copying ``.ttf``/``.otf``/``.woff`` files into
  :file:`_static/fonts/` and emitting ``@font-face`` rules inside the EPUB
  archive; set ``False`` to opt out).
- **Cover Generation (``doxtr_epub_auto_cover``, ``doxtr_epub_cover_style``)**:
  Generates a WCAG AA verified 600×900 SVG cover with brand icon/logo when
  ``epub_cover`` is unset.
- **Reader Hygiene**: Sets ``epub_show_urls = "no"`` by default to suppress
  inline bracketed URL suffixes, emits Apple Books
  ``ibooks-dark-theme-use-custom-text-color`` support, and swaps ``_dark``
  sibling diagrams cleanly without bundling JavaScript.

Confluence Plugin & SVG Export Options (``conf.py``)
----------------------------------------------------

When building with ``sphinxcontrib.confluencebuilder``, ``doxtr-theme-core``
discovers target instance capabilities and coordinates plugin-aware source and
SVG exports across ``doxtr-roadmap``, ``doxtr-drawio``, ``doxtr-d2``,
``doxtr-secops``, and ``doxtr-doto``:

- **``doxtr_confluence_detect_plugins``** (default ``True``): When publishing
  against a live Confluence instance, probes UPM (``/rest/plugins/1.0/``) with a
  CQL macro fallback to detect installed PlantUML, Draw.io, D2, or Mermaid
  plugins so extensions can upload editable macro source instead of static PNGs.
- **``doxtr_confluence_plugins``** (default ``{}``): Explicit offline/build-time
  override mapping extension keys to Confluence macro names (for example
  ``{"plantuml": "plantuml", "drawio": "drawio"}``).
- **``doxtr_confluence_svg``** (default ``"auto"``): Controls standalone SVG
  attachment export (``"auto"`` uses Server/DC v1 SVG support when permitted by
  the builder; set ``True`` to force SVG export or ``False`` to fall back to
  raster PNGs / Storage XHTML tables).

Using Custom ``-user`` Layouts
==============================

If you supply your own Sphinx extension named ``doxtr_html_layout_user``,
``doxtr_pdf_layout_user``, or ``doxtr_epub_layout_user`` (or set
``doxtr_html_layout`` / ``doxtr_pdf_layout`` / ``doxtr_epub_layout`` in
``conf.py``), ``doxtr-theme-core`` keeps your custom structural layout
active while automatically injecting the active brand's light/dark palettes,
``--dd-*`` CSS tokens, and fonts. See :doc:`../mastery/mastery` for complete
templates and implementation guides.
