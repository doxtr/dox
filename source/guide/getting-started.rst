***************
Getting Started
***************

This guide explains what Doxtr is, how the **Doxtr Reactor** container runtime
is structured, and how to build HTML, dual light/dark PDFs, and query the built-in
smart full-text search engine.

What is Doxtr?
==============

Doxtr layers four capabilities cleanly over standard Sphinx:

1. **Universal Theming & Brand Orchestration** (``doxtr-theme-core``,
   ``doxtr-theme-aubergine``): Define light/dark semantic palettes, typography,
   ``.. stylebox::`` callouts, and AI authoring guidance in one place and emit
   HTML, LuaLaTeX PDF, and EPUB (plus future Swift outputs) cleanly. For
   HTML-only builds, setting ``html_theme = "doxtr_aubergine"`` auto-loads the
   theme without any ``extensions`` entry (see :doc:`theming`).
2. **Rich Domain Extensions**: Embed D2 and Draw.io diagrams, PlantUML Gantt
   roadmaps (``doxtr-roadmap``), cross-referenced bookmarks (``doxtr-xlink``),
   synced task management (``doxtr-doto``), sheet music (``doxtr-music``), and
   computed CSV tables (``doxtr-dynacsv``).
3. **Additional Exporters & AI Tooling**: Export documentation trees to Hugo
   (``doxtr-hugo``), AsciiDoc (``doxtr-asciidoc``), Confluence
   (``sphinxcontrib-confluencebuilder``), or fail-closed dual-store ChromaDB RAG
   indices (``doxtr-rag``).
4. **Doxtr Reactor Container**: Pre-packages Python 3.14, Sphinx 9, full TeX
   Live with LuaLaTeX, Ubuntu/Lato fonts, PlantUML, D2, Draw.io + Xvfb, and
   Node.js in a single reproducible image.

Installation & Container Workflow
=================================

Run builds directly inside the ``doxtr/reactor`` devcontainer or locally using a
virtual environment with the editable ``-dev`` packages:

.. code-block:: bash

   alias dx='podman run --rm -it -v "$(pwd):/workspaces" doxtr/reactor'
   pip install doxtr-theme-aubergine doxtr-html-theme-aubergine doxtr-pdf-theme-aubergine

Project Layout
--------------

Doxtr repositories use a twin-directory layout:

- ``<project>-dev/``: Active private development repository containing tests,
  tooling, and local scripts.
- ``<project>-dev/master-repo/``: Git-ignored clean checkout of the public
  package without internal AI agent configuration artifacts.

Building HTML and Dual Light/Dark PDFs
======================================

In a Doxtr project configured with ``doxtr_theme_aubergine`` and
``html_theme = 'doxtr_aubergine'``:

.. code-block:: bash

   # Build HTML with live light/dark CSS tokens and smart search index
   make clean && make html

   # Build BOTH light and dark PDFs -> build/latex/doxtr-light.pdf & doxtr-dark.pdf
   make latexpdf

You can also target a single mode during iteration:

.. code-block:: bash

   make latexpdf-light
   make latexpdf-dark

.. stylebox:: tip
   :title: Visual Verification Tip
   :tone: info

   Toggle the HTML header theme button (``◐``) to inspect light and dark mode
   live in any browser, or press ``/`` (or ``Ctrl+K``) to open the smart search
   modal.

Smart Search Engine (Aubergine)
===============================

``doxtr-html-theme-aubergine`` compiles a build-time positional inverted index
(``_static/doxtr-search-index.json``) and ships a zero-dependency client engine
that supports German/diacritic orthography folding and DevonTHINK-inspired
operators.

Diacritic & Orthography Folding
-------------------------------

Tokens are folded both by stripping combining marks and by expanding German
umlaut digraphs (and ``ß`` to ``ss``). For example, documenting European
cultural heritage:

   Der König besuchte ein altes Café an der Schlossstraße.

Matches seamlessly whether you search for ``konig``, ``koenig``, ``König``,
``schlossstrasse``, or ``cafe``.

Proximity & Boolean Operators
-----------------------------

Use DevonTHINK-style proximity operators (``NEAR/n``, ``NEAR``, ``BEFORE/n``,
``AFTER/n``) alongside boolean combinators, wildcards (``*``, ``?``), exact
phrases (``"..."``), and field prefixes (``title:``, ``heading:``, ``body:``).

For instance, consider this brewing note:

   Traditional wheat beer across southern Germany uses pure regional malt.

Searching ``beer NEAR/5 Germany`` or ``beer BEFORE/5 Germany`` matches this
sentence immediately, whereas unrelated pages where ``beer`` and ``Germany``
appear more than five words apart are excluded.

.. list-table:: Smart Search Syntax Reference
   :header-rows: 1
   :widths: 30 70

   * - Query Example
     - Behaviour
   * - ``konig`` / ``koenig``
     - Matches ``König`` (orthography & umlaut folding)
   * - ``strasse`` / ``cafe``
     - Matches ``Straße`` and ``Café``
   * - ``beer NEAR/5 Germany``
     - Words within 5 positions in either order (``NEAR`` defaults to 10)
   * - ``beer BEFORE/4 Germany``
     - First term precedes second within 4 tokens (``AFTER/n`` reverses order)
   * - ``"dark mode" AND -legacy``
     - Exact adjacent phrase excluding documents containing ``legacy``
   * - ``title:theming brew*``
     - Prefix wildcard combined with title-field scoping
