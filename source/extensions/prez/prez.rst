.. _doxtr-prez-chapter:

**********
doxtr-prez
**********

``doxtr-prez`` embeds theme-aware interactive presentations directly inside
Sphinx and Doxtr documentation pages—and compiles standalone LuaLaTeX Beamer
PDF slide decks, zero-JavaScript EPUB3 cards, and flattened Confluence articles
from the exact same single source of truth.

* **HTML (Reveal.js v5 + Custom Zoom Engine)**: Renders inline directly inside
  the documentation content area under any Doxtr theme (``aubergine``,
  ``solarized``, ``grid``, ``lcars``, ``core``), expands smoothly to
  fullscreen mode via the **Fullscreen** button or pressing ``F``, and supports
  direct fullscreen deep-linking with :prez-link:`Launch All-Options Showcase <dox-prez-showcase>`
  or jumping straight to a slide—even a vertical sub-slide—via
  :prez-link:`D2 Architecture Zoom Tour <dox-prez-showcase/3>`,
  :prez-link:`Vertical Sub-Slide 3.1 (Boxes & Asymmetric Transition) <dox-prez-showcase/2.1>`,
  or :prez:`External Handout Deck <dox-prez-handout>`.
* **PDF via LaTeX (Beamer)**: Compiles genuine LuaLaTeX Beamer decks styled with
  the active light or dark Doxtr theme palette and typography, embeds them inline
  using ``frames``, ``pages``, or multi-column ``handout`` layout, protects dark
  decks against double inversion, and exports standalone downloadable deck PDFs
  into ``_static/doxtr-prez-pdf/<deck-id>.pdf``.
* **EPUB3**: Emits strictly well-formed, zero-JavaScript XHTML5 slide cards with
  Apple Books dark-mode support, automatic dual light/dark diagram images, and
  sequentially expanded diagram zoom steps.
* **Confluence**: Flattens each presentation cleanly via ``PrezConfluencePostTransform``
  into structured sections (``article`` mode) or macro panels (``panels`` mode),
  with collapsible ``expand`` macros for speaker notes and optional YouTube
  ``widget`` macros.

All-Options Live Presentation
=============================

The embedded deck below exercises every core ``doxtr-prez`` directive, layout,
three-level transition rule, interactive diagram zoom adapter, media player,
kinetic text effect, and theme token in one live presentation. Click inside
the slide viewport or toolbar to navigate with arrow keys, press ``F`` for
fullscreen, ``O`` for slide overview, or ``S`` for speaker notes.

