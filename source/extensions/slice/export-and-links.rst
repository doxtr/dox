.. _slice-export-and-links:

Asset Resolution, Cross-References & Standalone Export
******************************************************

A slice is only useful if recipients never see broken images, missing CSV
tables, empty diagram frames, or cryptic unresolved-reference errors.

Automatic Resource & Extension Preservation
===========================================

In **Mode 1 (Compiled Slicing)**, ``SlicePruneTransform`` runs at doctree read
priority ``800``—**before** ``SphinxDomains`` (priority ``850``) and
``DoctreeReadEvent`` (priority ``880``). When excluded sections are removed:

- **No orphan images or downloads**: Sphinx image/download collectors only index
  resources present inside the surviving nodes of kept sections. Images used
  solely inside excluded sections (for instance, an unused OSI diagram) never
  leak into the build output.
- **Tables, directives & diagrams work unchanged**: Standard ``.. csv-table::``,
  ``doxtr-smart-table``, ``doxtr-roadmap``, ``doxtr-secops``, ``doxtr-d2``,
  ``doxtr-drawio``, PlantUML, and ``doxtr-music`` directives inside kept sections
  execute normally and automatically resolve their data files and ``_dark`` pairs.
- **Footnotes & citations are rescued**: Any footnote or bibliographic citation
  placed at the bottom of a document that is referenced from a kept section is
  automatically preserved; unreferenced footnotes are pruned.
- **Ref-target & domain cleanup**: Removed section ``ids``, ``nameids``,
  ``nametypes``, ``refnames``, and pruned ``sphinx-needs`` entries are scrubbed
  from document metadata before domains resolve, while ``.. toctree::`` entries
  are filtered during ``source-read``.
- **Privacy by default**: ``copy_source = false`` sets ``builder.copysource = False``
  so full unsliced ``.rst`` / ``.md`` files are not copied into ``_sources/`` or
  HTML downloads.

Unresolved Cross-Reference Policies (``[links]``)
=================================================

When a kept section links (via ``:doc:``, ``:ref:``, ``:numref:``, intra-doc
title reference, or ``|xlink-ref-...|`` placeholder) to a chapter or section that
was **not** included in the slice, ``handle_missing_reference`` (connected at
priority ``900``) applies ``[links].unresolved``:

.. list-table:: Link Policies for Excluded Targets
   :header-rows: 1
   :widths: 18 82

   * - Policy
     - Behavior
   * - ``plain`` *(default)*
     - Replaces the missing link with clean non-linking inline text resolved
       from the full KB title/slug catalog (plus optional ``links.plain_suffix``)
       and records it in ``slice-report.json``.
   * - ``external``
     - Rewrites links to excluded docs/sections into external hyperlinks joined
       against ``links.base_url`` (e.g. ``https://doxtr.github.io/dox/``) plus
       their ``.html`` path and section anchor.
   * - ``auto_include``
     - Performs breadth-first dependency closure up to ``links.auto_include_depth``
       hops during resolution to pull linked documents automatically (except
       documents explicitly listed in ``[[exclude]]``).
   * - ``warn``
     - Resolves as plain text while emitting explicit Sphinx build warnings for
       each dangling reference.
   * - ``error``
     - Fails the build with ``SliceLinkError`` at ``build-finished`` if any
       excluded outgoing reference remains unresolved.

``slice-report.json`` Audit Manifest
------------------------------------

Whenever ``links.report = true`` (default), both compiled builds and standalone
exports emit ``slice-report.json`` summarizing ``slice_name``, ``structure``,
``kept_docs``, ``partial_docs``, ``auto_included_docs``, ``pruned_docs_count``,
``pruned_sections_count``, ``unresolved_refs``, and ``warnings``.

Standalone Export Internals (``doxtr-slice export``)
====================================================

``doxtr-slice export <profile> --out <dir>`` writes a self-contained Sphinx
project under ``<dir>``:

1. **Line-accurate source slicing**: Parses heading underline hierarchies (RST)
   and ATX headings while ignoring fenced code blocks and literal blocks (MyST
   Markdown & RST) to emit trimmed ``.rst`` and ``.md`` files preserving inline
   markup, explicit ``.. _label:`` / ``(label)=`` targets above kept sections,
   and rescued footnotes.
2. **Recursive asset collection**: Scans sliced sources for directives and roles
   (``.. image::``, ``.. figure::``, ``.. literalinclude::``, ``.. include::``,
   ``.. csv-table::``, ``.. smart-table::``, ``.. roadmap::``, ``.. d2::``,
   ``.. drawio-image::``, ``.. uml::``, ``:download:``, Markdown image links)
   plus matching ``*_dark.*`` / ``*.dark.*`` variants, ``html_static_path``,
   ``templates_path``, ``.xlink`` files, and ``.bib`` files—optionally
   augmented by a Sphinx ``dummy`` builder dependency pass (unless
   ``--no-sphinx-deps`` is passed).
3. **Standalone project scaffolding**: Writes trimmed ``source/index.rst``,
   ``source/conf.py`` (activating ``doxtr_slice`` fallback catalog resolution via
   ``_slice_fallback_catalog.json``), an adapted ``doxtr.toml``, a copy of the
   profile in ``slices/<name>.toml``, and ``slice-report.json``.
