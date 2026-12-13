.. _slice-reference:

Slice Reference
***************

TOML Profile Schema (``schema_version = 1``)
============================================

Top-level keys accepted inside a slice TOML profile:

``[slice]`` Metadata & Structure
--------------------------------

.. list-table:: ``[slice]`` Configuration Keys
   :header-rows: 1
   :widths: 26 18 56

   * - Key
     - Default
     - Description
   * - ``name``
     - profile stem
     - Safe identifier (``^[A-Za-z0-9][A-Za-z0-9._-]*$``) used for isolated
       build subdirectories and output filenames.
   * - ``title``
     - ``""``
     - Custom project/book title overriding ``conf.py`` ``project``, EPUB
       title, and LaTeX document title.
   * - ``subtitle``
     - ``""``
     - Custom subtitle propagated into ``doxtr_title_page`` (escaped safely for
       LuaLaTeX) and ``doxtr_epub_cover_style``.
   * - ``author``
     - ``""``
     - Author override for HTML/PDF/EPUB metadata.
   * - ``version``
     - ``""``
     - Version/release string override.
   * - ``copyright``
     - ``""``
     - Copyright notice override.
   * - ``structure``
     - ``"preserve"``
     - Hierarchy mode: ``"preserve"`` (rebuild minimal ancestors) or
       ``"custom"`` (custom ordering + ``[[group]]`` support).
   * - ``include_intro``
     - ``true``
     - Default toggle for keeping opening document prose prior to the first
       section heading.
   * - ``preserve_section_nesting``
     - ``true``
     - Keep intermediate parent headings when cherry-picking nested subsections.
   * - ``include_ancestor_body``
     - ``true``
     - Retain body text of auto-synthesized ancestor documents in ``preserve``
       mode.
   * - ``replace_root_body``
     - ``true``
     - Replace root ``index`` body prose with ``preface`` when available.
   * - ``copy_source``
     - ``false``
     - Disable ``html_copy_source`` (``_sources/``) by default for privacy.
   * - ``preface``
     - ``""``
     - Markdown/plain introductory text placed in the sliced root index page.

``[links]`` Cross-Reference Policy
----------------------------------

.. list-table:: ``[links]`` Configuration Keys
   :header-rows: 1
   :widths: 26 18 56

   * - Key
     - Default
     - Description
   * - ``unresolved``
     - ``"plain"``
     - Unresolved cross-reference policy: ``"plain"``, ``"external"``,
       ``"auto_include"``, ``"warn"``, or ``"error"``.
   * - ``base_url``
     - ``""``
     - Base documentation URL required when ``unresolved = "external"``.
   * - ``plain_suffix``
     - ``""``
     - Optional suffix appended after plain fallback titles (for example,
       ``" (external doc)"``).
   * - ``auto_include_depth``
     - ``1``
     - Maximum BFS hop count (integer ``>= 0``) when ``unresolved =
       "auto_include"``.
   * - ``report``
     - ``true``
     - Write ``slice-report.json`` after compilation or export.

``[output]`` Theme & LaTeX Overrides
------------------------------------

.. list-table:: ``[output]`` Configuration Keys
   :header-rows: 1
   :widths: 26 18 56

   * - Key
     - Default
     - Description
   * - ``html_theme``
     - ``""``
     - Override Sphinx ``html_theme`` specifically for this slice build.
   * - ``epub_theme``
     - ``""``
     - Override Sphinx ``epub_theme`` specifically for this slice build.
   * - ``latex_toplevel_sectioning``
     - ``"auto"``
     - Override ``latex_toplevel_sectioning``: ``"auto"``, ``"part"``,
       ``"chapter"``, or ``"section"``.
   * - ``latex_name``
     - ``""``
     - Base filename (no extension) for LaTeX/PDF/EPUB artifacts (defaults to
       ``slice.name``).

``[[include]]``, ``[[exclude]]`` & ``[[group]]`` Tables
-------------------------------------------------------

