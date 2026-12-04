**************
doxtr-asciidoc
**************

``doxtr-asciidoc`` adds a Sphinx builder that exports Sphinx documentation trees
to clean Asciidoctor-compatible and Antora-friendly AsciiDoc (``.adoc``) files.

Key Features
============

- Pre-renders Draw.io, PlantUML, D2, and ``sphinx_diagrams`` graphics to PNG/SVG
  assets and pre-renders math expressions cleanly.
- Generates ``nav.adoc`` reflecting the ``toctree`` hierarchy.
- Supports ``sphinx-needs``, ``doxtr-xlink``, ``sphinxcontrib.bibtex``,
  ``sphinxcontrib.openapi``, and ``sphinxcontrib.httpdomain``.

Configuration & Build
=====================

Add ``"doxtr_asciidoc"`` to ``extensions`` in :file:`conf.py`:

.. code-block:: python

   extensions = [
       "doxtr_asciidoc",
   ]

   doxtr_asciidoc_image_format = "png"
   doxtr_asciidoc_debug_comments = True
   doxtr_asciidoc_generate_nav = True
   doxtr_asciidoc_source_highlighter = "auto"

Build AsciiDoc output using:

.. code-block:: bash

   doxtr build --builder asciidoc
   # or
   sphinx-build -b asciidoc source/ build/asciidoc/
