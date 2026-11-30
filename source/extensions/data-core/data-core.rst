*********
Data Core
*********

``doxtr_data_core`` is the shared data foundation used across the Doxtr
documentation ecosystem (including :doc:`../roadmap/roadmap` and
:doc:`../smart-table/smart-table`).  It provides a single, consistent
implementation for:

- Multi-format tabular readers (``.csv``, ``.tsv``, ``.xlsx``, ``.xlsm``,
  ``.ods``, ``.fods``, and RST ``grid`` / ``simple`` / ``list`` tables)
- Dynamic period calendars, calendar math, business-day arithmetic, and
  ``@<period>`` cell references
- Restricted AST query and expression evaluation (no ``eval()``)
- Boolean and hierarchical tag filter parsing with ``!`` / ``not`` negation
- Shared ``doxtr-xlink`` cell resolution

.. toctree::
   :maxdepth: 2
   :hidden:

   getting-started
   readers
   periods
   queries-and-tags
   reference
