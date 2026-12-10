Data model, CVE metadata, and input formats
*********************************************

``doxtr_secops`` joins three normalized tables—**targets**, **items**, and
**remediations**—across CSV/TSV directories, Excel workbooks, and OpenDocument
spreadsheets.

Spreadsheet backends
====================

Choose whichever backend matches your workflow:

1. **CSV / TSV directory**: A folder containing ``targets.csv``, ``items.csv``,
   and ``remediations.csv`` (or ``.tsv``, matched case-insensitively), or a
   Hub-and-Spoke repo with ``catalog/assets.yaml`` and sharded
   ``remediations/<art>/team-<slug>.csv`` files. Great for GitOps pull requests.
2. **YAML asset catalog (``catalog/assets.yaml``)**: Hierarchical SAFe
   (``value_streams -> arts -> teams -> targets``) or flat ``targets: [...]``
   YAML catalog paired with ``items.csv`` and sharded remediation CSVs.
3. **Excel workbook (``.xlsx`` / ``.xlsm``)**: A single workbook with
   worksheets named ``targets``, ``items``, and ``remediations``
   (case-insensitive). Native Excel date cells are preserved automatically.
4. **OpenDocument workbook (``.ods`` / ``.fods``)**: A LibreOffice/Calc
   workbook with ``targets``, ``items``, and ``remediations`` tabs.
5. **Mixed or sharded files**: Pass explicit ``:targets:``, ``:items:``, and
   ``:remediations:`` options—``:remediations:`` accepts directories, comma-separated
   paths, or recursive glob patterns (e.g. ``data/remediations/**/*.csv``) so
   individual teams maintain separate status sheets that merge cleanly at build time.

.. _secops-starter-templates:

Downloadable starter templates
------------------------------

Download a pre-configured, self-documenting starter template to begin tracking
findings immediately without building spreadsheets from scratch:

.. list-table::
   :header-rows: 1
   :widths: 18 32 50

   * - Format
     - Download
     - What's Included
   * - **Excel** (``.xlsx``)
     - :download:`secops-template.xlsx <templates/secops-template.xlsx>`
     - ``README`` schema tab, color-coded headers (purple = required, slate = optional), header hover notes, ``targets`` / ``items`` / ``remediations`` / ``pi_sprints`` sheets, and Excel cell dropdowns + dynamic cross-sheet foreign-key dropdowns (rows 2–500). Macro-enabled ``.xlsm`` workbooks use the identical sheet layout.
   * - **OpenDocument** (``.ods``)
     - :download:`secops-template.ods <templates/secops-template.ods>`
     - LibreOffice / Collabora Calc workbook with ``README`` tab, header notes (``<office:annotation>``), native ISO date cells, and Calc in-cell dropdown validations (static enums + cross-sheet foreign-key ranges).
   * - **Flat OpenDocument** (``.fods``)
     - :download:`secops-template.fods <templates/secops-template.fods>`
     - Git-diffable single-file XML Calc workbook with the exact same ``README`` guide, header notes, and Calc dropdown validations as ``secops-template.ods``.
   * - **CSV bundle** (``.csv``)
     - :download:`secops-template-csv.zip <templates/secops-template-csv.zip>`
       (:download:`README.md <templates/csv/README.md>`,
       :download:`targets.csv <templates/csv/targets.csv>`,
       :download:`items.csv <templates/csv/items.csv>`,
       :download:`remediations.csv <templates/csv/remediations.csv>`,
       :download:`pi_sprints.csv <templates/csv/pi_sprints.csv>`)
     - RFC-4180 UTF-8 CSV directory ready for ``doxtr_secops_source`` and GitOps pull-request workflows, accompanied by a full column-by-column ``README.md``.
   * - **TSV bundle** (``.tsv``)
     - :download:`secops-template-tsv.zip <templates/secops-template-tsv.zip>`
       (:download:`README.md <templates/tsv/README.md>`,
       :download:`targets.tsv <templates/tsv/targets.tsv>`,
       :download:`items.tsv <templates/tsv/items.tsv>`,
       :download:`remediations.tsv <templates/tsv/remediations.tsv>`,
       :download:`pi_sprints.tsv <templates/tsv/pi_sprints.tsv>`)
     - Tab-delimited tables paired with ``README.md``; auto-detected identically to CSV directories by ``load_secops_tables()``.

Every template ships with an identical minimal sample dataset (3 targets,
3 findings, 4 remediation rows, and 5 PI/Sprint windows) that validates
with **zero warnings** under ``doxtr_secops_strict = True`` (when
``doxtr_secops_today = "2026-10-20"``). When adapting one of the spreadsheet
workbooks, wire both ``doxtr_secops_source`` and the ``pi_sprints`` sheet in
:file:`conf.py`:

.. code-block:: python

   extensions = ["doxtr_roadmap", "doxtr_secops"]

   doxtr_secops_source = "secops/secops-template.xlsx"  # or .ods / .fods / unzipped csv/tsv dir
   doxtr_secops_period_calendars = {
       "secops-pi": {"file": "secops/secops-template.xlsx", "sheet": "pi_sprints", "section": "PI"},
       "secops-sprint": {"file": "secops/secops-template.xlsx", "sheet": "pi_sprints", "section": "Sprint"},
   }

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
   :columns: Item,Priority,Severity,Target,Exposure,Component,State,Status,Planned / Due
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
   * - ``value_stream``
     - No
     - Optional SAFe Value Stream for portfolio rollups (``:value-stream:`` / ``:vs:``).
   * - ``art``
     - No
     - Optional SAFe Agile Release Train for ART-level rollups (``:art:``).
   * - ``environment``
     - Yes
     - Deployment lifecycle stage (``prod``, ``staging``, ``qa``, ``dev``, ``homelab``; customizable via ``doxtr_secops_environment_map``).
   * - ``exposure``
     - Yes
     - Multi-angle network reachability zones (``internet``, ``partner``, ``dmz``, ``intranet``, ``isolated``), semicolon/comma-separated (e.g. ``internet;intranet`` for bridges or ``internet:nginx;intranet:openssl`` for component-scoped zones).
   * - ``components``
     - Yes
     - Semicolon- or comma-separated upstream packages and versions (e.g. ``nginx:1.25.3;openssl:3.2.1`` or ``pingfederate:11.2.0``).
   * - ``criticality``
     - Yes
     - Mandatory business criticality tier: defaults to ``critical (CR0)``, ``high (CR1)``, ``medium (CR2)``, ``low (CR3)`` (also accepts ``CR0``–``CR3`` or ``critical``–``low``; customizable via ``doxtr_secops_criticality_map``).
   * - ``data_classification``
     - No
     - Data sensitivity tier: ``restricted`` (``DC0``), ``confidential`` (``DC1``), ``internal`` (``DC2``), ``public`` (``DC3``); customizable via ``doxtr_secops_data_classification_map``.
   * - ``auth_boundary``
     - No
     - Authentication barrier: ``unauthenticated``, ``customer_auth``, ``corp_sso``, ``privileged``.
   * - ``compliance``
     - No
     - Semicolon- or comma-separated regulatory frameworks (e.g. ``PCI-DSS;ISO27001;NIS2``).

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
   * - ``exploit_maturity``
     - No
     - Optional exploit status (``active``, ``poc``, ``unproven``, ``none``) for findings not yet in CISA KEV.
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
   * - ``compensating_control``
     - No
     - Temporary risk dampening while open: ``none``, ``partial`` (WAF/rate limit), ``strong`` (ACL/feature disabled).
   * - ``reachability``
     - No
     - VEX-style exploitability check: ``verified``, ``assumed``, ``unreachable``.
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
