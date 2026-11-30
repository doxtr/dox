Getting started with Smart Table
********************************

Installation
============

.. code-block:: bash

   pip install doxtr-smart-table

Enable ``doxtr_smart_table`` in :file:`conf.py` (optionally alongside
``doxtr_data_core``, ``doxtr_xlink``, and ``doxtr_theme_core``):

.. code-block:: python

   extensions = [
       "doxtr_theme_core",
       "doxtr_xlink",
       "doxtr_data_core",
       "doxtr_smart_table",
   ]

Full configuration example
==========================

Every global setting exposed by ``doxtr_smart_table`` can be placed in
:file:`conf.py`:

.. code-block:: python

   # Enable client-side sorting & live filtering on HTML tables (default: True)
   doxtr_smart_table_interactive = True

   # Default downloadable export formats appended to every table (default: [])
   doxtr_smart_table_export = []  # e.g. ["csv", "xlsx", "ods"]

   # Register .. csv-table-with-total:: as a drop-in alias for doxtr-dynacsv
   doxtr_smart_table_dynacsv_compat = True

   # Custom helper functions exposed to :compute:, :query:, and :formulas:
   # Use pickle-safe dotted paths ("module:callable" or "module.callable")
   doxtr_smart_table_functions = {
       "ceil": "math.ceil",
   }

   # Query runtime error behaviour (False raises build error; True warns & keeps row)
   doxtr_smart_table_query_fail_open = False

   # Override or extend shared doxtr_period_* settings just for smart tables
   doxtr_smart_table_period_calendars = {
       "current-pi": {
           "file": "extensions/smart-table/files/deliverables.xlsx",
           "sheet": "PI Calendar",
           "section": "PI",
           "on_miss": "future",
       },
   }
   doxtr_smart_table_period_calendars_options = {}
   doxtr_smart_table_period_resolver_hooks = []
   doxtr_smart_table_business_days = ["mon", "tue", "wed", "thu", "fri"]

   # Theme-core auto-loading and activation ("auto", True, or False)
   doxtr_smart_table_autoload_theme_core = True
   doxtr_smart_table_use_theme_core = "auto"

   # Include UTF-8 BOM in CSV exports for legacy Excel versions (default: False)
   doxtr_smart_table_csv_bom = False

Quick example
=============

.. code-block:: rst

   .. smart-table:: Core Deliverables Snapshot
      :file: files/deliverables.csv
      :filter: Status=!Blocked
      :compute: Budget=val("Hours") * val("Rate")
      :sort-by: Budget:desc
      :columns: Deliverable, Owner, Status, Hours, Budget as Cost (EUR)
      :total-columns: Hours, Budget

.. smart-table:: Core Deliverables Snapshot
   :file: files/deliverables.csv
   :filter: Status=!Blocked
   :compute: Budget=val("Hours") * val("Rate")
   :sort-by: Budget:desc
   :columns: Deliverable, Owner, Status, Hours, Budget as Cost (EUR)
   :total-columns: Hours, Budget
