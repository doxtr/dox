SecOps reference
****************

Directives
==========

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Directive
     - Description
   * - ``.. secops-active-findings:: [title]``
     - Finding-centric active work dashboard (shorthand for ``:view: active-findings``; defaults to ``:group-by: type-kev``).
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
   * - ``.. secops-top-actions:: [title]``
     - Shorthand forcing ``:view: top-actions`` ("What Each Team Must Do First" roll-up matrix).
   * - ``.. secops-app-health:: [title]``
     - Shorthand forcing ``:view: app-health`` (side-by-side Application Health Summary Strip).
   * - ``.. secops-filter-bar:: [title]``
     - Offline cascading SAFe pill filter bar (HTML only; omitted cleanly in PDF/EPUB/Confluence).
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
     - ``table`` (default), ``matrix``, ``summary``, ``timeline``, ``top-actions``, ``app-health``, ``active-findings`` (``findings``, ``active``)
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
     - ``cve``, ``advisory`` (alias ``secadv``), ``bug_bounty``, ``risk``, ``incident``
     - Comma-separated filter (supports aliases and ``!negation``).
   * - ``:state:``
     - ``open``, ``closed``, or explicit status
     - Filter by open/closed bucket or exact status (supports ``!negation``).
   * - ``:team:``, ``:value-stream:`` / ``:vs:``, ``:art:``, ``:env:``
     - comma-separated values
     - Filter by owning team, SAFe Value Stream, Agile Release Train, or environment (supports taxonomy aliases and ``!negation``).
   * - ``:exposure:``
     - ``internet``, ``partner``, ``dmz``, ``intranet``, ``isolated``
     - Multi-angle network exposure filter (e.g. ``internet``, ``internet,!intranet``; supports aliases and ``!negation``).
   * - ``:internet-facing:``, ``:bridge:``
     - ``true``/``only`` | ``false``/``exclude``
     - Boolean filters for internet-reachable targets and dual-homed external/internal bridge targets.
   * - ``:criticality:``, ``:priority:``
     - e.g. ``CR0,CR1`` / ``P0,P1``
     - Filter by target criticality or computed SSVC/P0–P3 priority (accepts canonical keys, display labels, or custom org aliases).
   * - ``:data-classification:``, ``:auth-boundary:``, ``:compliance:``
     - comma-separated tokens
     - Filter by data sensitivity, auth barrier, or compliance framework (supports ``!negation``).
   * - ``:exploit-maturity:``, ``:compensating-control:``, ``:reachability:``
     - comma-separated tokens
     - Filter by exploit status (``active``, ``poc``), temporary controls (``partial``, ``strong``), or VEX reachability.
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
     - ``none``, ``type-kev`` (``cve-kev``, ``category``), ``kev``, ``status``, ``team``, ``value-stream``, ``art``, ``priority``, ``exposure``, ``internet-facing``, ``criticality``, ``data-classification``, ``target``, ``item``, ``severity``, ``pi``, ``env``, ``type``
     - Group dashboards, tables, summary metrics, or timeline sections (defaults to ``type-kev`` for ``active-findings``, ``team`` for summary and top-actions, ``none`` for table).
   * - ``:sort:``
     - comma-separated fields
     - Prefix ``-`` or suffix ``:desc`` for descending (e.g. ``-priority,-score,raised_at``; supports ``priority``, ``score``, ``internet-facing``, ``exposure``, ``criticality``, ``severity``, ``cvss``, ``epss``, ``kev``, ``age``). Default sorts open findings by ``priority_score`` descending and elevates internet-facing targets.
   * - ``:columns:``
     - comma-separated column names
     - Customize visible columns (``Item``, ``Category``, ``Priority``, ``Score``, ``Priority Drivers``, ``Signals``, ``Title``, ``Type``, ``Severity``, ``Target``, ``Target ID``, ``Exposure``, ``Internet``, ``Criticality``, ``Team``, ``Value Stream``, ``ART``, ``Env``, ``Data Class``, ``Auth``, ``Compliance``, ``Component``, ``State``, ``Status``, ``Raised``, ``Started``, ``Resolved``, ``TTF (d)``, ``Active (d)``, ``Age (d)``, ``Planned / Due``, ``Planned PI``, ``Planned Sprint``, ``Due Date``, ``Ticket``, ``CVEs``, ``CVSS``, ``EPSS``, ``KEV``, ``Exploit``, ``Control``, ``Reachability``, ``CWE``, ``Reported By``, ``Current Ver``, ``Fixed Ver``, ``Notes``).
   * - ``:top-n:``, ``:facets:``, ``:scope:``
     - integer / CSV / scope ID
     - Top items per team for ``top-actions`` (default ``3``), facet list for filter bars (``vs,art,team,target,category,kev,priority,severity,status,state,pi,sprint,type``), and sync scope ID (default ``default``).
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
   * - ``doxtr_secops_config``
     - ``None``
     - Optional path to ``secops.toml`` (also auto-discovered when explicit ``source``/``targets`` are omitted).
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
   * - ``doxtr_secops_criticality_map``, ``_environment_map``, ``_data_classification_map``, ``_priority_map``
     - ``{}``
     - Organization classification overrides (string shorthand like ``{"critical": "C0"}`` or structured dicts with ``label``, ``aliases``, ``weight``, ``rank``, ``min_score``).
   * - ``doxtr_secops_priority_weights``
     - ``{}``
     - Deep-merged overrides for priority scoring factor weights.
   * - ``doxtr_secops_autoload_theme_core``, ``doxtr_secops_use_theme_core``
     - ``True`` / ``"auto"``
     - Automatic light/dark ``doxtr-theme-core`` integration across HTML, PDF, and EPUB3.
   * - ``doxtr_secops_confluence_svg``
     - ``"auto"``
     - Export standalone SVG summary charts and remediation timelines alongside Storage XHTML tables in Confluence builds (``"auto"`` follows ``doxtr_confluence_svg``; set ``False`` for pure tables).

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
     - Clean Storage XHTML tables for findings, summaries, and schedule tables alongside standalone SVG summary charts and timeline attachments (plus PlantUML macro/SVG support via ``doxtr-roadmap``) and downgraded ``xlink_reference`` nodes.
