.. _doxtr-slice-chapter:

***********
doxtr-slice
***********

``doxtr-slice`` extracts curated combinations of parts, chapters, documents,
sections, and subsections from an existing Sphinx or Doxtr knowledge base into a
self-contained **HTML site**, **light/dark LuaLaTeX PDF**, **EPUB3 book**, or
**standalone editable Sphinx project**.

Instead of copying prose manually or maintaining parallel hand-trimmed guides,
authors declare a reusable TOML profile—or pick chapters and headings in an
interactive terminal UI—and ``doxtr-slice`` compiles only the requested content
while automatically bringing along every required image, ``_dark`` variant,
table, diagram, bibliography entry, footnote, and theme asset.

.. d2:: slice_architecture.d2
   :caption: End-to-end slicing pipeline: Mode 1 compiles filtered Sphinx doctrees directly; Mode 2 exports a clean standalone Sphinx source tree.

Two Complementary Output Modes
==============================

Choose between compiling an excerpt straight from the master knowledge base or
exporting a trimmed, hand-editable Sphinx project to send outside the team:

.. list-table:: Output Modes at a Glance
   :header-rows: 1
   :widths: 22 39 39

   * - Dimension
     - Mode 1: Compiled Slicing
     - Mode 2: Standalone Source Export
   * - Entry points
     - ``doxtr build --slice <profile>``, ``doxtr-slice build <profile>``
     - ``doxtr-slice export <profile> --out <dir>``
   * - How it works
     - Injects ``SlicePruneTransform`` (priority ``800``, before Sphinx domain
       collectors) and filters ``found_docs`` & ``toctree`` trees in-flight.
     - Slices ``.rst`` and MyST ``.md`` files by AST/heading line spans and
       copies only reachable assets, includes, and styling.
   * - Outputs
     - HTML, SingleHTML, Light/Dark PDF, EPUB3, Hugo/AsciiDoc, downloads
       bundle, and ``slice-report.json``.
     - Editable ``source/`` directory, trimmed ``conf.py``, adapted
       ``doxtr.toml``, saved ``slices/<name>.toml``, and
       ``_slice_fallback_catalog.json``.
   * - Best for
     - Delivering customer-ready HTML, PDF, or EPUB3 briefings directly from a
       single source of truth with zero duplicated text.
     - Handing a partner team a stripped-down Sphinx repository they can read,
       edit, and rebuild independently.

Key Capabilities
================

.. list-table:: Core Features
   :header-rows: 1
   :widths: 26 74

   * - Capability
     - Details
   * - Granular Selection
     - Mix full Parts, Chapters, glob patterns, ``ref:<label>`` targets,
       individual ``sections``, and ``exclude_sections`` rules in a single profile.
   * - Flexible Structure
     - Retain original Part/Chapter ancestry (``structure = "preserve"``) or
       reorganize sections under custom ordering and virtual ``[[group]]``
       containers (``structure = "custom"``) with custom title, subtitle, and
       preface.
   * - Automatic Resource Closure
     - Keeps figures, ``_dark`` light/dark asset pairs, CSV/Excel/ODS data files,
       ``doxtr-d2``, ``doxtr-drawio``, PlantUML, ``doxtr-smart-table``,
       ``doxtr-roadmap``, ``doxtr-xlink``, BibTeX citations, and rescued
       footnotes/citations used inside selected sections.
   * - Cross-Reference Policies
     - Handle links targeting excluded sections via ``plain`` (human title
       fallback + audit report), ``external`` (rewrite to ``base_url``),
       ``auto_include`` (transitive closure), ``warn``, or ``error``.
   * - Zero-Touch ``conf.py`` & Privacy
     - Uses a temporary ``-c`` confdir shim when ``doxtr_slice`` is not listed
       in ``conf.py``, and sets ``copy_source = false`` by default so unsliced
       raw ``.rst``/``.md`` files are never exposed in HTML ``_sources/``.
   * - CLI, Textual TUI & ``doxtr-cli``
     - Inspect trees, curate profiles interactively with ``doxtr-slice tui``,
       and run isolated ``doxtr build --slice <profile>`` pipelines into
       ``build/slices/<name>/``.

.. toctree::
   :maxdepth: 2

   getting-started
   configuration
   cli-and-tui
   export-and-links
   reference
