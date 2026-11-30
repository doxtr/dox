Computed columns and summary formulas
*************************************

Per-row computed columns (``:compute:``)
========================================

Use ``:compute:`` to add derived columns or transform existing columns in place.
Expressions are evaluated safely per row via ``doxtr_data_core.query.evaluate_expr``
and can use custom helpers configured in ``doxtr_query_functions`` /
``doxtr_smart_table_functions`` (such as ``ceil`` configured in this site's
:file:`conf.py`):

.. code-block:: rst

   .. smart-table:: Derived Cost and Tier Columns
      :file: files/deliverables.csv
      :compute:
         Cost=val("Hours") * val("Rate"),
         Weeks=ceil(val("Hours") / 8),
         Status=upper(Status)
      :columns: Deliverable, Status, Hours, Weeks, Cost
      :formulas: Hours=SUM(col("Hours")), Cost=SUM(col("Cost"))

.. smart-table:: Derived Cost and Tier Columns
   :file: files/deliverables.csv
   :compute:
      Cost=val("Hours") * val("Rate"),
      Weeks=ceil(val("Hours") / 8),
      Status=upper(Status)
   :columns: Deliverable, Status, Hours, Weeks, Cost
   :formulas: Hours=SUM(col("Hours")), Cost=SUM(col("Cost"))

Summary rows (``:total-columns:``, ``:formulas:``, ``:summary-rows:``)
=======================================================================

Aggregate formulas run on the **post-filtered** rows via ``col(ref)``, while
``all_col(ref)`` accesses **pre-filtered** rows (for percentage-of-total
calculations).  Multiple footer rows can be defined with ``:summary-rows:``:

.. code-block:: rst

   .. smart-table:: Multi-Row Budget Summary
      :file: files/deliverables.csv
      :filter: Status=!Blocked
      :compute: Cost=val("Hours") * val("Rate")
      :columns: Deliverable, Status, Hours, Cost
      :total-label-column: Deliverable
      :summary-rows:
         Active Total | Hours=SUM(col("Hours")), Cost=SUM(col("Cost"))
         Done Only | Hours=SUMIF(col("Status"), "Done", col("Hours")), Cost=SUMIF(col("Status"), "Done", col("Cost"))
         Share of All Hours | Hours=PERCENT(SUM(col("Hours")), SUM(all_col("Hours")), 1)

.. smart-table:: Multi-Row Budget Summary
   :file: files/deliverables.csv
   :filter: Status=!Blocked
   :compute: Cost=val("Hours") * val("Rate")
   :columns: Deliverable, Status, Hours, Cost
   :total-label-column: Deliverable
   :summary-rows:
      Active Total | Hours=SUM(col("Hours")), Cost=SUM(col("Cost"))
      Done Only | Hours=SUMIF(col("Status"), "Done", col("Hours")), Cost=SUMIF(col("Status"), "Done", col("Cost"))
      Share of All Hours | Hours=PERCENT(SUM(col("Hours")), SUM(all_col("Hours")), 1)

``doxtr-dynacsv`` compatibility (``.. csv-table-with-total::``)
===============================================================

When ``doxtr_smart_table_dynacsv_compat = True`` (the default), existing
``.. csv-table-with-total::`` directives continue to work identically:

.. code-block:: rst

   .. csv-table-with-total:: DynaCSV Compatibility Example
      :file: files/deliverables.csv
      :header-rows: 1
      :columns: 0, 2, 6
      :formulas: 2=SUMIF(col(1), "Done", col(2))
      :total-label: Done Hours
      :total-label-column: 0

.. csv-table-with-total:: DynaCSV Compatibility Example
   :file: files/deliverables.csv
   :header-rows: 1
   :columns: 0, 2, 6
   :formulas: 2=SUMIF(col(1), "Done", col(2))
   :total-label: Done Hours
   :total-label-column: 0
