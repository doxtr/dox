Filtering and time periods
**************************

All active filter options (``:filter:``, ``:tags:``, ``:query:``, and
``:period:`` / ``:start:`` / ``:end:``) combine with logical ``AND``.

Boolean column filtering (``:filter:``)
=======================================

``:filter:`` takes comma- or newline-separated ``Column=expr`` or
``Column!=expr`` predicates.  Inside any expression you can use:

- ``!term`` or ``not term`` to negate
- ``and`` / ``&`` and ``or`` / ``|``
- Grouping parentheses ``(...)``
- Wildcards (``*``, ``?``) and regex literals (``/pattern/i``)

.. code-block:: rst

   .. smart-table:: Filtered with Negation and Boolean Grouping
      :file: files/deliverables.csv
      :filter: Status=!Blocked, Tags=platform and !deprecated
      :columns: Deliverable, Owner, Status, Tags

.. smart-table:: Filtered with Negation and Boolean Grouping
   :file: files/deliverables.csv
   :filter: Status=!Blocked, Tags=platform and !deprecated
   :columns: Deliverable, Owner, Status, Tags

Tag filtering (``:tags:`` and ``:tags-column:``)
================================================

``:tags:`` is a dedicated shorthand targeting the table's tag column
(auto-detects ``tags`` / ``tag`` / ``labels``, or specify ``:tags-column:``):

.. code-block:: rst

   .. smart-table:: Tag Filter (Exclude Deprecated, Match Core or Docs)
      :file: files/deliverables.csv
      :tags: (platform or docs) and !deprecated
      :columns: Deliverable, Tags, Status

.. smart-table:: Tag Filter (Exclude Deprecated, Match Core or Docs)
   :file: files/deliverables.csv
   :tags: (platform or docs) and !deprecated
   :columns: Deliverable, Tags, Status

Restricted AST expressions (``:query:``)
========================================

Use ``:query:`` for cross-column numeric, string, regex, or tag conditions.
Columns are available by slugified header name alongside ``val(col)``,
``cell(col)``, ``tags(col)``, ``date(col)``, ``match(pattern, str)``, and
registered functions from ``doxtr_query_functions``:

.. code-block:: rst

   .. smart-table:: High-Budget Deliverables (>= 3,000)
      :file: files/deliverables.csv
      :query: val("Hours") * val("Rate") >= 3000 and Status != "Blocked"
      :columns: Deliverable, Owner, Status, Hours, Rate

.. smart-table:: High-Budget Deliverables (>= 3,000)
   :file: files/deliverables.csv
   :query: val("Hours") * val("Rate") >= 3000 and Status != "Blocked"
   :columns: Deliverable, Owner, Status, Hours, Rate

Dynamic time-period filtering & cell expressions
================================================

``doxtr_smart_table`` shares ``doxtr_period_calendars`` and
``doxtr_business_days`` with :doc:`../roadmap/roadmap` via
:doc:`../data-core/data-core`.

In ``deliverables.csv``, ``Search Index`` uses ``End = @start() + 30 days`` —
resolved dynamically before period matching runs:

.. code-block:: rst

   .. smart-table:: Active Deliverables in Current PI (Excel Calendar)
      :file: files/deliverables.csv
      :period: current-pi
      :period-match: overlap
      :columns: Deliverable, Start, End, Status

.. smart-table:: Active Deliverables in Current PI (Excel Calendar)
   :file: files/deliverables.csv
   :period: current-pi
   :period-match: overlap
   :columns: Deliverable, Start, End, Status

You can also supply a per-table calendar file with ``:calendar-file:``, select
strict inclusion with ``:period-match: within`` (options: ``overlap``,
``within``, ``starts-in``, ``ends-in``), specify explicit ``:start-column:`` /
``:end-column:`` / ``:date-column:``, keep blank-date rows via
``:period-keep-undated:``, or disable ``@<period>`` cell expansion via
``:resolve-period-cells: false``:

.. code-block:: rst

   .. smart-table:: Deliverables Starting & Ending Strictly Inside Q1 2027
      :file: files/deliverables.csv
      :calendar-file: files/pi-calendar.csv
      :period: PI-2027-Q1
      :period-match: within
      :columns: Deliverable, Start, End, Status

.. smart-table:: Deliverables Starting & Ending Strictly Inside Q1 2027
   :file: files/deliverables.csv
   :calendar-file: files/pi-calendar.csv
   :period: PI-2027-Q1
   :period-match: within
   :columns: Deliverable, Start, End, Status
