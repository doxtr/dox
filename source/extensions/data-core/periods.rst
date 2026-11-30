Periods and shared calendars
****************************

Dynamic period resolution converts symbolic tokens (``current-pi``,
``current-quarter``, ``now() - 10 businessdays``) and cell references
(``@PI-2027-Q1``, ``@start() + 30 days``) into concrete ISO date windows.

Configuring ``doxtr_period_calendars``
======================================

Every entry in ``doxtr_period_calendars`` maps a keyword to either a file
path string or a dictionary specifying sheet, range, section, fallback, and
column overrides.  All reader formats (CSV, TSV, XLSX, XLSM, ODS, FODS, RST)
are supported:

.. code-block:: python

   doxtr_period_calendars = {
       # 1. Multi-sheet Excel workbook calendar
       "current-pi": {
           "file": "extensions/smart-table/files/deliverables.xlsx",
           "sheet": "PI Calendar",
           "section": "PI",
           "on_miss": "future",       # "future" | "past" | "error"
       },
       # 2. OpenDocument (.ods) sprint calendar with explicit column names
       "current-sprint": {
           "file": "calendars/sprints.ods",
           "sheet": "Sprints",
           "cell_range": "A1:D50",
           "name_column": "Sprint",
           "start_column": "Begin",
           "end_column": "Finish",
           "reference": "now()+7 days",
       },
       # 3. RST grid-table calendar (bare path string shorthand)
       "freeze-window": "extensions/smart-table/files/pi-calendar.rsti",
   }

Per-calendar file options
=========================

Use ``doxtr_period_calendars_options`` to attach ``doxtr-roadmap`` style
per-file options (such as ignoring columns) to CSV calendar entries:

.. code-block:: python

   doxtr_period_calendars_options = {
       "current-pi": "ignore=tags,link",
   }

Custom business days & resolver hooks
=====================================

Customize working days with ``doxtr_business_days`` and plug in Python
callbacks via ``doxtr_period_resolver_hooks`` (pickle-safe dotted paths):

.. code-block:: python

   # Sun–Thu workweek (day names, abbreviations, or Mon=0..Sun=6 integers)
   doxtr_business_days = ["sunday", "monday", "tuesday", "wednesday", "thursday"]

   # Custom resolver hooks tried after literal ISO dates and before calendars
   doxtr_period_resolver_hooks = [
       "my_docs_helpers.periods:resolve_fiscal_quarter",
   ]

A hook callable receives ``(token, ctx)`` and returns a ``datetime.date``, a
``(start_date, end_date)`` tuple, or ``None`` to fall through to built-in
resolvers.

Built-in calendar math & cell syntax
====================================

- Keywords: ``current-year``, ``current-quarter``, ``current-month``,
  ``current-week``
- Anchors & arithmetic: ``now()``, ``today``, ``now() + 2 weeks``,
  ``today - 10 businessdays``, ``now() + 1 month - 3 days``
- Cell references: ``@PI-2027-Q1``, ``@current-pi``, ``@start() + 30 days``,
  ``@end() - 2 weeks``
