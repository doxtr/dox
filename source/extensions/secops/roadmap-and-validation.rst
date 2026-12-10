Roadmaps, PI/sprint sync, and build-time validation
***************************************************

Connecting ``planned_pi`` and ``planned_sprint`` to ``doxtr-roadmap``
=====================================================================

``doxtr_secops`` reuses ``doxtr-data-core``'s period engine, reading calendars
from ``doxtr_period_calendars``, ``doxtr_roadmap_period_calendars``, and
``doxtr_secops_period_calendars``.

For each open remediation:

1. ``planned_sprint`` is resolved first (matching exact names such as ``S26-4``
   or composite names like ``PI-2026-Q4-S26-4``).
2. If no sprint is set, ``planned_pi`` is resolved (e.g. ``PI-2026-Q4``).
3. If neither PI nor sprint resolves, ``planned_date`` supplies a single-day
   target window.
4. Resolved end dates automatically drive overdue checks (``today > end``) and
   timeline bar extents.

PlantUML Gantt roadmap (``doxtr-roadmap``)
------------------------------------------

When ``doxtr_roadmap`` and ``sphinxcontrib.plantuml`` are loaded,
``.. secops-timeline::`` (or ``:renderer: plantuml``) emits a full PlantUML
Gantt chart with PI/sprint windows, team or PI sections, theme-core colors, and
clickable CVE/ticket links:

.. code-block:: rst

   .. secops-timeline:: Remediation Roadmap by Team (PlantUML)
      :renderer: plantuml
      :group-by: team
      :scale: weekly
      :today: 2026-10-20

.. secops-timeline:: Remediation Roadmap by Team (PlantUML)
   :renderer: plantuml
   :group-by: team
   :scale: weekly
   :today: 2026-10-20

Native inline SVG timeline
--------------------------

Set ``:renderer: svg`` (or omit ``doxtr-roadmap`` so ``:renderer: auto`` selects
SVG automatically) to render a lightweight, zero-Java, CSS-variable-themed
inline SVG timeline with PI/sprint shaded background bands, a Today marker,
``raised_at`` markers, and ``due_date`` vertical ticks:

.. code-block:: rst

   .. secops-timeline:: Remediation Schedule by PI (Inline SVG)
      :renderer: svg
      :group-by: pi
      :show-calendar-bands: true
      :today: 2026-10-20

.. secops-timeline:: Remediation Schedule by PI (Inline SVG)
   :renderer: svg
   :group-by: pi
   :show-calendar-bands: true
   :today: 2026-10-20

Build-time validation & strict CI mode
======================================

Every Sphinx build inspects the dataset and emits deduplicated Sphinx warnings
(``type="secops"``) for any integrity or SLA guardrail issue. Set
``doxtr_secops_strict = True`` in :file:`conf.py`, pass ``:strict:`` on a
directive, or list specific codes in ``doxtr_secops_fail_on`` to fail CI builds:

You can run the exact same guardrails outside Sphinx inside CI or locally
via the standalone CLI:

.. code-block:: bash

   doxtr-secops validate --strict
   doxtr-secops validate --fail-on broken_item_link,overdue_due_date --json

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Validation Code
     - Trigger Condition
   * - ``missing_required_columns``
     - A table is missing required schema columns (always treated as an error).
   * - ``broken_item_link``, ``broken_target_link``
     - A ``remediations`` row references an unknown ``item_id`` or ``target_id``.
   * - ``duplicate_remediation_key``
     - More than one row in ``remediations`` shares ``(item_id, target_id[, component])``; warns and keeps the last row.
   * - ``missing_target_team``, ``missing_target_environment``, ``missing_target_exposure``, ``missing_target_criticality``
     - A target row is missing a required ``team``, ``environment``, ``exposure``, or ``criticality`` value.
   * - ``invalid_exposure``, ``invalid_environment``, ``invalid_criticality``, ``invalid_data_classification``, ``invalid_auth_boundary``
     - Unrecognized zone or classification token on ``targets`` (validated against active ``doxtr_secops_*_map`` settings).
   * - ``invalid_item_type``, ``invalid_severity``, ``invalid_exploit_maturity``, ``invalid_status``, ``invalid_remediation_type``, ``invalid_compensating_control``, ``invalid_reachability``
     - Unrecognized enum value in ``items`` or ``remediations``.
   * - ``invalid_date``, ``invalid_cvss_score``, ``invalid_epss``, ``invalid_cve_id``
     - Malformed ``YYYY-MM-DD`` date, out-of-range CVSS/EPSS, or malformed ``CVE-YYYY-NNNN`` ID.
   * - ``missing_raised_at``, ``missing_resolved_at``, ``open_item_has_resolved_at``
     - Missing required dates or ``resolved_at`` populated on an open status.
   * - ``inconsistent_dates``
     - ``due_date < raised_at``, ``resolved_at < raised_at``, or ``resolved_at < started_at``.
   * - ``unknown_period``
     - ``planned_pi`` or ``planned_sprint`` cannot be resolved against configured period calendars.
   * - ``overdue_due_date``, ``overdue_planned_period``, ``overdue_planned_date``
     - Open item has passed its ``due_date``, resolved PI/sprint end date, or ``planned_date``.
   * - ``unplanned_open_item``
     - Open item (including implied ``unpatched``) lacks ``planned_pi``, ``planned_sprint``, and ``planned_date`` past ``doxtr_secops_grace_days``.
