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

.. code-block:: python

   extensions = ["doxtr_theme_aubergine"]

   # Select scheme on demand (also controllable via -D doxtr_color_scheme=dark)
   doxtr_color_scheme = "light"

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
