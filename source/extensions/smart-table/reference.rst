Smart Table reference
*********************

Directives
==========

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Directive
     - Purpose
   * - ``.. smart-table:: [title]``
     - Unified directive auto-detecting file extensions and inline grid/simple/list/CSV syntax.
   * - ``.. smart-table-csv:: [title]``
     - CSV/TSV-focused directive defaulting ``:format: csv``.
   * - ``.. smart-table-list:: [title]``
     - List-table directive defaulting ``:format: list``.
   * - ``.. smart-table-sheet:: [title]``
     - Spreadsheet directive tailored for ``.xlsx``, ``.xlsm``, ``.ods``, and ``.fods`` workbooks.
   * - ``.. csv-table-with-total:: [title]``
     - Backward-compatible ``doxtr-dynacsv`` alias (enabled when ``doxtr_smart_table_dynacsv_compat = True``).

Directive options reference
===========================

.. list-table::
   :header-rows: 1
   :widths: 26 24 50

   * - Option
     - Values / Type
     - Description
   * - ``:file:``
     - path(s) / glob(s)
     - Single file (``.csv``, ``.tsv``, ``.xlsx``, ``.xlsm``, ``.ods``, ``.fods``, ``.rst``) or space/comma-separated CSV globs.
   * - ``:url:``
     - URL
     - Remote CSV/TSV source URL.
   * - ``:format:``
     - ``auto``, ``grid``, ``simple``, ``list``, ``csv``, ``tsv``, ``xlsx``, ``xlsm``, ``ods``, ``fods``, ``rst``
     - Override format auto-detection.
   * - ``:sheet:``
     - name or 0-based index
     - Worksheet / tab selection for ``.xlsx``, ``.xlsm``, ``.ods``, and ``.fods``.
   * - ``:cell-range:``
     - A1 range (e.g. ``A1:F20``)
     - Restrict spreadsheet parsing to a rectangular cell slice.
   * - ``:evaluate-formulas:``
     - ``true`` | ``false``
     - Read cached Excel formula results (``true``, default) or raw formula strings (``false``).
   * - ``:header-rows:``
     - non-negative int
     - Number of header rows (default ``1`` for files/CSV, ``0`` for list-table unless set).
   * - ``:header:``
     - CSV row
     - Explicit header row overriding or prepending CSV headers.
   * - ``:stub-columns:``
     - non-negative int
     - Mark the first *N* columns as row headers.
   * - ``:delim:``, ``:quote:``, ``:escape:``, ``:keepspace:``, ``:encoding:``
     - CSV parser controls
     - Standard CSV options (``:delim:`` accepts single char, ``tab``, ``space``, or ``U+XXXX``).
   * - ``:literal-cells:``
     - flag
     - Render cell text verbatim without RST parsing.
   * - ``:unmerge-fill:``
     - ``repeat`` | ``empty``
     - Fill strategy when merged cells must be expanded for filtering/sorting/projection.
   * - ``:columns:``
     - projection spec
     - Include/reorder (``A, B``), exclude (``!A, !B``), or rename (``A as Display``) by header name or 0-based index.
   * - ``:widths:``, ``:width:``, ``:align:``, ``:class:``, ``:name:``
     - layout options
     - Standard table dimensions, alignment, CSS/PDF classes (``longtable``, ``no-landscape``), and cross-ref target.
   * - ``:compute:``
     - ``Col=expr, ...``
     - Derive new columns or transform existing columns per row.
   * - ``:sort-by:``, ``:sort-order:``
     - ``Col[:asc|desc], ...``
     - Multi-column type-aware sorting (empty cells always sort last).
   * - ``:filter:``
     - ``Col=bool_expr, ...``
     - Column keyword/boolean filters supporting ``!=``, ``!``, ``not``, ``and``/``&``, ``or``/``|``, ``(...)``, globs, and ``/regex/``.
   * - ``:tags:``, ``:tags-column:``
     - boolean tag expression
     - Tokenized tag filtering with negation (e.g. ``(eng or ops) and !wip``).
   * - ``:query:``
     - AST boolean expression
     - Row filter evaluated with safe restricted AST.
   * - ``:period:``, ``:start:``, ``:end:``, ``:period-match:``, ``:start-column:``, ``:end-column:``, ``:date-column:``, ``:period-keep-undated:``, ``:resolve-period-cells:``, ``:calendar-file:``
     - time-period controls
     - Filter by dynamic/named period windows (``overlap``, ``within``, ``starts-in``, ``ends-in``) and resolve ``@<period>`` cells.
   * - ``:total-columns:``, ``:total-label:``, ``:total-label-column:``, ``:formulas:``, ``:summary-rows:``
     - summary controls
     - Append one or more bold summary footer rows using aggregate formulas.
   * - ``:xlink-columns:``
     - col names/indices
     - Resolve bare xlink IDs / ``Label <id>`` cells via ``doxtr-xlink``.
   * - ``:row-tone:``, ``:cell-tone:``
     - ``tone if expr``
     - Conditional ``doxtr-theme-core`` semantic highlighting (``primary``, ``secondary``, ``info``, ``success``, ``warning``, ``danger``).
   * - ``:interactive:``
     - ``true`` | ``false`` | ``sort`` | ``filter``
     - Toggle HTML client-side sorting and live filtering.
   * - ``:export:``, ``:export-filename:``
     - ``csv``, ``xlsx``, ``ods``, ``all``, ``none``
     - Generate downloadable exports of the post-processed table.

