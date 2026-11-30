Getting started with Data Core
******************************

Installation & activation
=========================

``doxtr-data-core`` is installed automatically as a dependency of
``doxtr-roadmap`` and ``doxtr-smart-table``, or standalone via:

.. code-block:: bash

   pip install doxtr-data-core

Add it explicitly to :file:`conf.py` when you want to declare shared
``doxtr_*`` settings once for all Doxtr extensions (it is also auto-loaded by
``doxtr_roadmap`` and ``doxtr_smart_table``):

.. code-block:: python

   extensions = [
       "doxtr_data_core",
       "doxtr_roadmap",
       "doxtr_smart_table",
   ]

Minimal shared configuration
============================

Configure your organization's period calendars, working week, allowed tags,
and safe custom functions in one place in :file:`conf.py`:

.. code-block:: python

   doxtr_period_calendars = {
       "current-pi": {
           "file": "data/company-calendar.xlsx",
           "sheet": "PI Rhythm",
           "section": "PI",
           "on_miss": "future",
       },
   }

   doxtr_business_days = ["monday", "tuesday", "wednesday", "thursday", "friday"]

   doxtr_query_functions = {
       "ceil": "math.ceil",
   }

Extension-specific settings (such as ``doxtr_roadmap_period_calendars`` or
``doxtr_smart_table_period_calendars``) automatically inherit these shared
defaults and override individual keys whenever needed.
