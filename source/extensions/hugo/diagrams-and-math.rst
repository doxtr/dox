Diagrams and math
=================

doxtr-hugo pre-renders diagrams and math to static images so the emitted Hugo
site needs no modules, render hooks, or client-side JavaScript. SVG is preferred
and PNG is the portable fallback.

Diagram backends
----------------

Diagrams are detected by node type and rendered by invoking the matching
external binary:

================  ====================  =============================
Diagram           Backend binary        Notes
================  ====================  =============================
PlantUML          ``plantuml``          Rendered via ``-pipe``.
Graphviz          ``dot``               Rendered via ``-T<fmt>``.
Mermaid           ``mmdc``              Mermaid CLI; optional.
================  ====================  =============================

These binaries are **not** Python dependencies. The builder only invokes them
when present on ``PATH``.

Format policy
-------------

The output format for each rendered diagram follows
``doxtr_hugo_image_format`` and ``doxtr_hugo_raster_fallback``:

- ``auto`` (the default) prefers SVG when the backend can produce it safely, and
  falls back to the raster format (PNG by default) otherwise.
- Setting ``doxtr_hugo_image_format`` to ``svg``, ``png``, or ``webp`` forces
  that format, still subject to backend capability.
- Setting ``doxtr_hugo_process_images = True`` forces raster output so Hugo's
  own asset pipeline can post-process the images.

Rendered assets are content-hashed (for example ``diagram-abc123.svg``) so they
are de-duplicated and cache-busted, and co-located next to the page that uses
them (in leaf-bundle mode).

Graceful degradation
---------------------

When a diagram backend binary is missing, behaviour is controlled by
``doxtr_hugo_on_missing_backend``:

- ``warn-passthrough`` (default): emit a warning and pass the diagram source
  through as a fenced code block so no content is lost.
- ``warn-skip``: emit a warning and drop the diagram.
- ``error``: fail the build.

Math
----

Math rendering follows ``doxtr_hugo_math``:

- ``png`` (default): formulas are pre-rendered to transparent PNG images via
  matplotlib. No client-side JavaScript and no extra binary beyond matplotlib.
- ``mathjax``: inline (``\( ... \)``) and block (``$$ ... $$``) delimiters are
  emitted verbatim for a client-side MathJax setup provided by your theme.
- ``mathml-passthrough``: MathML is emitted verbatim (degrading to a minimal
  ``<math><mtext>`` wrapper when no MathML is available).

Example
-------

.. code-block:: python

   # conf.py — prefer SVG diagrams, keep PNG as the raster fallback,
   # and never fail the build if a diagram backend is missing.
   doxtr_hugo_image_format = "auto"
   doxtr_hugo_raster_fallback = "png"
   doxtr_hugo_on_missing_backend = "warn-passthrough"
   doxtr_hugo_math = "png"