Formula & expression functions
==============================

Aggregate functions (uppercase & lowercase aliases)
---------------------------------------------------

``SUM(vals)``, ``COUNT(vals)``, ``COUNTA(vals)``, ``COUNTIF(vals, cond)``,
``SUMIF(vals, cond[, sum_vals])``, ``AVG(vals)``, ``MEDIAN(vals)``,
``MIN(vals)``, ``MAX(vals)``, ``ROUND(x[, n])``, ``PERCENT(part, whole[, n])``,
``JOIN(vals[, sep])``, ``col(ref)`` (filtered rows), ``all_col(ref)``
(pre-filtered rows), ``num(vals)``, ``val(cell)``.

Per-row functions (``:compute:``, ``:query:``, ``:row-tone:``, ``:cell-tone:``)
--------------------------------------------------------------------------------

``cell(ref)``, ``val(ref)``, ``num_val(ref)``, ``tags([ref])``, ``date(ref)``,
``row_index``, ``match(pattern, str)``, ``lower(s)``, ``upper(s)``,
``strip(s)``, ``replace(s, old, new)``, ``concat(*args)``,
``fmt_num(x[, decimals, prefix, suffix])``, ``round``, ``abs``, ``min``,
``max``, ``len``, ``int``, ``float``, ``str``, ``bool``, ``any``, ``all``,
``set``.

Configuration reference
=======================

.. list-table::
   :header-rows: 1
   :widths: 36 16 48

   * - Config key
     - Default
     - Description
   * - ``doxtr_smart_table_interactive``
     - ``True``
     - Default HTML client-side sort/filter behaviour (``True``, ``False``, ``"sort"``, ``"filter"``).
   * - ``doxtr_smart_table_export``
     - ``[]``
     - Default list of export formats (e.g. ``["csv", "xlsx"]``).
   * - ``doxtr_smart_table_dynacsv_compat``
     - ``True``
     - Register ``.. csv-table-with-total::`` alias when ``doxtr_dynacsv`` is not loaded.
   * - ``doxtr_smart_table_functions``
     - ``{}``
     - Extension-specific functions merged on top of ``doxtr_query_functions``.
   * - ``doxtr_smart_table_query_fail_open``
     - ``False``
     - If ``True``, row-level ``:query:`` runtime exceptions warn and keep rows instead of failing the build.
   * - ``doxtr_smart_table_period_calendars``
     - ``{}``
     - Smart-table calendar overrides merged on top of ``doxtr_period_calendars``.
   * - ``doxtr_smart_table_period_calendars_options``
     - ``{}``
     - Smart-table per-calendar options merged on top of ``doxtr_period_calendars_options``.
   * - ``doxtr_smart_table_period_resolver_hooks``
     - ``[]``
     - Smart-table period resolver hooks prepended before ``doxtr_period_resolver_hooks``.
   * - ``doxtr_smart_table_business_days``
     - ``None``
     - Working weekdays override over ``doxtr_business_days``.
   * - ``doxtr_smart_table_autoload_theme_core``
     - ``True``
     - Auto-load ``doxtr_theme_core`` when importable.
   * - ``doxtr_smart_table_use_theme_core``
     - ``"auto"``
     - Theme-core palette/dark-mode integration (``"auto"``, ``True``, ``False``).
   * - ``doxtr_smart_table_csv_bom``
     - ``False``
     - Prefix generated CSV exports with UTF-8 BOM (``utf-8-sig``).
