.. index:: Draw.io, Diagrams; Draw.io

Draw.io
=======

``doxtr-drawio`` is the Doxtr-maintained ``sphinxcontrib-drawio`` package,
providing the ``.. drawio-image::`` and ``.. drawio-figure::`` directives to
embed :file:`.drawio` diagrams directly in reStructuredText files across HTML,
EPUB3, and LaTeX/PDF builders.

Install with:

.. code-block:: bash

   pip install doxtr-drawio

.. important::

   When running inside headless containers (such as ``doxtr/reactor``), configure
   headless Xvfb and GPU flags in :file:`conf.py` so Draw.io's Electron runtime
   does not hang:

.. code-block:: python

    extensions = [
        # ...
        "sphinxcontrib.drawio",
    ]

    #################################
    #     Draw.io configuration     #
    #################################

    drawio_headless = True
    drawio_no_sandbox = True
    drawio_disable_gpu = True
    drawio_builder_export_format = {
        "html": "svg",
        "epub": "svg",
        "latex": "pdf",
        "latexpdf": "pdf",
        "docx": "png",
    }
    drawio_default_export_scale = 100
    drawio_default_transparency = True
    # --- END Draw.io CONFIGURATION ---

Dark Mode Variant Pairing
-------------------------

When ``doxtr-theme-core`` is active, authoring a companion
``example_dark.drawio`` alongside ``example.drawio`` automatically swaps in the
dark diagram during dark PDF builds and live HTML/EPUB light/dark switching.

Local Privacy-Friendly Container
--------------------------------

To edit diagrams locally without uploading files to external servers, start a
local draw.io container with :command:`podman`:

.. code-block:: shell

    podman run -it --rm --name="draw" -p 8080:8080 -p 8443:8443 docker.io/jgraph/drawio

Open http://localhost:8080 in your browser, design your diagram, and choose
:menuselection:`Where --> Download` in ``.drawio`` format.

.. image:: img/save-drawio.png
   :alt: Save draw.io diagram

.. note:: Run the editor container on the host rather than inside a devcontainer.

Embedding Diagrams
------------------

Save the file into your documentation tree (for example
:download:`example.drawio <img/example.drawio>`) and embed it with
``.. drawio-image::``:

.. code-block:: rst

    .. drawio-image:: example.drawio
       :page-index: 0
       :export-scale: 150

Which renders as:

.. drawio-image:: img/example.drawio

Use ``.. drawio-figure::`` to attach a figure caption and cross-reference
target:

.. code-block:: rst

    .. drawio-figure:: example.drawio
       :alt: Example draw.io diagram with figure directive
       :name: example-diagram

       This is an example draw.io diagram with figure directive.

Which renders as:

.. drawio-figure:: img/example.drawio
   :alt: Example draw.io diagram with figure directive
   :name: example-diagram

   This is an example draw.io diagram with figure directive.

Multi-Page & Layer Selection Options
------------------------------------

``.. drawio-image::`` and ``.. drawio-figure::`` also support targeting specific
pages and layers inside multi-tab :file:`.drawio` files:

- ``:page-index:`` — 0-based page index (default ``0``)
- ``:page-name:`` — select tab by name (mutually exclusive with ``:page-index:``)
- ``:layer-selection:`` — comma-separated 0-based layer indices to export
- ``:format:`` — per-directive override (``svg``, ``png``, ``jpg``, or ``pdf``)
- ``:export-scale:`` / ``:export-width:`` / ``:export-height:`` / ``:transparency:``

Confluence Export
-----------------

When building for ``confluence`` or ``singleconfluence``, ``doxtr-drawio``
coordinates with ``doxtr-theme-core`` capability detection:

- **``drawio_confluence_mode``** (default ``"auto"``): When a Confluence draw.io
  plugin is detected (or configured via ``doxtr_confluence_plugins["drawio"]``
  or ``drawio_confluence_macro``), attaches the original :file:`.drawio` XML
  source file directly to the Confluence page alongside a native
  ``<ac:structured-macro ac:name="drawio">`` macro instead of flattening it into
  an image. Without the plugin, falls back cleanly to standalone ``svg`` (when
  supported) or ``png``.
- **``drawio_confluence_macro``** (default ``None``): Explicit macro name override
  when exporting raw ``.drawio`` attachments.
