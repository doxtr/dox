.. _slice-getting-started:

Getting Started with doxtr-slice
********************************

Installation
============

Install the Sphinx extension and slicing engine on its own, or add the CLI,
interactive Textual TUI, and ``doxtr-cli`` build orchestration extras:

.. code-block:: bash

   # Core slicer + Sphinx extension
   pip install doxtr-slice

   # With the doxtr-slice / slice CLI
   pip install "doxtr-slice[cli]"

   # With CLI + interactive Textual TUI
   pip install "doxtr-slice[cli,tui]"

   # Pair with doxtr-cli (0.4.0+) for doxtr --slice builds, cleaning, and serving
   pip install "doxtr-cli[slice]"

Zero-Touch Shim vs. Explicit Extension
======================================

You do **not** need to edit your knowledge base's :file:`conf.py` to slice it:

- **Zero-touch mode (default with CLI & ``doxtr build --slice``)**: When
  ``doxtr_slice`` is absent from ``extensions`` in :file:`conf.py`,
  ``doxtr-slice`` and ``doxtr-cli`` automatically generate a tiny temporary
  ``-c`` confdir shim (such as ``.slice-conf/conf.py``) that imports your
  project's :file:`conf.py` cleanly and appends ``"doxtr_slice"``. Normal,
  unsliced builds remain completely unaffected.
- **Explicit mode (optional)**: Add ``"doxtr_slice"`` to ``extensions`` in
  :file:`conf.py` if you invoke ``sphinx-build`` directly with
  ``-D slice_config=slices/my-brief.toml``:

.. code-block:: python
   :caption: conf.py (optional explicit activation)

   extensions = [
       "doxtr_theme_aubergine",
       "doxtr_xlink",
       "doxtr_slice",
   ]

Five-Minute Walkthrough
=======================

Suppose you want to send a concise reader focused on **getting started**, **image
embedding**, and **D2 diagrams** out of this repository (`dox`).

1. Inspect the Knowledge Base Tree
----------------------------------

List documents, nested section slugs, and attached assets:

.. code-block:: bash

   doxtr-slice tree --depth 4

Each document displays its docname (such as ``guide/getting-started`` or
``basics/images/images``) and every selectable section path underneath it (such
as ``what-is-doxtr`` or ``image-directive``).

2. Curate a Profile (TUI or ``init``)
-------------------------------------

Either launch the interactive three-pane TUI to toggle checkboxes, reorder the
outline, preview unresolved references, and write the TOML profile:

.. code-block:: bash

   doxtr-slice tui

Or scaffold a profile on the command line (or copy the live
:file:`slices/diagrams-primer.toml` profile included in ``dox``):

.. code-block:: bash

   doxtr-slice init diagrams-primer \
     --structure custom \
     --title "Doxtr Diagrams & Getting Started Primer" \
     --include extensions/diagrams/d2/d2

Edit :file:`slices/diagrams-primer.toml` to cherry-pick exact subsections or group
chapters cleanly (see :doc:`configuration`).

3. Audit Kept Docs & Links Before Building
------------------------------------------

Check which documents, partial sections, and cross-references to excluded pages
were detected:

.. code-block:: bash

   doxtr-slice inspect diagrams-primer

4. Compile HTML, Light/Dark PDF, and EPUB3
------------------------------------------

Run a full isolated slice build via ``doxtr-cli`` or the standalone
``doxtr-slice build`` command:

.. code-block:: bash

   # Recommended: full Doxtr pipeline (HTML, light/dark PDF, EPUB3, downloads, verification)
   doxtr build --slice diagrams-primer --clean --verify

   # Serve only the sliced HTML build locally
   doxtr serve --slice diagrams-primer --watch

   # Or compile and zip directly via doxtr-slice
   doxtr-slice build diagrams-primer --format all --clean --zip

Outputs land cleanly in ``build/slices/diagrams-primer/``, leaving the full site
under ``build/html/`` untouched.

5. Export an Editable Standalone Sphinx Project
-----------------------------------------------

Need to hand over raw editable sources instead of rendered HTML/PDF/EPUB?

.. code-block:: bash

   doxtr-slice export diagrams-primer --out ./dist/diagrams-primer
   sphinx-build -b html ./dist/diagrams-primer/source ./dist/diagrams-primer/build/html

.. tip::

   Try this right inside the ``dox`` repository root! This project already ships
   ``slices/diagrams-primer.toml`` and configures ``[slices]`` in :file:`doxtr.toml`.
