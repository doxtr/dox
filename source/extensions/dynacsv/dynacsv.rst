*************
doxtr-dynacsv
*************

``doxtr-dynacsv`` extends Sphinx's ``.. csv-table::`` directive via
``.. csv-table-with-total::`` to compute dynamic column sums and formula
expressions directly in rendered documentation tables.

.. note::

   ``doxtr-dynacsv`` is superseded by :doc:`../smart-table/smart-table`, which
   adds support for grid, simple, list, CSV/TSV, XLSX, ODS, and FODS tables,
   row filtering, period windows, computed columns, xlinks, theme-core tones,
   interactive HTML sorting/filtering, and downloadable exports — while
   providing a drop-in ``.. csv-table-with-total::`` compatibility alias.

Usage
=====

Enable the extension in :file:`conf.py`:

.. code-block:: python

   extensions = [
       "doxtr_dynacsv",
   ]

Then author dynamic total or formula rows in reStructuredText:

.. code-block:: rst

   .. csv-table-with-total:: Quarterly Effort
      :file: effort.csv
      :header-rows: 1
      :total-columns: 1, 2
      :total-label: Total Effort
      :total-label-column: 0

Or supply per-column formulas:

.. code-block:: rst

   .. csv-table-with-total:: Readiness Check
      :file: checks.csv
      :header-rows: 1
      :formulas: 2=SUM(col(2)), 3=COUNTIF(col(1), "True")

Directive Options
=================

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Option
     - Purpose
   * - ``:total-columns:``
     - Comma-separated 0-based column indices to sum automatically.
   * - ``:total-label:``
     - Text label placed in the totals row (default ``"Total"``).
   * - ``:total-label-column:``
     - 0-based column index receiving the totals label (default ``0``).
   * - ``:formulas:``
     - Column-mapped formulas (e.g. ``2=SUM(col(2)), 3=COUNTIF(col(1), "True")``).

Supported Formula Functions
===========================

Formulas support ``col(n)``, ``num(values)``, ``val(cell)``, along with
``SUM``, ``COUNT``, ``COUNTA``, ``COUNTIF``, ``SUMIF``, ``AVG``, ``MIN``,
``MAX``, and ``ROUND``.