.. presentation:: doxtr-prez All-Options Showcase
   :id: dox-prez-showcase
   :subtitle: Interactive Layer-Zoom, Media, Typography & Multi-Format Output
   :author: Doxtr Documentation Team
   :aspect-ratio: 16:9
   :transition: slide
   :transition-speed: default
   :background-transition: fade
   :color-scheme: inherit
   :controls: true
   :progress: true
   :slide-number: true
   :show-notes: false
   :pdf-mode: frames
   :confluence-style: article

   .. slide:: Single-Source Presentations
      :id: hero-title
      :layout: title
      :background-image: ../../assets/title_bg.png
      :background-size: cover
      :background-position: center
      :background-opacity: 0.92
      :background-overlay: rgba(20, 14, 36, 0.58)
      :transition: fade
      :transition-speed: default

      .. slide-text:: Write Once. Present Everywhere.
         :effects: gradient,glow
         :size: 2xl
         :align: center

      Inline content-area viewer · Press ``F`` for Fullscreen · Deep-link via
      ``?prez=dox-prez-showcase`` or ``#prez:dox-prez-showcase``.

      .. notes::

         Slide 1 exercises layout=title, background-image with size/position/opacity/overlay
         scrim, and the slide-text block directive with gradient and glow effects.

   .. slide:: Section Divider & Theme Tokens
      :layout: section
      :background-color: dd:primary
      :transition: convex
      :transition-speed: fast
      :background-transition: slide

      A section-divider slide automatically adapts to light and dark Doxtr
      palettes via semantic ``dd:primary`` background colors.

      .. fragment::
         :effect: fade-up
         :index: 0

         Press **Right Arrow** or **Space** to explore vertical stacks, dynamic
         diagram layer-zoom, multi-format media, and kinetic typography.

      .. notes::

         Slide 2 showcases layout=section, background-color=dd:primary, slide-level
         transition=convex, transition-speed=fast, and background-transition=slide.

   .. slide:: Vertical Stack & Font Customization
      :transition: zoom
      :auto-animate: true
      :font-body: Ubuntu
      :font-heading: Ubuntu
      :font-mono: Ubuntu Mono

      This slide anchors a **vertical stack**. Press **Down Arrow** inside the
      deck to step through vertical sub-slides (``2.1`` and ``2.2``), or **Right
      Arrow** to advance directly to the D2 Layer-Zoom Tour.

      .. slide-box:: Navigation Controls
         :tone: primary

         - Horizontal advance: **Left / Right Arrow** or **Next / Prev** toolbar buttons
         - Vertical sub-slides: **Up / Down Arrow** or **Space**
         - Fullscreen: press ``F`` or click **Fullscreen**; press ``Esc`` to exit

      .. slide:: All 7 Box Tones & Asymmetric Transitions
         :layout: two-column
         :transition: zoom-in fade-out

         Asymmetric entry/exit transition (``zoom-in fade-out``) with
         multi-column layout (``:widths: 2 1``, ``:align: center``).

         .. slide-columns::
            :widths: 2 1
            :align: center

            .. slide-column::
               :width: 65%

               .. slide-box:: Semantic Tone Palette (1/2)
                  :tone: surface

                  ``surface`` neutral card container for general slide notes.

               .. slide-box:: Primary Accent
                  :tone: primary

                  ``primary`` emphasizes brand headings and key architecture notes.

               .. slide-box:: Secondary Accent
                  :tone: secondary

                  ``secondary`` highlights call-to-action or milestone callouts.

            .. slide-column::
               :width: 35%

               .. slide-box:: Info
                  :tone: info

                  ``info`` callout card.

               .. slide-box:: Success
                  :tone: success

                  ``success`` SLO met.

               .. slide-box:: Warning
                  :tone: warning

                  ``warning`` deprecation notice.

               .. slide-box:: Danger
                  :tone: danger

                  ``danger`` breaking change alert.

         .. notes::

            Vertical sub-slide 2.1 demonstrates asymmetric transition zoom-in fade-out,
            slide-columns with explicit :widths: and :align:, and all 7 slide-box tones.

      .. slide:: Explicit None Transition & Fragment Effects
         :transition: none

         Explicit ``:transition: none`` overrides both the deck and ``conf.py``
         globals so this frame cuts instantaneously.

         .. fragment::
            :effect: fade-in
            :index: 0

            Fragment 1: ``fade-in``

         .. fragment::
            :effect: fade-up
            :index: 1

            Fragment 2: ``fade-up``

         .. fragment::
            :effect: fade-down
            :index: 2

            Fragment 3: ``fade-down``

         .. fragment::
            :effect: zoom-in
            :index: 3

            Fragment 4: ``zoom-in``

         .. fragment::
            :effect: highlight
            :index: 4

            Fragment 5: ``highlight`` · and inline :slide-fx:`strike|legacy manual steps`

         .. notes::

            Vertical sub-slide 2.2 tests explicit transition=none and ordered fragment indices.

   .. slide:: D2 Multi-Board Zoom Tour (Focus, Layers, Scenario & Step)
      :transition: zoom

      .. slide-diagram:: prez_architecture.d2
         :diagram-id: prez-arch-tour
         :mode: tour
         :layout: elk
         :padding: 10
         :caption: Interactive D2 architecture stage — click linked shapes or step fragments to drill down
         :alt: Multi-layer D2 architecture of the doxtr-prez compiler pipeline

         .. zoom-step::
            :focus: doxtr_prez
            :padding: 12
            :caption: 1. Camera zooms smoothly onto the doxtr_prez compiler shape

         .. zoom-step::
            :layer: layers.pipeline
            :caption: 2. Switch board to layers.pipeline (AST, Theme Bridge, Zoom Engine)

         .. zoom-step::
            :layer: layers.pipeline.layers.zoom_engine
            :caption: 3. Drill deeper into nested layers.pipeline.layers.zoom_engine

         .. zoom-step::
            :scenario: scenarios.pdf_export
            :caption: 4. Overlay scenarios.pdf_export to inspect LuaLaTeX PDF export routing

         .. zoom-step::
            :step: steps.render
            :caption: 5. Advance to steps.render illustrating final multi-format output emission

      .. notes::

         HTML renders an interactive SVG stage with clickable links, pan/zoom wheel,
         breadcrumbs, and fragment-driven tour steps; PDF/EPUB/Confluence expand each step cleanly.

   .. slide:: Multi-Format Diagram Zoom (SVG Layers, Mermaid, Graphviz, Raster)
      :transition: fade

      .. slide-diagram:: sample_layers.svg
         :diagram-id: svg-layers-demo
         :layers: layer-base,layer-telemetry
         :mode: tour
         :padding: 10
         :caption: Raw SVG diagram with explicit layer filtering and element ID focus zoom

         .. zoom-step::
            :focus: edge-gateway
            :caption: Zoom onto SVG group #edge-gateway (Edge Gateway · TLS + JWT Verify)

         .. zoom-step::
            :focus: metrics-bus
            :from-focus: edge-gateway
            :caption: Pan camera smoothly across to #metrics-bus (OpenTelemetry Metrics & Trace Bus)

      .. slide:: Mermaid Flowchart Stage
         :transition: slide

         .. slide-diagram:: sample_flow.mmd
            :format: mermaid
            :mode: interactive
            :caption: Mermaid flowchart rendered natively into the slide zoom stage

      .. slide:: Graphviz DOT Graph Stage
         :transition: slide

         .. slide-diagram:: sample_graph.dot
            :format: graphviz
            :mode: interactive
            :caption: Graphviz directed graph showing output builders

      .. slide:: Raster Region-of-Interest (ROI) Camera Crop
         :transition: slide

         .. slide-diagram:: ../../assets/parts/part3_panda_extensions.png
            :format: raster
            :mode: tour
            :caption: Raster image ROI camera zoom & matching Beamer PDF trim crop

            .. zoom-step::
               :focus: 15%,15%,55%,55%
               :caption: Focus camera onto normalized percentage ROI (15%, 15%, 55%, 55%)

   .. slide:: Multimedia Showcase (Video, Audio & YouTube Facade)
      :layout: media
      :background-gradient: linear-gradient(135deg, #1b1433, #3b2667)

      .. slide-columns::
         :widths: 1 1
         :align: center

         .. slide-column::

            .. slide-video:: https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4
               :poster: ../../assets/parts/part3_panda_extensions.png
               :muted: true
               :loop: true
               :controls: true
               :start: 0:00
               :end: 0:05
               :width: 92%
               :caption: HTML5 video with bounded :start:/:end: playback and poster

            .. slide-audio:: sample_narration.wav
               :controls: true
               :start: 0:00
               :end: 0:01
               :caption: Slide narration audio bar (0.5s sample WAV)

         .. slide-column::

            .. slide-youtube:: dQw4w9WgXcQ
               :start: 0:15
               :end: 1:05
               :aspect: 16:9
               :facade: true
               :title: Doxtr Architecture Walkthrough
               :caption: Privacy-enhanced click-to-load YouTube facade (QR card in PDF)

      .. notes::

         Video and audio playback automatically pause when navigating away from this
         slide and respect :start: / :end: timestamps.

   .. slide:: Kinetic Typography, Tables, Code & Math
      :layout: two-column
      :transition: flip

      .. slide-columns::
         :widths: 1 1
         :align: top

         .. slide-column::

            **Inline** ``:slide-fx:`` **effects:**

            - :slide-fx:`gradient|Gradient Display` · :slide-fx:`glow,color:dd:secondary|Theme Glow`
            - :slide-fx:`badge,success|99.99% SLO` · :slide-fx:`badge,primary|Beamer PDF` · :slide-fx:`highlight|Highlighted`
            - :slide-fx:`outline|Vector Stroke` · :slide-fx:`strike|Deprecated` · :slide-fx:`typewriter|Live Typewriter`
            - Inline math :math:`E = mc^2` and block math:

            .. math::

               \text{Cascade} = \text{Slide} \triangleright \text{Deck} \triangleright \text{conf.py}

         .. slide-column::

            .. list-table:: Format Matrix
               :header-rows: 1

               * - Output Format
                 - Renderer
               * - HTML / DirHTML
                 - Reveal.js v5 + Zoom JS
               * - PDF (LaTeX)
                 - LuaLaTeX Beamer
               * - EPUB3
                 - Zero-JS XHTML5 Cards
               * - Confluence
                 - Article / Panel Macros

            .. code-block:: rst

               .. slide-box:: Tip
                  :tone: info

                  Press ``F`` to toggle fullscreen.

            .. note::

               Standard Sphinx admonitions, tables, code blocks, and math
               compile cleanly in every output format.

   .. slide:: Blank Layout & Deep-Link Cross-Reference
      :layout: blank
      :transition: blur
      :transition-speed: slow

      .. slide-text:: End of Showcase — Explore External Handout Deck
         :effects: shadow,size:xl,color:dd:primary
         :align: center

      Jump straight to the second deck on this page in fullscreen handout mode:
      :prez-link:`Open External Handout Deck <dox-prez-handout>` or inspect Slide 2
      of the handout directly via :prez-link:`Handout Panels Slide <dox-prez-handout/1>`.

External Deck File & Handout Profile
====================================

A documentation page can host any number of isolated decks. The second deck
below uses the ``.. deck::`` alias, loads its slides from an external
:file:`external_deck.rst` file via ``:file:``, switches to a ``16:10``
aspect ratio with explicit ``:color-scheme: dark``, renders **2-column Beamer
handout cards with speaker notes** in PDF (``:pdf-mode: handout``,
``:pdf-columns: 2``), and flattens into Confluence **panel macros**
(``:confluence-style: panels``).

.. deck:: External File & Handout Showcase
   :id: dox-prez-handout
   :file: external_deck.rst
   :subtitle: External :file: Deck · Handout Mode · Confluence Panels
   :author: Doxtr Documentation Team
   :aspect-ratio: 16:10
   :color-scheme: dark
   :transition: concave
   :transition-speed: default
   :background-transition: fade
   :controls: true
   :progress: true
   :slide-number: true
   :show-notes: true
   :pdf-mode: handout
   :pdf-columns: 2
   :confluence-style: panels
   :height: 480px
   :caption: Second independent presentation loaded from external_deck.rst

Installation & Optional Extras
==============================

Install ``doxtr-prez`` from PyPI—either with only core dependencies (Sphinx,
docutils, Jinja2, Pillow, pypdf) or with all optional integrations enabled:

.. code-block:: bash

   pip install "doxtr-prez[all]"

.. list-table:: Package Extras
   :header-rows: 1
   :widths: 18 32 50

   * - Extra
     - Installs
     - Purpose
   * - ``(core)``
     - ``sphinx>=7``, ``docutils>=0.19``, ``jinja2>=3.1``, ``pillow>=10``, ``pypdf>=4``
     - Core directives, Reveal.js v5 HTML player, Beamer TeX emitter, EPUB3 cards, text fallback.
   * - ``cli``
     - ``click>=8.0``, ``rich>=13.0``
     - Enables the ``doxtr-prez`` CLI (``list`` and ``export-pdf``).
   * - ``d2``
     - ``doxtr-d2>=0.6.0``
     - Enables multi-board D2 diagram compilation and BFS PDF board splitting.
   * - ``theme``
     - ``doxtr-theme-core>=0.9.0``
     - Enables automatic Doxtr light/dark palette, font, and dark-ready PDF integration.
   * - ``drawio``
     - ``doxtr-drawio>=0.3.0``
     - Enables ``.drawio`` / ``.dio`` page and layer export.
   * - ``confluence``
     - ``sphinxcontrib-confluencebuilder>=2.0``
     - Enables ``PrezConfluencePostTransform`` Confluence Storage XML flattening.
   * - ``all``
     - ``cli, d2, theme, drawio, confluence``
     - Full multi-format documentation and presentation pipeline.

Enable the extension in :file:`source/conf.py`:

.. code-block:: python

   extensions = [
       "doxtr_theme_aubergine",  # or any Doxtr theme (soft-autoloaded if absent)
       "doxtr_prez",
   ]

Sphinx Configuration Reference (``conf.py``)
============================================

All **22** ``doxtr_prez_*`` configuration values are registered automatically at
extension setup and respect per-deck and per-slide overrides.

.. list-table:: Complete ``conf.py`` Options
   :header-rows: 1
   :widths: 34 14 14 10 28

   * - Config Key
     - Default
     - Type
     - Rebuild
     - Description
   * - ``doxtr_prez_transition``
     - ``"slide"``
     - ``str``
     - ``env``
     - Global slide transition (single name or asymmetric pair).
   * - ``doxtr_prez_transition_speed``
     - ``"default"``
     - ``str``
     - ``env``
     - Global transition speed: ``fast``, ``default``, or ``slow``.
   * - ``doxtr_prez_background_transition``
     - ``"fade"``
     - ``str``
     - ``env``
     - Global background layer transition effect.
   * - ``doxtr_prez_aspect_ratio``
     - ``"16:9"``
     - ``str``
     - ``env``
     - Default slide aspect ratio: ``16:9``, ``16:10``, or ``4:3``.
   * - ``doxtr_prez_controls``
     - ``True``
     - ``bool``
     - ``html``
     - Show Reveal directional navigation arrows by default.
   * - ``doxtr_prez_progress``
     - ``True``
     - ``bool``
     - ``html``
     - Show Reveal bottom progress bar by default.
   * - ``doxtr_prez_slide_number``
     - ``True``
     - ``bool | str``
     - ``html``
     - Display slide numbers (boolean or Reveal format string).
   * - ``doxtr_prez_show_notes``
     - ``False``
     - ``bool``
     - ``env``
     - Include speaker notes in printed Beamer PDFs by default.
   * - ``doxtr_prez_autoload_theme_core``
     - ``True``
     - ``bool``
     - ``env``
     - Soft-autoload ``doxtr_theme_core`` when installed and not yet listed in ``extensions``.
   * - ``doxtr_prez_pdf_embed_mode``
     - ``"frames"``
     - ``str``
     - ``env``
     - LaTeX manual embedding mode: ``frames``, ``pages``, or ``handout``.
   * - ``doxtr_prez_pdf_columns``
     - ``1``
     - ``int``
     - ``env``
     - Columns per row when embedding framed/handout slides (1–3; ``handout`` floors at 2).
   * - ``doxtr_prez_pdf_transitions``
     - ``True``
     - ``bool``
     - ``env``
     - Emit native PDF ``\trans*`` viewer page-transition commands in Beamer ``.tex``.
   * - ``doxtr_prez_export_beamer_pdf``
     - ``True``
     - ``bool``
     - ``env``
     - Export standalone deck PDFs to ``_static/doxtr-prez-pdf/<id>.pdf`` during HTML builds and ``doxtr-prez-pdf/<id>.pdf`` during LaTeX builds.
   * - ``doxtr_prez_lualatex_binary``
     - ``"lualatex"``
     - ``str``
     - ``env``
     - Path or executable name invoked to compile Beamer ``.tex`` files.
   * - ``doxtr_prez_beamer_compile``
     - ``"auto"``
     - ``str | bool``
     - ``env``
     - Compile Beamer PDFs automatically when ``lualatex`` is found (``"auto"``), force (``True``), or skip compiling (``False``, using framed ``tcolorbox`` LaTeX fallback).
   * - ``doxtr_prez_extra_fonts``
     - ``{}``
     - ``dict``
     - ``env``
     - Mapping ``{"Family Name": "/abs/path/to/font.ttf"}`` bundled into HTML ``@font-face`` CSS and copied for LuaLaTeX Beamer.
   * - ``doxtr_prez_epub_native_media``
     - ``False``
     - ``bool``
     - ``epub``
     - Reserved toggle for EPUB media rendering behavior (cards stay strict XML-valid).
   * - ``doxtr_prez_confluence_style``
     - ``"article"``
     - ``str``
     - ``env``
     - Default Confluence flattening layout: ``article`` or ``panels``.
   * - ``doxtr_prez_confluence_notes``
     - ``True``
     - ``bool``
     - ``env``
     - Include speaker notes as collapsible Confluence ``expand`` macros.
   * - ``doxtr_prez_confluence_youtube_macro``
     - ``False``
     - ``bool``
     - ``env``
     - Emit Confluence ``widget`` macro instead of thumbnail/link card for YouTube embeds.
   * - ``doxtr_prez_youtube_privacy_enhanced``
     - ``True``
     - ``bool``
     - ``html``
     - Route YouTube iframes through ``https://www.youtube-nocookie.com/embed/...``.
   * - ``doxtr_prez_youtube_facade``
     - ``False``
     - ``bool``
     - ``html``
     - Render YouTube embeds globally as click-to-load lightweight facade buttons until clicked.

Directives Reference
====================

``doxtr-prez`` registers **15 directives** (13 distinct directive classes plus
the ``deck`` and ``prez`` aliases for ``presentation``).

``.. presentation::`` / ``.. deck::`` / ``.. prez::``
------------------------------------------------------

Top-level container defining an embedded or standalone presentation. If the body
contains content without an explicit ``.. slide::``, ``doxtr-prez`` wraps the
content automatically into a single default slide.

.. list-table:: Presentation Directive Options
   :header-rows: 1
   :widths: 24 22 54

   * - Option
     - Values / Type
     - Effect
   * - ``:id:``, ``:name:``
     - Identifier string
     - Unique deck ID used for deep links (``?prez=<id>`` / ``:prez-link:``) and Beamer PDF filenames. Auto-generated from title and disambiguated if duplicated.
   * - ``:file:``
     - Relative path (``.rst``)
     - Parses slides from an external file and registers it as a Sphinx build dependency. Ignored (with warning) if inline content is also provided.
   * - ``:author:``, ``:subtitle:``
     - Text
     - Presentation author and subtitle rendered in PDF cover metadata and Confluence header panels.
   * - ``:aspect-ratio:``
     - ``16:9``, ``16:10``, ``4:3``
     - Controls HTML viewport aspect ratio and Beamer geometry.
   * - ``:transition:``
     - Transition spec
     - Deck-level ("local-global") transition overriding ``doxtr_prez_transition``.
   * - ``:transition-speed:``
     - ``fast``, ``default``, ``slow``
     - Deck-level transition speed overriding ``doxtr_prez_transition_speed``.
   * - ``:background-transition:``
     - Transition spec
     - Deck-level background layer transition overriding ``doxtr_prez_background_transition``.
   * - ``:theme:``
     - Theme name
     - Optional per-deck theme hint metadata.
   * - ``:color-scheme:``
     - ``inherit``, ``auto``, ``light``, ``dark``
     - Overrides palette polarity on the HTML deck container (or inherits active Sphinx theme).
   * - ``:font-body:``, ``:font-heading:``, ``:font-mono:``
     - CSS/system font family
     - Sets deck-wide body, heading, and monospace fonts.
   * - ``:controls:``, ``:progress:``, ``:slide-number:``, ``:show-notes:``
     - Boolean (``true`` / ``false`` or flag)
     - Overrides UI controls, progress bar, slide numbering, and PDF speaker notes inclusion for this deck.
   * - ``:pdf-mode:``
     - ``frames``, ``pages``, ``handout``
     - Overrides ``doxtr_prez_pdf_embed_mode`` when embedding into Sphinx LaTeX output.
   * - ``:pdf-columns:``
     - Positive integer (1–3)
     - Overrides columns per row in LaTeX manual ``frames`` / ``handout`` embedding.
   * - ``:confluence-style:``
     - ``article``, ``panels``
     - Overrides Confluence flattening presentation style for this deck.
   * - ``:height:``
     - CSS length (e.g. ``520px``)
     - Optional custom CSS height cap for the inline HTML viewport.
   * - ``:caption:``, ``:class:``
     - Text / CSS classes
     - Optional caption metadata and custom HTML classes appended to ``.doxtr-prez-shell``.

``.. slide::``
--------------

Defines an individual slide inside a presentation. Nesting a ``.. slide::``
inside another ``.. slide::`` creates a Reveal.js **vertical sub-slide stack**;
in Beamer PDF, EPUB3, and Confluence, vertical sub-slides flatten deterministically
in reading order.

.. list-table:: Slide Directive Options
   :header-rows: 1
   :widths: 26 24 50

   * - Option
     - Values / Type
     - Effect
   * - ``:id:``, ``:name:``
     - Identifier string
     - Optional DOM ``id="slide-<id>"`` anchor on the slide section.
   * - ``:layout:``
     - ``default``, ``title``, ``section``, ``two-column``, ``media``, ``blank``
     - Applies layout preset spacing, framing, and Beamer ``plain`` frame handling (``title`` / ``blank`` omit frame headers).
   * - ``:transition:``, ``:transition-speed:``, ``:background-transition:``
     - Transition / speed
     - Slide-level override (highest precedence in the 3-level cascade, including explicit ``none``).
   * - ``:background-image:``, ``:background-video:``
     - Local file or URL
     - Slide background image (HTML + Beamer PDF canvas) or muted looping background video (HTML).
   * - ``:background-color:``
     - CSS color or ``dd:<key>``
     - Solid slide canvas color; resolves ``dd:primary``, ``dd:secondary``, ``dd:surface``, etc. dynamically from the active Doxtr theme.
   * - ``:background-gradient:``
     - CSS gradient expression
     - Reveal background gradient (e.g. ``linear-gradient(135deg, #1b1433, #3b2667)``).
   * - ``:background-size:``, ``:background-position:``, ``:background-opacity:``
     - CSS size/pos, float ``0.0``–``1.0``
     - Fine-tune background scaling, alignment, and opacity.
   * - ``:background-overlay:``
     - CSS color / ``rgba(...)``
     - Full-bleed translucent scrim above the background image and below slide text for crisp contrast.
   * - ``:font-body:``, ``:font-heading:``, ``:font-mono:``
     - Font family name
     - Per-slide font overrides via ``--prez-slide-font-*`` CSS variables.
   * - ``:auto-animate:``
     - Flag / bool
     - Adds ``data-auto-animate`` for Reveal morph transitions across adjacent slides.
   * - ``:class:``
     - CSS class list
     - Appends custom CSS classes to the slide section.

``.. slide-diagram::`` and ``.. zoom-step::``
---------------------------------------------

Embeds an interactive camera-zoomable diagram stage that adapts across all four
output formats. Accepts either a diagram file argument or inline diagram source
in the directive body; when a file argument is given, nested ``.. zoom-step::``
directives define a guided step-by-step camera tour.

.. list-table:: ``slide-diagram`` Options
   :header-rows: 1
   :widths: 24 22 54

   * - Option
     - Values / Type
     - Effect
   * - ``:format:``
     - ``d2``, ``drawio``, ``mermaid``, ``plantuml``, ``graphviz``, ``svg``, ``raster``
     - Auto-detected from file extension (``.d2``, ``.drawio``/``.dio``, ``.mmd``, ``.puml``, ``.dot``/``.gv``, ``.svg``, ``.png``/``.jpg``/``.webp``); required only for non-D2 inline code.
   * - ``:diagram-id:``
     - Identifier string
     - Stable DOM identifier on the diagram stage.
   * - ``:board:``, ``:layer:``, ``:scenario:``, ``:step:``
     - Board path string
     - Initial D2 board to display (e.g. ``layers.pipeline``, ``scenarios.pdf_export``, ``steps.render``).
   * - ``:page:``, ``:layers:``
     - Name/index, CSV list
     - Initial draw.io page name/index and comma-separated layer names/indices (or SVG ``<g id>`` / ``inkscape:label`` group IDs).
   * - ``:focus:``, ``:from-focus:``
     - Element ID / text / ``x%,y%,w%,h%``
     - Initial camera zoom target and optional starting anchor (raster ROIs use comma-separated normalized or percentage coordinates).
   * - ``:padding:``
     - Non-negative int (default ``8``)
     - Camera margin padding percentage around focused targets and crops.
   * - ``:mode:``
     - ``interactive``, ``tour``, ``static``
     - ``interactive``: free pan/zoom + link clicks; ``tour``: binds ``.. zoom-step::`` fragments to arrow/space navigation; ``static``: clean non-interactive figure.
   * - ``:theme:``, ``:dark-theme:``, ``:layout:``, ``:sketch:``
     - Int / engine / bool
     - D2 compiler overrides (light theme ID, dark theme ID, layout engine such as ``dagre``/``elk``, hand-drawn sketch flag).
   * - ``:caption:``, ``:alt:``, ``:width:``, ``:height:``, ``:class:``
     - Strings / CSS length
     - Caption, accessible alt text, explicit dimensions, and CSS classes.

Every ``.. zoom-step::`` child accepts ``:board:``, ``:layer:``, ``:scenario:``,
``:step:``, ``:page:``, ``:layers:``, ``:focus:``, ``:from-focus:``, ``:padding:``,
``:caption:``, and optional ``:index:`` (explicit Reveal fragment order).

Media Directives (``slide-video``, ``slide-audio``, ``slide-youtube``)
----------------------------------------------------------------------

* **``.. slide-video:: <src>``**: Local file or remote MP4/WebM URL. Options:
  ``:poster:``, ``:autoplay:``, ``:loop:``, ``:muted:``, ``:controls:``,
  ``:start:``, ``:end:``, ``:width:``, ``:height:``, ``:caption:``, ``:alt:``,
  ``:class:``.
* **``.. slide-audio:: <src>``**: Local file or remote MP3/WAV/OGG URL. Options:
  ``:autoplay:``, ``:loop:``, ``:muted:``, ``:controls:``, ``:start:``, ``:end:``,
  ``:caption:``, ``:alt:``, ``:class:``.
* **``.. slide-youtube:: <id-or-url>``**: Accepts any 11-character YouTube ID or
  ``watch`` / ``youtu.be`` / ``shorts`` / ``embed`` URL. Options: ``:start:``,
  ``:end:``, ``:autoplay:``, ``:muted:``, ``:loop:``, ``:controls:``,
  ``:aspect:`` (``16:9``, ``16:10``, ``4:3``), ``:facade:`` (click-to-load button
  replacing the iframe until clicked), ``:poster:``, ``:title:``, ``:caption:``,
  ``:class:``. In Beamer PDF, emits a themed QR + watch link card; in EPUB3 and
  Confluence, emits a clean link card or optional ``widget`` macro.

Layout, Callout & Typography Directives
---------------------------------------

* **``.. slide-columns::`` & ``.. slide-column::``**: Responsive CSS Grid columns
  in HTML and synchronized ``minipage`` columns in Beamer PDF. ``slide-columns``
  accepts ``:widths:`` (e.g. ``1 1`` or ``2 1``), ``:align:`` (``top``, ``center``,
  ``bottom``), and ``:class:``; ``slide-column`` accepts ``:width:`` and ``:class:``.
* **``.. slide-box:: [Title]``**: Themed callout card supporting ``:title:``,
  ``:class:``, and ``:tone:`` across all 7 semantic swatches: ``surface``,
  ``primary``, ``secondary``, ``info``, ``success``, ``warning``, and ``danger``.
* **``.. fragment::``**: Incremental reveal container. ``:effect:`` supports
  ``fade-in``, ``fade-up``, ``fade-down``, ``zoom-in``, ``highlight``,
  ``strike``, and ``typewriter``; ``:index:`` sets explicit reveal order.
* **``.. notes::``**: Speaker notes shown in the HTML Notes drawer (``S`` or
  **Notes** button), Reveal speaker popup view, Beamer ``handout`` /
  ``show_notes`` output, EPUB note boxes, and Confluence ``expand`` macros.
* **``.. slide-text:: [Text]``**: Block kinetic typography container supporting
  ``:effects:``, ``:font:``, ``:size:``, ``:color:``, ``:bg:``, ``:align:``
  (``left``, ``center``, ``right``), and ``:class:``.

Roles Reference
===============

* **``:slide-fx:`effects|text```**: Applies one or more comma-separated style
  effects and key/value parameters to inline text inside slides:

  - Style tokens: ``gradient``, ``glow``, ``outline``, ``highlight``, ``shadow``,
    ``badge``, ``fit``, ``strike``, ``blur-in``, ``pulse``, ``typewriter``
  - Semantic tones: ``primary``, ``secondary``, ``info``, ``success``,
    ``warning``, ``danger`` (pairs cleanly with ``badge`` for colored pill tags)
  - Parameters: ``color:<hex|dd:key>``, ``bg:<hex|dd:key>``, ``font:<Family>``,
    ``size:<xs|sm|md|lg|xl|2xl|3xl|4xl>``, ``tone:<name>``, ``delay:<val>``

* **``:prez-link:`Label <deck-id[/slide]>```** (alias **``:prez:``**): Creates a
  cross-document link that jumps directly into fullscreen presentation mode on
  any deck across the documentation set. Omit the angle-bracket label to use
  the target deck's title automatically. Append ``/h`` or ``/h.v`` (zero-based
  horizontal and vertical indices, e.g. ``dox-prez-showcase/2.1``) to open
  directly on a specific slide or vertical sub-slide. Resolved post-read across
  all builders, including HTML, EPUB3, LaTeX, and Confluence.

Three-Level Slide Transitions
=============================

Transitions resolve deterministically from narrowest to broadest scope
(``slide`` overrides ``deck``, which overrides ``conf.py``):

1. **Global (``conf.py``)**: ``doxtr_prez_transition``,
   ``doxtr_prez_transition_speed``, ``doxtr_prez_background_transition``.
2. **Local-Global (``.. presentation::``)**: ``:transition:``,
   ``:transition-speed:``, ``:background-transition:``.
3. **Inline Per-Slide (``.. slide::``)**: ``:transition:``,
   ``:transition-speed:``, ``:background-transition:`` — including explicit
   ``none`` to suppress inherited deck/global transitions on a single frame.

.. list-table:: Supported Transitions & LuaLaTeX Beamer Mapping
   :header-rows: 1
   :widths: 22 40 38

   * - Transition Spec
     - Reveal.js HTML Behavior
     - Beamer PDF Command
   * - ``none``
     - Instantaneous cut
     - *(no ``\trans*`` emitted)*
   * - ``fade``
     - Smooth cross-fade
     - ``\transfade[duration=...]``
   * - ``slide``
     - Horizontal slide push
     - ``\transpush[duration=..., direction=0]``
   * - ``convex``
     - 3D outward wipe
     - ``\transwipe[duration=..., direction=0]``
   * - ``concave``
     - 3D inward reverse wipe
     - ``\transwipe[duration=..., direction=180]``
   * - ``zoom``
     - Camera scale zoom
     - ``\transboxout[duration=...]``
   * - ``flip``
     - 180-degree horizontal Y-axis card flip
     - ``\transsplitverticalout[duration=...]``
   * - ``blur``
     - Optical Gaussian blur dissolve
     - ``\transdissolve[duration=...]``
   * - Asymmetric pair (e.g. ``zoom-in fade-out``)
     - Different entry and exit transitions
     - Entry transition mapped to matching ``\trans*``

Transition speeds map ``fast`` -> ``0.3s``, ``default`` -> ``0.6s``, and
``slow`` -> ``1.2s``.

Interactive Diagram Layer-Zoom Matrix
=====================================

.. list-table:: Diagram Format Capabilities Across Output Targets
   :header-rows: 1
   :widths: 16 42 42

   * - Format
     - HTML Interactive Controls & Zoom
     - Beamer PDF / EPUB3 / Confluence
   * - **D2** (``.d2``)
     - Multi-board switching across ``layers.*``, ``scenarios.*``, ``steps.*``; clickable SVG ``link:`` drill-down; breadcrumbs; wheel/button zoom; dark theme variant swap.
     - Single multipage PDF split cleanly per BFS board; zoomed ROI frames rendered and cropped to target shape bbox in Beamer PDF and expanded in EPUB/Confluence.
   * - **draw.io** (``.drawio``, ``.dio``)
     - Multi-page & layer SVG export (via headless ``drawio`` + Xvfb fallback); ``data-cell-id`` focus zoom.
     - Per-step PDF/SVG export with PDF MediaBox crop / SVG viewport zoom.
   * - **Raw SVG** (``.svg``)
     - Native DOM layer toggling via ``:layers:`` (matching ``<g id>`` / ``inkscape:label``) + camera focus zoom on any element ID or label text.
     - SVG-to-PDF conversion via ``rsvg-convert`` / Inkscape / CairoSVG + cropped zoom steps.
   * - **Mermaid** (``.mmd``)
     - Rendered SVG stage via ``mmdc`` with theme palette alignment and camera pan/zoom onto node IDs/labels.
     - Native PDF / SVG export embedded and cropped per ``.. zoom-step::``.
   * - **Graphviz** (``.dot``, ``.gv``)
     - Rendered SVG stage via ``dot`` with theme colors and shape focus camera zoom.
     - Vector PDF / SVG export with focus framing.
   * - **PlantUML** (``.puml``)
     - Rendered SVG stage via ``plantuml`` with element camera focus zoom.
     - Vector PDF / SVG export with focus framing.
   * - **Raster** (``.png``, ``.jpg``, ``.webp``)
     - Normalized / percentage ``x%,y%,w%,h%`` region-of-interest camera pan & zoom.
     - PIL/Graphics crop matching the exact normalized ROI rectangle cleanly.

Interactive HTML UX & Keyboard Shortcuts
========================================

* **Inline Player**: Every deck renders natively inside the document content
  area (no isolated full-page replacement required), preserving sidebar TOC,
  header search, and theme toggles. Multiple decks on the same page remain
  isolated via independent ``Reveal`` instances and resize dynamically via
  ``ResizeObserver`` and ``doxtr:layoutchange``.
* **Fullscreen Mode**: Click **Fullscreen** or focus the deck and press ``F`` to
  expand into an immersive full-viewport cinema shell (and request browser OS
  fullscreen when initiated by user gesture). Press ``Esc`` to back out of a
  diagram zoom level first, then overview/notes, then exit fullscreen cleanly.
* **Direct Deep-Linking**: Append ``?prez=<deck-id>`` (plus optional
  ``&slide=h`` or ``&slide=h.v``) or ``#prez:<deck-id>[/h.v]`` to any page URL,
  click the **Share Link** button in the deck toolbar, or author cross-links with
  ``:prez-link:``. Closing fullscreen automatically cleans ``?prez=`` /
  ``&slide=`` parameters from browser history without a page reload.
* **Reveal Keyboard Controls (when focused / fullscreen)**: ``ArrowLeft`` /
  ``ArrowRight`` (horizontal), ``ArrowUp`` / ``ArrowDown`` / ``Space`` (vertical
  & fragment steps), ``O`` (slide overview), ``S`` (speaker notes drawer / view),
  ``F`` (fullscreen toggle), ``Esc`` (zoom back / close modal / exit fullscreen).

Multi-Format Output Pipeline
============================

1. **HTML**: Offline vendored Reveal.js v5.2.0 MIT bundle + Doxtr token bridge CSS
   mapping ``--dd-*`` theme tokens dynamically across all 5 built-in themes +
   automatic ``@font-face`` CSS bundle when ``doxtr_prez_extra_fonts`` is set.
2. **LuaLaTeX Beamer PDF**: Generates a theme-matched ``beamerthemedoxtr.sty`` and
   ``<deck-id>.tex``, compiles with ``lualatex``, marks dark PDFs via
   ``doxtr_theme_core.mark_image_dark_ready`` so ``doxtr-pdf-layout-core``
   never double-inverts dark slides, and embeds ``frames``, ``pages``
   (``\includepdf``), or multi-column ``handout`` grids into the manual PDF.
   If ``lualatex`` is unavailable or ``doxtr_prez_beamer_compile = False``, emits
   clean ``tcolorbox`` slide summary frames so manual PDF builds still succeed.
3. **EPUB3**: Emits zero-JavaScript, strict XML-verified XHTML5 cards compatible
   with Apple Books dark mode, Calibre, and Kobo, including dual light/dark
   diagram variants when ``doxtr_color_scheme = "auto"``.
4. **Confluence**: Flattens decks during ``PrezConfluencePostTransform`` into clean
   Confluence Storage XML sections (``article``) or ``panel`` macros (``panels``)
   with collapsible ``expand`` speaker notes and standalone ``.svg`` attachments.

Standalone Builder & CLI
========================

Build standalone Beamer PDFs across an entire Sphinx documentation project using
either the ``prez-beamer`` (or ``beamer``) Sphinx builder or the ``doxtr-prez``
command-line interface:

.. code-block:: bash

   # Discover every deck across a Sphinx project or single .rst file
   doxtr-prez list path/to/docs

   # Export standalone themed Beamer PDFs directly from a project or single file
   doxtr-prez export-pdf source/extensions/prez/prez.rst -o ./_prez_pdf \
       --theme aubergine --dark --aspect-ratio 16:9

   # Export TeX sources without invoking lualatex or native PDF transitions
   doxtr-prez export-pdf . -o ./_prez_tex --deck dox-prez-showcase \
       --no-transitions --tex-only

   # Invoke the standalone Sphinx builder directly
   sphinx-build -b prez-beamer source build/beamer

All options supported by ``doxtr-prez export-pdf``:

* ``-o, --output PATH``: Output directory (default: ``./_prez_pdf``).
* ``--theme TEXT``: Doxtr brand theme name for single-file exports (e.g. ``aubergine``, ``lcars``, ``grid``, ``solarized``, ``core``).
* ``--dark``: Compile Beamer PDFs using the active theme's dark palette.
* ``--deck TEXT``: Compile only the presentation matching this ``:id:``.
* ``--aspect-ratio [16:9|16:10|4:3]``: Override Beamer frame aspect ratio.
* ``--transitions / --no-transitions``: Enable or strip ``\trans*`` PDF page transitions.
* ``--tex-only``: Write ``beamerthemedoxtr.sty``, ``<deck-id>.tex``, and copied assets without running ``lualatex``.
