************************************
Theming Architecture & Token Engine
************************************

Every Doxtr theme — whether a pure color specification or a full HTML/PDF/EPUB
layout core — communicates through the contracts exposed by
``doxtr_theme_core``.

Core Data Models & Registry APIs
================================

``doxtr_theme_core`` models a brand identity as an immutable
:class:`~doxtr_theme_core.ThemeSpec` dataclass registered in the global
:class:`~doxtr_theme_core.ThemeRegistry`:

- :class:`~doxtr_theme_core.ColorPalette`: Holds semantic light or dark colors
  (``primary``, ``secondary``, ``info``, ``success``, ``warning``, ``danger``,
  ``page``, plus optional ``text``, ``text_muted``, ``surface``,
  ``surface_alt``, ``border``, ``accent``, and arbitrary ``extra`` swatch dict).
- :class:`~doxtr_theme_core.FontSpec`: Holds LaTeX ``fontspec`` names/options
  (``main_font``, ``sans_font``, ``mono_font``, ``main_font_size``), CSS font
  stacks (``css_body_stack``, ``css_heading_stack``, ``css_mono_stack``), and
  optional bundled font directories (``fonts_dirs``, ``registered_families``,
  ``heading_fonts``).
- :class:`~doxtr_theme_core.BrandConfig`: Holds brand metadata (``name``,
  ``display_name``, ``short_name``, ``logo_light``, ``logo_dark``, ``favicon``,
  ``tagline``, ``footer_text``, ``repository_url``).
- :class:`~doxtr_theme_core.ThemeSpec`: Combines ``name``, ``light``, ``dark``,
  ``fonts``, ``branding``, ``default_layout`` (e.g. ``"core"`` or ``"atlas"``),
  ``dark_strategy`` (``"auto"``), ``wcag_level`` (default ``4.5``),
  ``ai_guidance``, ``html_options``, ``pdf_defaults``, ``epub_options``,
  ``swift_options``, ``pygments_style``, and ``pygments_dark_style``.

Orchestration & Inspection Functions
------------------------------------

.. list-table:: ``doxtr_theme_core`` Public Registry Helpers
   :header-rows: 1
   :widths: 42 58

   * - Function
     - Purpose
   * - ``register_brand_theme(spec)``
     - Registers a :class:`ThemeSpec` globally by ``spec.name``.
   * - ``register_layout(fmt, name, ext, *, html_theme_name=None, priority=100)``
     - Maps ``("html"|"pdf"|"epub"|"swift", layout_name)`` to a Sphinx extension and optional Sphinx theme name.
   * - ``setup_brand_theme(app, brand_name)``
     - Activates ``brand_name`` and auto-loads matching ``default_layout`` or ``-core`` fallback layouts.
   * - ``activate_brand_theme(app, brand_name)``
     - Applies a brand without auto-loading other format layouts (used by standalone HTML/EPUB layouts).
   * - ``get_active_theme(config)``
     - Returns the resolved active :class:`ThemeSpec` for the current build.
   * - ``has_explicit_brand_config(config)``
     - Returns ``True`` when the user explicitly selected ``doxtr_theme_brand`` or ``doxtr_theme_spec``.
   * - ``resolve_theme_palettes(config)``
     - Returns ``(spec, light_checked, dark_checked, wcag_level, wcag_debug, scheme)``.
   * - ``resolve_container_colors(palette, ...)``
     - Computes a complete WCAG-verified color bundle (header, surface, muted, links, accents) for cards and boxes.

Semantic Palette Keys
=====================

Color themes supply semantic tokens rather than styling individual UI elements
directly:

