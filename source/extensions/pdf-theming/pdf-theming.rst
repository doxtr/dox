***********
PDF Theming
***********

Doxtr PDF output builds on ``doxtr-theme-core``, ``doxtr-pdf-layout-core``, and
the **Atlas** PDF layout (``doxtr-pdf-layout-atlas``), styled by built-in
**Aubergine** (``doxtr-theme-aubergine``) and **Solarized**
(``doxtr-theme-solarized``) suites to produce dual light and dark LuaLaTeX PDFs
from a single semantic palette.

.. seealso::

   - :doc:`../../guide/theming` for configuring built-in themes and mixing
     layouts per output format.
   - Part IV (:doc:`../../mastery/mastery`) and specifically
     :doc:`../../mastery/layout-themes-pdf` for creating your own custom PDF
     layout theme cores and ``.tex_t`` templates.

Quick Configuration
===================

Multi-format Aubergine configuration (HTML + PDF + EPUB together):

.. code-block:: python

   extensions = ["doxtr_theme_aubergine"]

   # Select scheme on demand (also controllable via -D doxtr_color_scheme=dark)
   doxtr_color_scheme = "light"

Standalone or mix-and-match configuration (pair Atlas PDF with another
HTML theme such as ``pydata_sphinx_theme`` or ``doxtr_core``, or switch to
``doxtr_theme_solarized``):

.. code-block:: python

   extensions = ["doxtr_pdf_layout_atlas"]  # or ["doxtr_pdf_layout_core"]
   html_theme = "pydata_sphinx_theme"          # or "doxtr_core" with shared colors

Title Pages & Part Dividers
===========================

Use ``doxtr_title_page`` and ``doxtr_parts`` in :file:`conf.py` to supply light
and dark cover artwork and per-part divider illustrations:

.. code-block:: python

   latex_toplevel_sectioning = "part"

   doxtr_title_page = {
       "light": {
           "background_image": "assets/title_bg.png",
           "page_color": "dd:dark_aubergine",
           "color_opacity": "0.20",
           "subtitle": "User Guide, Extensions & Theme Mastery",
       },
       "dark": {
           "background_image": "assets/title_bg_dark.png",
           "page_color": "dd:dark_aubergine",
           "color_opacity": "0.18",
           "subtitle": "User Guide, Extensions & Theme Mastery",
       },
   }

   doxtr_parts = {
       "light": {1: {"image": "assets/parts/part1_panda_guide.png"}},
       "dark": {1: {"image": "assets/parts/part1_panda_guide_dark.png"}},
   }

Build both variants with:

.. code-block:: bash

   doxtr build pdf
   # Produces:
   #   build/latex/doxtr-light.pdf
   #   build/latex/doxtr-dark.pdf

Live Stylebox Example
=====================

.. stylebox:: note
   :title: Aubergine PDF Stylebox
   :tone: info

   This container adapts cleanly to light and dark PDFs as well as HTML,
   EPUB3, and Confluence builds.