.. list-table:: Selection & Grouping Keys
   :header-rows: 1
   :widths: 24 18 58

   * - Table / Key
     - Required
     - Purpose
   * - ``[[include]].target``
     - Yes
     - Docname, glob pattern, or ``ref:<label>``.
   * - ``[[include]].sections``
     - No
     - List of section paths, labels, IDs, slugs, or titles to keep.
   * - ``[[include]].exclude_sections``
     - No
     - List of sections inside the matched document to drop.
   * - ``[[include]].include_children``
     - No
     - Follow nested ``toctree`` children (default ``true`` for whole-doc
       includes, ``false`` when ``sections`` is set).
   * - ``[[include]].include_intro``
     - No
     - Per-document override for ``[slice].include_intro``.
   * - ``[[include]].title``
     - No
     - Custom display title override for the document in toctree/export.
   * - ``[[exclude]].target`` / ``sections``
     - Yes / No
     - Subtractive removal of a docname/glob/``ref:<label>`` or specific
       sections within it.
   * - ``[[group]].id`` / ``title`` / ``preface``
     - Yes / Yes / No
     - Virtual Part/Chapter container identifier, heading, and optional intro
       prose (``[[group.include]]`` uses the same schema as ``[[include]]``).

Sphinx Extension & ``doxtr.toml`` Configuration
===============================================

Sphinx Config Values (``conf.py`` / ``-D``)
-------------------------------------------

.. list-table:: Sphinx Configuration Values Registered by ``doxtr_slice``
   :header-rows: 1
   :widths: 30 16 54

   * - Setting
     - Default
     - Purpose
   * - ``slice_config``
     - ``""``
     - Profile name, relative path, or absolute path to the active TOML file.
   * - ``slice_report_path``
     - ``""``
     - Custom file path for ``slice-report.json`` (defaults to
       ``<outdir>/slice-report.json``).
   * - ``slice_fallback_catalog``
     - ``""``
     - Path to exported ``_slice_fallback_catalog.json`` used in standalone
       exported projects to apply ``[links]`` fallback rules without the
       original unsliced KB.
   * - ``slice_fallback_policy``
     - ``"plain"``
     - Fallback link policy used alongside ``slice_fallback_catalog``.
   * - ``slice_fallback_base_url``
     - ``""``
     - Base URL used when ``slice_fallback_policy = "external"``.
   * - ``slice_fallback_plain_suffix``
     - ``""``
     - Optional suffix appended after plain fallback titles in exported builds.

``doxtr.toml`` ``[slices]`` Table
---------------------------------

.. list-table:: ``doxtr.toml`` ``[slices]`` Keys
   :header-rows: 1
   :widths: 26 18 56

   * - Key
     - Default
     - Description
   * - ``directory``
     - ``"slices"``
     - Directory searched when resolving profile names in ``doxtr build
       --slice``, ``doxtr clean --slice``, and ``doxtr serve --slice``.
   * - ``build_subdir``
     - ``"slices"``
     - Subdirectory under ``[project].build_dir`` holding isolated slice
       builds (``<build_dir>/<build_subdir>/<slice_name>/``).

Troubleshooting
===============

- **Ambiguous or missing section slug**: Run ``doxtr-slice tree --depth 5`` to
  inspect exact disambiguated hierarchical paths such as
  ``transport-layer/tcp`` and use the full path under ``sections``.
- **Missing excluded link fails build**: Check ``unresolved_refs`` in
  ``slice-report.json`` or run ``doxtr-slice inspect <profile>``. Switch
  ``links.unresolved`` from ``"error"`` to ``"auto_include"``, ``"external"``,
  or ``"plain"``—or press ``a`` on the ref inside ``doxtr-slice tui``.
- **Standalone export skips dynamic asset**: Ensure files are referenced from
  surviving sections or placed under ``html_static_path``; run without
  ``--no-sphinx-deps`` so Sphinx's ``dummy`` builder dependency scan also runs.