.. list-table:: Canonical Semantic Palette Tokens
   :header-rows: 1
   :widths: 22 78

   * - Key
     - Role Across Builders
   * - ``primary``
     - Brand primary accent, chapter headings, table headers, primary buttons.
   * - ``secondary``
     - Hyperlinks, section headings, secondary badges, chord annotations.
   * - ``accent``
     - Highlights, rule lines, active indicators, callout accents.
   * - ``info`` / ``success`` / ``warning`` / ``danger``
     - Semantic status, admonition headers, validation/risk cards.
   * - ``page``
     - Document canvas background (``#FFFFFF`` light, ``#111015`` Aubergine dark).
   * - ``text`` / ``text_muted``
     - Body copy and secondary labels/metadata.
   * - ``surface`` / ``surface_alt``
     - Card/callout backgrounds, alternating table stripes, nested container fills.
   * - ``border``
     - Dividers, hairlines, frame strokes, table grid lines.
   * - ``extra`` (dict)
     - Arbitrary custom tokens (e.g. ``link``, ``code_bg``, ``code_fg``, or named swatches like ``base03``) exposed both to ``dd:<key>`` and ``--dd-<key>``.

When ``resolve_wcag_palette`` runs, it automatically derives contrast-safe
``on_primary``, ``on_secondary``, ``on_accent``, ``on_info``, ``on_success``,
``on_warning``, ``on_danger``, and page-blended ``tint_success``,
``tint_danger``, ``tint_warning``, and ``tint_info`` tokens.

The ``dd:`` Color DSL (LaTeX/PDF & Extensions)
==============================================

Configuration dictionaries in ``doxtr_theme_defaults``, ``doxtr_music_typography``,
and custom extensions express colors dynamically using the ``dd:`` mini-language
resolved by :func:`doxtr_theme_core.resolve_color`:

.. list-table:: ``dd:`` Expression Syntax Reference
   :header-rows: 1
   :widths: 38 62

   * - Expression
     - Meaning
   * - ``dd:primary`` / ``dd:surface`` / ``dd:page``
     - Looks up the token from the active (light or dark) semantic palette.
   * - ``dd:#FFCC00:lighten:25``
     - Applies a color operation directly to an inline hex literal.
   * - ``dd:primary:lighten:20`` / ``dd:primary:darken:25``
     - Brightens or darkens the resolved hex color by ``N`` percent.
   * - ``dd:info:tint:15``
     - Blends ``15%`` of ``info`` with ``85%`` of the active ``page`` background.
   * - ``dd:primary:contrast:fg:page``
     - Adjusts ``page``-compatible foreground contrast against ``primary`` (or append ``:aa``, ``:aaa``, or a ratio such as ``:7.0``).
   * - ``dd:text:contrast:bg:surface``
     - Adjusts a background color to satisfy WCAG contrast against ``text``.
   * - ``dd:this:title_icon_box_background_color:contrast:fg:page``
     - References another resolved key in the same config dictionary, preventing duplication.

Custom operations can be added at runtime via
``doxtr_theme_core.register_color_operation(name, fn)``.

CSS Custom Properties (HTML & EPUB3)
====================================

For web and e-book builders, :func:`doxtr_theme_core.generate_css_tokens`
writes ``_static/doxtr-tokens.css`` (and EPUB's static hex counterpart
``_static/doxtr-epub-tokens.css``) exposing uniform ``--dd-*`` variables:

- **Brand & Semantic Pairs**: ``--dd-primary``, ``--dd-on-primary``,
  ``--dd-secondary``, ``--dd-on-secondary``, ``--dd-accent``, ``--dd-on-accent``,
  ``--dd-info``, ``--dd-on-info``, ``--dd-success``, ``--dd-on-success``,
  ``--dd-warning``, ``--dd-on-warning``, ``--dd-danger``, ``--dd-on-danger``,
  ``--dd-tint-success``, ``--dd-tint-danger``, ``--dd-tint-warning``,
  ``--dd-tint-info``.
- **Surfaces & Typography**: ``--dd-bg``, ``--dd-surface``, ``--dd-surface-alt``,
  ``--dd-text``, ``--dd-text-muted``, ``--dd-border``, ``--dd-link``,
  ``--dd-code-bg``, ``--dd-code-fg``.
- **Font Stacks**: ``--dd-font-sans``, ``--dd-font-heading``, ``--dd-font-mono``,
  and optional ``--dd-font-heading-<level>`` (e.g. ``--dd-font-heading-chapter``).

In HTML builds, ``--dd-*`` properties automatically emit modern
``light-dark(light, dark)`` declarations backed by ``@media (prefers-color-scheme: dark)``
and explicit ``html[data-color-scheme="light"|"dark"]`` / ``<meta name="color-scheme">``
overrides for zero-FOUC toggling.

Dark Asset Pipeline
===================

- **Hand-authored variants**: Place ``diagram_dark.<ext>`` beside
  ``diagram.<ext>``. In LaTeX dark builds, ``doxtr_theme_core.swap_dark_sources``
  substitutes it automatically for registered directives (``uml``, ``mermaid``,
  ``drawio``, ``drawio-figure``, ``drawio-image``, ``include``, ``literalinclude``,
  ``raw``); in HTML and EPUB, the image processors wire
  ``data-doxtr-light-src`` / ``data-doxtr-dark-src`` (or EPUB dark CSS selectors)
  to the verbatim ``_dark`` sibling.
- **Automatic dark adaptation**: When no ``_dark`` sibling exists, grayscale
  diagrams and bright-background SVGs/PNGs are automatically adapted unless
  excluded by ``doxtr_image_exclude_patterns`` or Sphinx image classes
  ``no-auto-image-adapt``, ``only-light``, or ``only-dark``.

Layout Resolution Precedence
============================

For each output format (``html``, ``pdf``, ``epub``, and registered custom
targets), :func:`doxtr_theme_core.setup_brand_theme` resolves the active
layout in strict descending precedence (and ``autoload_configured_layouts``
honors ``doxtr_layout`` / ``doxtr_<fmt>_layout`` when using bare
``doxtr_theme_core``):

1. Explicit config override: ``doxtr_<fmt>_layout`` or ``doxtr_layout`` (or explicit ``html_theme`` / ``epub_theme``; set ``"none"`` to disable).
2. Custom layout listed in ``extensions`` (for example ``doxtr_html_layout_user`` or ``doxtr_pdf_layout_user``).
3. Active ``default_layout`` (via ``doxtr.layouts`` entry points / registered layout, or convention package ``doxtr_<fmt>_layout_<name>`` when ``doxtr_autoload_layouts = True``). ``ThemeSpec.default_layout`` defaults to ``"atlas"`` so all new brand themes automatically use Atlas when no other layout is specified (or when a custom ``default_layout`` is unavailable).
4. Minimal structural fallback: ``doxtr_<fmt>_layout_core`` (explicitly kept as the default for bare ``DEFAULT_CORE_THEME_SPEC``, and used whenever Atlas is not installed).
