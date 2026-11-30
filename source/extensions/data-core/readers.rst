Multi-format readers
********************

``doxtr_data_core.readers`` normalizes all supported table backends into a
canonical :class:`~doxtr_data_core.model.TableModel` intermediate
representation.  Because period calendars use the exact same readers as
``doxtr-smart-table``, every format listed below works interchangeably for
both tables and period calendars.

Supported file formats
======================

.. list-table::
   :header-rows: 1
   :widths: 18 22 60

   * - Format
     - Extensions
     - Notes
   * - CSV / TSV
     - ``.csv``, ``.tsv``
     - Supports custom delimiters (``tab``, ``space``, ``U+XXXX``), quote/escape characters, multi-file header-aligned concatenation, and remote HTTP(S) URLs.
   * - Excel
     - ``.xlsx``, ``.xlsm``
     - Supports ``sheet`` selection by name or 0-based index, A1 ``cell_range`` slicing, cached formula evaluation (``evaluate_formulas=True``), ISO date formatting, and merged cell spans.
   * - OpenDocument
     - ``.ods``, ``.fods``
     - Supports ``sheet`` selection, A1 ``cell_range`` slicing, typed date/float/boolean extraction, merged spans, and safe skipping of LibreOffice trailing repeated blank rows/columns.
   * - reStructuredText
     - ``.rst``, ``.rsti``
     - Supports grid tables, simple tables, and two-level bullet-list tables (preserving rich inline RST nodes).

Python API overview
===================

.. code-block:: python

   from doxtr_data_core.readers import load_table_from_file, load_table_from_string

   model = load_table_from_file(
       "data/deliverables.xlsx",
       sheet="PI Calendar",
       cell_range="A1:D20",
       header_rows=1,
   )
   print(model.header_names)
   for row in model.rows:
       print([cell.raw for cell in row.cells])
