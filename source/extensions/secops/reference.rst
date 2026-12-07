SecOps reference
****************

Directives
==========

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Directive
     - Description
   * - ``.. secops-view:: [title]``
     - Primary unified directive; selects rendering mode via ``:view:``.
   * - ``.. secops-table:: [title]``
     - Shorthand forcing ``:view: table``.
   * - ``.. secops-matrix:: [title]``
     - Shorthand forcing ``:view: matrix``.
   * - ``.. secops-summary:: [title]``
     - Shorthand forcing ``:view: summary``.
   * - ``.. secops-timeline:: [title]``
     - Shorthand forcing ``:view: timeline``.
   * - ``:secops:`...```
     - Inline role for live metrics (``metric:<name>[(k=v,...)]``) or item/CVE status links.

Directive options
=================

.. list-table::
   :header-rows: 1
   :widths: 22 24 54

   * - Option
     - Values / Default
     - Purpose & When to Use
   * - ``:source:``
     - path (default: ``doxtr_secops_source``)
     - CSV directory or ``.xlsx``/``.xlsm``/``.ods``/``.fods`` workbook overriding global source.
   * - ``:targets:``, ``:items:``, ``:remediations:``
     - path(s) / glob(s)
     - Override individual tables (``:remediations:`` accepts comma-separated paths or globs).
   * - ``:view:``
     - ``table`` (default), ``matrix``, ``summary``, ``timeline``
     - Choose output visualization for ``.. secops-view::``.
   * - ``:renderer:``
     - ``auto`` (default), ``plantuml``, ``svg``
     - Timeline backend; ``auto`` uses ``doxtr-roadmap`` PlantUML when active and falls back to inline SVG.
   * - ``:scale:``
     - ``daily``, ``weekly`` (default), ``monthly``
     - PlantUML Gantt time-axis scale for ``:renderer: plantuml``.
   * - ``:show-calendar-bands:``
     - ``true`` (default) | ``false``
     - Draw PI/sprint bands on timelines.
   * - ``:type:``
     - ``cve``, ``advisory``, ``bug_bounty``, ``risk``, ``incident``
     - Comma-separated filter (supports ``!negation``).
   * - ``:state:``
     - ``open``, ``closed``, or explicit status
     - Filter by open/closed bucket or exact status (supports ``!negation``).
   * - ``:team:``, ``:department:``, ``:env:``
     - comma-separated values
     - Filter by owning team, department, or environment (supports ``!negation``).
   * - ``:component:``, ``:target:``
     - comma-separated values
     - Filter by component name or ``target_id``/``target_name``.
   * - ``:severity:``
     - ``critical``, ``high``, ``medium``, ``low``
     - Filter by severity level (supports ``!negation``).
   * - ``:pi:``, ``:sprint:``, ``:cve:``
     - comma-separated tokens
     - Filter by planned PI, planned sprint, or CVE identifier.
   * - ``:kev:``, ``:overdue:``, ``:implied:``
     - ``true``/``only`` | ``false``/``exclude``
     - Boolean filters for CISA KEV items, slipped SLAs/periods, or synthesized unpatched rows.
   * - ``:query:``
     - restricted Python expression
     - Sandboxed AST filter via ``doxtr-data-core`` (e.g. ``cvss_score >= 8.0 and state == 'open'``).
   * - ``:group-by:``
     - ``none``, ``team``, ``department``, ``target``, ``item``, ``severity``, ``pi``, ``env``, ``type``
     - Group tables, summary metrics, or timeline sections (defaults to ``team`` for summary, ``none`` for table).
   * - ``:sort:``
     - comma-separated fields
     - Prefix ``-`` or suffix ``:desc`` for descending (e.g. ``-cvss,raised_at``).
   * - ``:columns:``
     - comma-separated column names
     - Customize visible columns (``Item``, ``Title``, ``Type``, ``Severity``, ``Target``, ``Target ID``, ``Team``, ``Department``, ``Env``, ``Component``, ``State``, ``Status``, ``Raised``, ``Started``, ``Resolved``, ``TTF (d)``, ``Active (d)``, ``Age (d)``, ``Planned / Due``, ``Planned PI``, ``Planned Sprint``, ``Due Date``, ``Ticket``, ``CVEs``, ``CVSS``, ``EPSS``, ``KEV``, ``CWE``, ``Reported By``, ``Current Ver``, ``Fixed Ver``, ``Notes``).
   * - ``:caption:``, ``:class:``
     - string / CSS classes
     - Docutils table/figure caption and custom CSS classes.
   * - ``:interactive:``
     - ``true`` (default) | ``false``
     - Toggle HTML client-side search toolbar and column sorting.
   * - ``:today:``
     - ``YYYY-MM-DD``
     - Pin evaluation date for deterministic builds and overdue/open-age snapshots.
   * - ``:grace-days:``
     - integer (default ``14``)
     - Days before unplanned open items trigger ``unplanned_open_item`` warnings.
   * - ``:strict:``
     - flag
     - Fail the build if any validation issue occurs while rendering this directive.

