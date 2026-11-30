Columns, renaming, and sorting
******************************

Selecting, reordering, and renaming (``:columns:``)
===================================================

Use ``:columns:`` to choose which columns render, reorder them, or rename headers
using ``<source> as <Display Name>``.  Columns can be addressed by header name
or 0-based index:

.. code-block:: rst

   .. smart-table:: Projected & Renamed Columns
      :file: files/deliverables.csv
      :columns: Deliverable as Work Item, Owner, Status, Hours as Est. Hours
      :widths: 38, 18, 18, 16

.. smart-table:: Projected & Renamed Columns
   :file: files/deliverables.csv
   :columns: Deliverable as Work Item, Owner, Status, Hours as Est. Hours
   :widths: 38, 18, 18, 16

Excluding columns (``!Column``)
===============================

Prefix every entry in ``:columns:`` with ``!`` to keep all other columns in
their original order:

.. code-block:: rst

   .. smart-table:: Hide Internal Columns
      :file: files/deliverables.csv
      :columns: !Tags, !Rate, !Link

.. smart-table:: Hide Internal Columns
   :file: files/deliverables.csv
   :columns: !Tags, !Rate, !Link

Multi-column sorting (``:sort-by:`` and ``:sort-order:``)
=========================================================

Specify one or more sort keys with optional ``:asc`` / ``:desc`` suffixes
(numbers and ISO dates sort numerically/chronologically, and empty cells
always sort last):

.. code-block:: rst

   .. smart-table:: Sorted by Status (asc) then Hours (desc)
      :file: files/deliverables.csv
      :sort-by: Status:asc, Hours:desc
      :columns: Deliverable, Status, Hours, Owner

.. smart-table:: Sorted by Status (asc) then Hours (desc)
   :file: files/deliverables.csv
   :sort-by: Status:asc, Hours:desc
   :columns: Deliverable, Status, Hours, Owner
