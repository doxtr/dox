***********
PDF Theming
***********

Doxtr PDF output builds on ``doxtr-theme-core``, ``doxtr-pdf-theme-core``, and
the default ``doxtr-theme-aubergine`` / ``doxtr-pdf-theme-aubergine`` suite to
produce dual light and dark LuaLaTeX PDFs from a single semantic palette.

See :doc:`../../guide/theming` for the complete architecture guide covering
``doxtr-theme-core``, CSS/LaTeX token generation, custom ``-user`` renderers,
and AI style guidance.

Quick Configuration
===================

Multi-format Aubergine configuration (HTML + PDF + EPUB together):

.. code-block:: python

   extensions = ["doxtr_theme_aubergine"]

   # Select scheme on demand (also controllable via -D doxtr_color_scheme=dark)
   doxtr_color_scheme = "light"

Standalone or mix-and-match configuration (pair Aubergine PDF with another
HTML theme such as ``pydata_sphinx_theme`` or ``doxtr_core`` while sharing
optional custom colors via ``doxtr_semantic_palette``):

.. code-block:: python

   extensions = ["doxtr_pdf_theme_aubergine"]  # or ["doxtr_pdf_theme_core"]
   html_theme = "pydata_sphinx_theme"          # or "doxtr_core" with shared colors

See :doc:`../../guide/theming` for all loading modes, mixing and matching
layouts per format, and sharing one color theme across multiple layout themes.

Build both variants with:

.. code-block:: bash

   make latexpdf
   # Produces:
   #   build/latex/doxtr-light.pdf
   #   build/latex/doxtr-dark.pdf

Live Stylebox Example
=====================

.. stylebox:: note
   :title: Aubergine PDF Stylebox
   :tone: info

   This container adapts cleanly to light and dark PDFs as well as HTML and
   Confluence builds.
