Getting started with SecOps
***************************

Installation
============

Install the core Sphinx extension (includes CSV/TSV, YAML asset catalogs,
Excel ``.xlsx``/``.xlsm``, OpenDocument ``.ods``/``.fods``, and PEP-440/SemVer
version range matching):

.. code-block:: bash

   pip install doxtr-secops

To add the standalone ``doxtr-secops`` CLI, interactive Textual TUI, and
``doxtr-roadmap`` PlantUML timeline support, install the extras (or ``[all]``):

.. code-block:: bash

   pip install "doxtr-secops[cli,tui,roadmap]"   # or pip install "doxtr-secops[all]"

Starter templates (download & go)
=================================

Grab a ready-to-use, self-documenting starter workbook or CSV/TSV bundle right
away (complete with an in-file ``README`` guide, header notes, Excel/Calc
dropdown menus, sample ``pi_sprints`` calendar, and strict-mode-clean starter
rows):

- **Excel** (``.xlsx`` / ``.xlsm`` schema): :download:`secops-template.xlsx <templates/secops-template.xlsx>`
- **OpenDocument** (``.ods``): :download:`secops-template.ods <templates/secops-template.ods>`
- **Flat OpenDocument XML** (``.fods``): :download:`secops-template.fods <templates/secops-template.fods>`
- **CSV directory bundle**: :download:`secops-template-csv.zip <templates/secops-template-csv.zip>`
- **TSV directory bundle**: :download:`secops-template-tsv.zip <templates/secops-template-tsv.zip>`

See :ref:`secops-starter-templates` for individual CSV/TSV file downloads,
dropdown coverage details, and workbook configuration.

Configuration in :file:`conf.py`
================================

Enable ``doxtr_secops`` in :file:`conf.py`. Add ``doxtr_roadmap`` and
``sphinxcontrib.plantuml`` when using PlantUML timelines, and ``doxtr_xlink`` if
resolving CVE advisories or Jira/GitHub tickets through ``.xlink`` files:

.. code-block:: python

   extensions = [
       "doxtr_theme_aubergine",
       "doxtr_xlink",
       "doxtr_roadmap",
       "doxtr_secops",
   ]

   # Optional shared project config (secops.toml) instead of duplicating paths:
   # doxtr_secops_config = "../secops.toml"

   # Default spreadsheet backend (directory of CSVs or path to .xlsx / .ods workbook)
   doxtr_secops_source = "extensions/secops/files/homelab_enterprise_csv"

   # Deterministic snapshot date for overdue / open-age calculations (omit for today)
   doxtr_secops_today = "2026-10-20"

   # Optional offline link templates (used when no explicit URL or :xlink: matches)
   doxtr_secops_cve_url_template = "https://nvd.nist.gov/vuln/detail/{cve}"
   doxtr_secops_ticket_url_template = "https://tracker.example.org/browse/{ticket}"

   # PI / Sprint calendar shared with doxtr-roadmap / doxtr-data-core
   doxtr_secops_period_calendars = {
       "secops-pi": {"file": "extensions/secops/files/pi_sprints.csv", "section": "PI"},
       "secops-sprint": {"file": "extensions/secops/files/pi_sprints.csv", "section": "Sprint"},
   }

   # Build-time validation guardrails
   doxtr_secops_grace_days = 14
   doxtr_secops_strict = False  # Set True in CI to fail builds on validation warnings

Minimal directive usage
=======================

Once ``doxtr_secops_source`` is set in :file:`conf.py`, every directive can be
invoked without repeating file paths. Override ``:source:`` (or individual
``:targets:``, ``:items:``, ``:remediations:`` options) whenever a section
documents a separate environment or team ledger:

.. code-block:: rst

   .. secops-view:: Production Backlog
      :view: table
      :env: prod
      :state: open

.. secops-view:: Production Backlog
   :view: table
   :env: prod
   :state: open
   :today: 2026-10-20

Using the ``:secops:`` inline role
==================================

Use ``:secops:`` directly inside sentences, callouts, and executive summaries
instead of hardcoding counts that drift out of date:

- **Aggregate counts & ratios**: ``:secops:`metric:total```,
  ``:secops:`metric:open_count```, ``:secops:`metric:closed_count```,
  ``:secops:`metric:closed_ratio```, ``:secops:`metric:overdue_count```,
  ``:secops:`metric:implied_count```, ``:secops:`metric:unplanned_count```,
  ``:secops:`metric:kev_open_count```.
- **Duration metrics**: ``:secops:`metric:ttf_avg_days```,
  ``:secops:`metric:ttf_median_days```, ``:secops:`metric:active_ttf_avg_days```,
  ``:secops:`metric:open_age_max_days```.
- **Scoped metrics**: pass ``key=value`` filters in parentheses, e.g.
  ``:secops:`metric:open_count(team=Homelab)``` → :secops:`metric:open_count(team=Homelab)`
  or ``:secops:`metric:closed_ratio(env=prod)``` → :secops:`metric:closed_ratio(env=prod)`.
- **Item & CVE status pills**: ``:secops:`CVE-2024-7347``` renders a clickable
  link (via ``doxtr-xlink`` if registered, otherwise ``doxtr_secops_cve_url_template``)
  together with its severity and open/closed target counts:
  :secops:`CVE-2024-7347`. Any standalone CVE ID such as
  ``:secops:`CVE-2025-55182``` also auto-links offline even if it is not in your
  active dataset: :secops:`CVE-2025-55182`.
