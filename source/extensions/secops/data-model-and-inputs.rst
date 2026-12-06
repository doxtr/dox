Data model, CVE metadata, and input formats
*********************************************

``doxtr_secops`` joins three normalized tables—**targets**, **items**, and
**remediations**—across CSV/TSV directories, Excel workbooks, and OpenDocument
spreadsheets.

Spreadsheet backends
====================

Choose whichever backend matches your workflow:

1. **CSV / TSV directory**: A folder containing ``targets.csv``, ``items.csv``,
   and ``remediations.csv`` (or ``.tsv``, matched case-insensitively). Great for
   GitOps workflows and clean pull-request diffs.
2. **Excel workbook (``.xlsx`` / ``.xlsm``)**: A single workbook with
   worksheets named ``targets``, ``items``, and ``remediations``
   (case-insensitive). Native Excel date cells are preserved automatically.
3. **OpenDocument workbook (``.ods`` / ``.fods``)**: A LibreOffice/Calc
   workbook with ``targets``, ``items``, and ``remediations`` tabs.
4. **Mixed or sharded files**: Pass explicit ``:targets:``, ``:items:``, and
   ``:remediations:`` options—``:remediations:`` accepts comma-separated paths
   or glob patterns (e.g. ``remediations/*.csv``) so individual teams can
   maintain separate status sheets that merge cleanly at build time.

Live Excel (``.xlsx``) source example
-------------------------------------

.. code-block:: rst

   .. secops-matrix:: Items x Targets Matrix (Excel Workbook)
      :source: files/secops_tracker.xlsx
      :today: 2026-10-20

.. secops-matrix:: Items x Targets Matrix (Excel Workbook)
   :source: files/secops_tracker.xlsx
   :today: 2026-10-20

Live OpenDocument (``.ods``) source example
-------------------------------------------

.. code-block:: rst

   .. secops-table:: Homelab Findings (OpenDocument Workbook)
      :source: files/secops_tracker.ods
      :team: Homelab
      :columns: Item,Severity,Target,Component,State,Status,Planned / Due
      :today: 2026-10-20

.. secops-table:: Homelab Findings (OpenDocument Workbook)
   :source: files/secops_tracker.ods
   :team: Homelab
   :columns: Item,Severity,Target,Component,State,Status,Planned / Due
   :today: 2026-10-20

Table schemas
=============

``targets`` table (resources & rebranded products)
--------------------------------------------------

Represents deployable services, containers, VMs, or rebranded internal products
owned by engineering or homelab teams.

.. list-table::
   :header-rows: 1
   :widths: 20 12 68

   * - Column
     - Required
     - Description & Examples
   * - ``target_id``
     - Yes
     - Unique identifier (e.g. ``corp-edge-proxy``, ``homelab-nginx``).
   * - ``target_name``
     - Yes
     - Human or rebranded internal product name (e.g. ``Customer Gateway``).
   * - ``team``
     - Yes
     - Owning team (e.g. ``Edge Routing``, ``Identity Platform``, ``Homelab``).
   * - ``department``
     - No
     - Parent business unit or department for enterprise rollups.
   * - ``environment``
     - Yes
     - Deployment stage/zone (e.g. ``prod``, ``staging``, ``dev``, ``homelab``).
   * - ``components``
     - Yes
     - Semicolon- or comma-separated upstream packages and versions (e.g. ``nginx:1.25.3;openssl:3.2.1`` or ``pingfederate:11.2.0``).
   * - ``criticality``
     - No
     - Target tier: ``critical``, ``high``, ``medium``, ``low``.

``items`` table (CVEs, advisories, bug bounties, risks, incidents)
------------------------------------------------------------------

Represents canonical security findings, including first-class ``cve`` items and
optional CVE enrichment fields attached to vendor advisories or incidents.

.. list-table::
   :header-rows: 1
   :widths: 22 12 66

   * - Column
     - Required
     - Description & Examples
   * - ``item_id``
     - Yes
     - Unique ID (e.g. ``CVE-2024-7347``, ``PING-SA-2026-014``, ``BB-108``, ``RISK-024``, ``INC-009``).
   * - ``item_type``
     - Yes
     - One of ``cve``, ``advisory``, ``bug_bounty``, ``risk``, ``incident``.
   * - ``title``
     - Yes
     - Concise summary of the vulnerability or risk.
   * - ``severity``
     - Yes
     - One of ``critical``, ``high``, ``medium``, ``low``.
   * - ``affected_components``
     - No
     - Semicolon/comma-separated component names matched case-insensitively against ``targets.components``.
   * - ``affected_versions``
     - No
     - Version range expression (PEP-440/SemVer/wildcard/OR/component-scoped).
   * - ``fixed_version``
     - No
     - Upstream fixed version (displayed via the ``Fixed Ver`` column).
   * - ``raised_at``
     - Yes
     - ISO date ``YYYY-MM-DD`` when public/detected/opened.
   * - ``due_date``
     - No
     - Policy or SLA deadline (``YYYY-MM-DD``).
   * - ``owner_team``
     - No
     - Optional triage or lead team.
   * - ``cve_ids``
     - No
     - Comma/semicolon-separated CVE IDs (auto-populated if ``item_id`` matches ``CVE-YYYY-NNNN``).
   * - ``cvss_score``, ``cvss_vector``
     - No
     - Base CVSS score (``0.0``–``10.0``) and vector string.
   * - ``cwe``
     - No
     - CWE identifier(s), e.g. ``CWE-287``.
   * - ``kev``, ``epss``
     - No
     - CISA KEV boolean (``true``/``false``) and EPSS probability (``0.89`` or ``89%``).
   * - ``url``, ``tags``
     - No
     - Advisory link (URL or ``:xlink:`id```) and semicolon/comma tags.

``remediations`` table (single-row team status)
-----------------------------------------------

Teams update at most one row per ``(item_id, target_id[, component])`` key.

.. list-table::
   :header-rows: 1
   :widths: 22 12 66

   * - Column
     - Required
     - Description & Examples
   * - ``item_id``
     - Yes
     - Foreign key to ``items.item_id``.
   * - ``target_id``
     - Yes
     - Foreign key to ``targets.target_id``.
   * - ``component``
     - No
     - Specific component on the target when an item spans multiple components (e.g. ``nginx``).
   * - ``status``
     - Yes
     - Open: ``unpatched``, ``in_progress``; Closed: ``patched``, ``upgraded``, ``mitigated``, ``accepted``, ``not_applicable``.
   * - ``current_version``
     - No
     - Deployed version after remediation or latest observed version.
   * - ``remediation_type``
     - No
     - ``patch``, ``version_upgrade``, ``config_mitigation``, ``workaround``, ``risk_acceptance``.
   * - ``reported_by``
     - No
     - Engineer or team submitting the update.
   * - ``started_at``, ``resolved_at``
     - No
     - ISO dates (``YYYY-MM-DD``) for remediation start and closure (``resolved_at`` expected on closed statuses).
   * - ``planned_pi``, ``planned_sprint``, ``planned_date``
     - No
     - Forward planning slot resolved against ``doxtr-roadmap`` / ``doxtr-data-core`` period calendars or explicit date.
   * - ``ticket``, ``notes``
     - No
     - Tracking ticket (URL, ``:xlink:``, or ticket key) and concise mitigation notes.

Version-range matching & implied exposures
==========================================

When ``items.affected_components`` matches a component declared in
``targets.components`` (even when the product is internally rebranded, such as
``Customer Gateway`` running ``nginx:1.25.3``), ``doxtr-secops`` evaluates
``affected_versions`` using ``packaging`` with a natural-version fallback for
OS/vendor packages:

- **Comparators & AND**: ``>=1.20,<1.25.4`` or ``>=1.20 <1.25.4``
- **Wildcards**: ``1.25.x`` or ``1.25.*``
- **OR clauses**: ``>=5.3.0,<5.3.18 || ==5.3.18``
- **Component-scoped ranges**: ``nginx:<1.25.4;openssl:>=3.0,<3.2.2``
- **Distro/vendor versions**: ``<1:1.25.4-0`` (Debian/Ubuntu epochs), ``<11.2.1`` against ``11.2.0-p1``, ``>=2.4.50-r0,<2.4.59-r0`` (Alpine)

If an exposed ``(item, target, component)`` pair has **no** matching row in
``remediations``, ``doxtr-secops`` automatically synthesizes an **implied**
``unpatched`` open exposure so unacknowledged risk is never hidden.