``conf.py`` configuration values
================================

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Setting
     - Default
     - Purpose
   * - ``doxtr_secops_source``
     - ``None``
     - Default CSV directory or workbook path.
   * - ``doxtr_secops_targets``, ``_items``, ``_remediations``
     - ``None``
     - Default per-table file/glob overrides.
   * - ``doxtr_secops_strict``
     - ``False``
     - Fail build on any validation warning.
   * - ``doxtr_secops_fail_on``
     - ``[]``
     - List of validation issue codes that fail the build even when ``strict`` is ``False``.
   * - ``doxtr_secops_grace_days``
     - ``14``
     - Default grace period before unplanned open items warn.
   * - ``doxtr_secops_today``
     - ``None``
     - Optional global ``YYYY-MM-DD`` override for reproducible builds.
   * - ``doxtr_secops_cve_url_template``
     - NVD URL template
     - Fallback URL pattern ``https://nvd.nist.gov/vuln/detail/{cve}``.
   * - ``doxtr_secops_ticket_url_template``
     - ``""``
     - Optional URL pattern with ``{ticket}`` placeholder.
   * - ``doxtr_secops_interactive``
     - ``True``
     - Default HTML table sorting/filtering state.
   * - ``doxtr_secops_timeline_renderer``
     - ``"auto"``
     - Default timeline backend (``auto``, ``plantuml``, ``svg``).
   * - ``doxtr_secops_period_calendars``, ``_options``, ``_hooks``, ``_business_days``
     - ``{}`` / ``[]`` / ``None``
     - Secops-specific calendar overrides layered over ``doxtr_period_*`` and ``doxtr_roadmap_period_*``.
   * - ``doxtr_secops_query_functions``
     - ``{}``
     - Additional safe callables exposed to ``:query:``.
   * - ``doxtr_secops_autoload_theme_core``, ``doxtr_secops_use_theme_core``
     - ``True`` / ``"auto"``
     - Automatic light/dark ``doxtr-theme-core`` integration across HTML, PDF, and EPUB3.

Builder support matrix
======================

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Builder
     - Output Behavior
   * - **HTML**
     - Interactive sortable/filterable tables (``secops.js``), CSS-variable-themed KPI cards and inline SVG charts/timelines (or PlantUML SVG when ``doxtr-roadmap`` is active).
   * - **LaTeX / PDF**
     - Native docutils tables processed by ``doxtr-pdf-layout-core`` (booktabs, longtable, auto-landscape, dark/light contrast, ``\doxtrSecopsCellColor`` shading) and vector PlantUML PDFs for timelines.
   * - **EPUB3**
     - Strict XML-valid static XHTML5 tables, adaptive CSS-variable or forced-mode inline SVGs, zero JavaScript, and dual light/dark PlantUML SVGs in ``auto`` mode.
   * - **Confluence**
     - Clean Storage XHTML tables for findings, summaries, and schedule tables, with downgraded ``xlink_reference`` nodes.
