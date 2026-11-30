Data Core reference
*******************

Configuration reference
=======================

The table below documents every ``conf.py`` setting registered by
``doxtr_data_core``:

.. list-table::
   :header-rows: 1
   :widths: 34 16 50

   * - Config key
     - Default
     - Description
   * - ``doxtr_period_calendars``
     - ``{}``
     - Mapping of trigger keyword to path string or calendar spec dict (``file``, ``sheet``, ``cell_range``, ``format``, ``section``, ``match``, ``on_miss``, ``reference``, ``name_column``, ``start_column``, ``end_column``, ``section_column``, ``evaluate_formulas``).
   * - ``doxtr_period_calendars_options``
     - ``{}``
     - Mapping of calendar keyword to per-file option string (e.g. ``"ignore=tags,link"``) for CSV calendars.
   * - ``doxtr_period_resolver_hooks``
     - ``[]``
     - Ordered list of callables or dotted paths ``(token, ctx) -> (start, end) | date | None`` tried before built-in resolvers.
   * - ``doxtr_business_days``
     - ``None``
     - Working weekdays for ``businessdays`` math. ``None`` = Monday–Friday; accepts weekday names, abbreviations, or integers ``0..6`` (Mon=0).
   * - ``doxtr_allowed_tags``
     - ``{}``
     - Shared static tag allow-list mapping tag slug to display label or ``(label, description)``.
   * - ``doxtr_allowed_tag_patterns``
     - ``{}``
     - Shared regex allow-list mapping fullmatch pattern strings to ``(label, description)``.
   * - ``doxtr_query_functions``
     - ``{}``
     - Mapping of function name to callable or pickle-safe dotted import path exposed in ``:query:``, ``:compute:``, and ``:formulas:``.

Precedence rules
================

When an extension registers its own scoped override (such as
``doxtr_roadmap_period_calendars`` or ``doxtr_smart_table_functions``), values
merge on top of ``doxtr_data_core`` defaults so shared settings remain in effect
for every non-overridden key.
