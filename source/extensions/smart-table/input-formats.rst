Input formats and directives
****************************

``.. smart-table::`` auto-detects the format from ``:file:`` extension or from
the inline body syntax.  You can also force a format with ``:format:`` or use
one of the explicit aliases (``.. smart-table-csv::``,
``.. smart-table-list::``, ``.. smart-table-sheet::``).

RST grid tables
===============

.. code-block:: rst

   .. smart-table:: Grid Table with Totals
      :total-columns: Hours

      +---------------+-------+-------+
      | Task          | Owner | Hours |
      +===============+=======+=======+
      | Schema Design | Alice | 6     |
      +---------------+-------+-------+
      | Parser Core   | Bob   | 14    |
      +---------------+-------+-------+

.. smart-table:: Grid Table with Totals
   :total-columns: Hours

   +---------------+-------+-------+
   | Task          | Owner | Hours |
   +===============+=======+=======+
   | Schema Design | Alice | 6     |
   +---------------+-------+-------+
   | Parser Core   | Bob   | 14    |
   +---------------+-------+-------+

RST simple tables
=================

.. code-block:: rst

   .. smart-table:: Simple Table Sorted Descending
      :sort-by: Score:desc

      =========  =====
      Component  Score
      =========  =====
      Filters    92
      Exporters  98
      =========  =====

.. smart-table:: Simple Table Sorted Descending
   :sort-by: Score:desc

   =========  =====
   Component  Score
   =========  =====
   Filters    92
   Exporters  98
   =========  =====

RST list tables (``smart-table-list``)
======================================

Use ``.. smart-table-list::`` (or ``:format: list`` on ``.. smart-table::``)
with standard two-level bullet lists.  Set ``:header-rows: 1`` to mark the
first row as column headers:

.. code-block:: rst

   .. smart-table-list:: List Table Example
      :header-rows: 1

      * - Feature
        - Status
        - Notes
      * - Client sorting
        - Ready
        - Zero dependencies
      * - ODF reader
        - Ready
        - Supports ``.ods`` and ``.fods``

.. smart-table-list:: List Table Example
   :header-rows: 1

   * - Feature
     - Status
     - Notes
   * - Client sorting
     - Ready
     - Zero dependencies
   * - ODF reader
     - Ready
     - Supports ``.ods`` and ``.fods``

Inline and external CSV / TSV (``smart-table-csv``)
===================================================

``.. smart-table-csv::`` exposes all standard ``csv-table`` options
(``:delim:``, ``:quote:``, ``:escape:``, ``:keepspace:``, ``:encoding:``,
``:header:``, ``:header-rows:``, ``:stub-columns:``, ``:url:``) alongside
smart-table filtering and formulas:

.. code-block:: rst

   .. smart-table-csv:: Custom Delimiter CSV
      :delim: ;
      :formulas: Qty=SUM(col("Qty"))

      Item;Category;Qty
      Switches;Hardware;12
      Cables;Hardware;35

.. smart-table-csv:: Custom Delimiter CSV
   :delim: ;
   :formulas: Qty=SUM(col("Qty"))

   Item;Category;Qty
   Switches;Hardware;12
   Cables;Hardware;35

External TSV files (``deliverables.tsv``) are detected automatically by
extension:

.. smart-table:: TSV File Auto-Detection
   :file: files/deliverables.tsv
   :columns: Deliverable, Owner, Status, Hours

Excel workbooks (``.xlsx`` / ``.xlsm``) and ``smart-table-sheet``
=================================================================

Select any worksheet by name or 0-based tab index via ``:sheet:``, restrict to
an A1 slice with ``:cell-range:``, and control cached formula reading via
``:evaluate-formulas:`` (``true`` by default):

.. code-block:: rst

   .. smart-table-sheet:: Excel Sheet & Range Selection
      :file: files/deliverables.xlsx
      :sheet: Deliverables
      :cell-range: A1:G5
      :columns: Deliverable, Team, Status, Hours
      :total-columns: Hours

.. smart-table-sheet:: Excel Sheet & Range Selection
   :file: files/deliverables.xlsx
   :sheet: Deliverables
   :cell-range: A1:G5
   :columns: Deliverable, Team, Status, Hours
   :total-columns: Hours

Merged cells & ``:unmerge-fill:``
---------------------------------

Merged cells are preserved verbatim when row structure is unchanged.  Whenever
filtering, sorting, computing, or column reordering runs, ``:unmerge-fill:``
expands spans safely (``repeat`` duplicates the origin value across covered
cells; ``empty`` leaves covered cells blank):

.. code-block:: rst

   .. smart-table:: Merged Schedule (Unmerged with Repeat on Filter)
      :file: files/deliverables.xlsx
      :sheet: MergedSchedule
      :filter: Track=Platform
      :unmerge-fill: repeat

.. smart-table:: Merged Schedule (Unmerged with Repeat on Filter)
   :file: files/deliverables.xlsx
   :sheet: MergedSchedule
   :filter: Track=Platform
   :unmerge-fill: repeat

OpenDocument spreadsheets (``.ods`` and ``.fods``)
==================================================

Both zipped ``.ods`` and flat XML ``.fods`` spreadsheets are supported natively,
including LibreOffice trailing repeated-row trimming:

.. code-block:: rst

   .. smart-table:: Service Metrics (.ods)
      :file: files/metrics.ods
      :formulas: Availability=ROUND(AVG(col("Availability")), 2), LatencyMs=MAX(col("LatencyMs"))

.. smart-table:: Service Metrics (.ods)
   :file: files/metrics.ods
   :formulas: Availability=ROUND(AVG(col("Availability")), 2), LatencyMs=MAX(col("LatencyMs"))

.. code-block:: rst

   .. smart-table:: Reader Benchmarks (.fods)
      :file: files/metrics.fods
      :sort-by: RowsPerSec:desc

.. smart-table:: Reader Benchmarks (.fods)
   :file: files/metrics.fods
   :sort-by: RowsPerSec:desc

Literal cells (``:literal-cells:``)
===================================

By default, every cell is parsed as reStructuredText so inline markup, roles,
and links render normally.  Pass ``:literal-cells:`` when cells contain raw
characters such as ``*`` or ````` that should display verbatim:

.. smart-table:: Literal Cell Mode
   :literal-cells:
   :interactive: false

   Pattern,Meaning
   *urgent*,Literal asterisks not italic
   `raw`,Literal backticks
