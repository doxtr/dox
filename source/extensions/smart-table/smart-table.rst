***********
Smart Table
***********

``doxtr_smart_table`` provides a unified ``.. smart-table::`` directive (along
with specialized ``.. smart-table-csv::``, ``.. smart-table-list::``,
``.. smart-table-sheet::``, and backward-compatible
``.. csv-table-with-total::`` directives) for authoring rich, dynamic tables in
Sphinx.

Key capabilities
================

- **All standard & spreadsheet formats**: RST grid tables, simple tables, list
  tables, inline/external/glob/URL CSV & TSV, Excel (``.xlsx`` / ``.xlsm``)
  with tab & range selection, and OpenDocument (``.ods`` / ``.fods``).
- **Column projection & sorting**: Select, exclude (``!Column``), reorder, and
  rename columns; apply type-aware multi-column sorting.
- **Computed columns & summary formulas**: Derive or transform per-row columns
  with ``:compute:`` and append dynamic totals/aggregates with
  ``:total-columns:``, ``:formulas:``, and ``:summary-rows:``.
- **Filtering & dynamic periods**: Combine boolean ``:filter:`` expressions
  (with ``!`` / ``not`` negation), ``:tags:``, restricted AST ``:query:``
  expressions, and ``:period:`` / ``:start:`` / ``:end:`` time-window filters
  powered by :doc:`../data-core/data-core`.
- **XLink resolution & theme integration**: Resolve ``:xlink:`` roles and bare
  xlink IDs via ``:xlink-columns:``, apply conditional ``:row-tone:`` /
  ``:cell-tone:`` styling using ``doxtr-theme-core`` light & dark palettes, and
  export cleanly to HTML (with client-side sorting/filtering), LaTeX/PDF, EPUB,
  Confluence, ODT, plus downloadable ``.csv`` / ``.xlsx`` / ``.ods`` files.

.. toctree::
   :maxdepth: 2
   :hidden:

   getting-started
   input-formats
   columns-and-sorting
   filtering-and-periods
   computed-and-formulas
   styling-xlinks-and-exports
   reference
