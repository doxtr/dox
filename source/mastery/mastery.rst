.. index:: Theme Mastery, Custom Theming

#######
Mastery
#######

.. only:: html or epub

   .. image:: ../assets/parts/part4_panda_mastery.png
      :alt: Giant panda artisan holding a brush beside a wooden painter's palette and color swatches
      :align: center
      :width: 360px
      :class: dox-part-hero

This Part teaches **custom theming from end to end** — from designing a
reusable **color and typography theme** in pure Python without writing any
layout code, all the way to building your own **structural layout theme core**
for HTML, LuaLaTeX PDF, or EPUB3 that stays completely independent of brand
colors and fonts.

Two Orthogonal Layers
=====================

Doxtr deliberately splits theming into two decoupled layers managed by
``doxtr-theme-core``:

1. **Layer 1 — Color, Font & Brand Themes** (:doc:`color-themes`):
   Data-driven ``ThemeSpec`` packages (such as ``doxtr-theme-aubergine`` or
   ``doxtr-theme-solarized``) define light and dark palettes, font families,
   brand logos, Pygments styles, and AI authoring guidance. Because they never
   redefine page chrome, box geometry, or margins, a color theme takes only one
   Python module plus optional font/logo assets and automatically works across
   every existing layout core.

2. **Layer 2 — Layout & Renderer Theme Cores** (:doc:`layout-themes-html`,
   :doc:`layout-themes-pdf`, :doc:`layout-themes-epub`):
   Output-specific layout cores (such as ``doxtr-html-theme-core`` /
   ``doxtr-html-theme-aubergine``, ``doxtr-pdf-theme-core`` /
   ``doxtr-pdf-theme-aubergine``, and ``doxtr-epub-theme-core`` /
   ``doxtr-epub-theme-aubergine``) define HTML templates, CSS rules, LuaLaTeX
   ``.tex_t`` structures, and EPUB3 stylesheets. By reading **only** semantic
   ``--dd-*`` custom properties and ``dd:`` color expressions, any layout core
   can be reskinned at build time by Aubergine, Solarized, or your own brand
   colors.

.. d2:: theming_architecture.d2
   :caption: Separation between Brand ThemeSpec packages and Format Layout Theme Cores
   :width: 92%

.. stylebox:: tip
   :title: Choosing the Right Layer
   :tone: info

   - Want to apply your company's colors, dark mode, fonts, and logo across HTML,
     PDF, and EPUB? Create a **Color & Typography Theme** (:doc:`color-themes`).
   - Want to redesign page headers, sidebars, LuaLaTeX ``tcolorbox`` geometry,
     title-page framing, or EPUB typography rules while staying themeable by any
     color palette? Create a **Layout Theme Core** (:doc:`layout-themes-html`,
     :doc:`layout-themes-pdf`, :doc:`layout-themes-epub`).

.. toctree::
   :maxdepth: 4

   architecture
   color-themes
   layout-themes-html
   layout-themes-pdf
   layout-themes-epub
   testing-and-packaging
