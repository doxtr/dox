Hub-and-Spoke container workflow
**********************************

``doxtr-secops`` supports an air-gapped **Hub-and-Spoke Container Model** so
non-coding product teams never have to touch Git or containers, while Security
Champions, ART Security Architects (ART SAs), and Value Stream Leads collaborate
through clean Git diffs and offline HTML/PDF briefings.

Role-based SAFe topology
========================

.. list-table::
   :header-rows: 1
   :widths: 22 14 24 40

   * - SAFe Role
     - Git & Container?
     - Primary Tool
     - Workflow Responsibility
   * - **Team Members / PO**
     - No
     - Excel / LibreOffice (``.xlsx``)
     - Edit the **4 green columns** (``status``, ``planned_pi_sprint``, ``ticket``, ``notes``) and optionally expand collapsible triage columns or add rows in ``New Findings``.
   * - **Team Security Champion**
     - Optional
     - Container TUI (``doxtr-secops tui``) or ``.xlsx``
     - Triage across multiple apps in the interactive Textual TUI or drop returned ``team-<name>.xlsx`` workbooks into ``inbox/`` and commit.
   * - **ART Security Architect (ART SA)**
     - Yes
     - Container CLI + TUI + Sphinx
     - Export scoped ``.xlsx`` templates (``export-xlsx``), run ``ingest`` on returned workbooks, and review ART-level priorities.
   * - **VS Lead / VS SA**
     - Yes
     - Local Container Sphinx Build
     - Pull latest commits, build self-contained offline HTML (``file://``-ready) and PDF briefings, and distribute.

Repository layout & ``secops.toml``
===================================

A single bind-mounted folder (``docker run --rm -it -v "$(pwd):/workspace" ...``)
acts as the integration bus:

.. code-block:: text

   secops-repo/
   ├── secops.toml                       # Shared paths, PI/sprint calendars & taxonomies
   ├── catalog/
   │   ├── assets.yaml                   # SAFe Value Stream -> ART -> Team -> Target catalog
   │   └── cve-cache.json                # Optional offline CVE metadata cache
   ├── data/
   │   ├── items.csv                     # Canonical CVEs, advisories, incidents, risks
   │   ├── pi_sprints.csv                # Shared doxtr-roadmap PI & Sprint calendar
   │   └── remediations/<art>/team-*.csv # Sharded Git-diffable team CSV records
   ├── inbox/                            # Untracked drop-zone for incoming .xlsx files
   ├── outbox/                           # Generated scoped team .xlsx files
   └── docs/                             # Sphinx source (conf.py, index.rst)

Scaffold a complete repository (including an optional 3-command ``Makefile``)
with:

.. code-block:: bash

   doxtr-secops init ./secops-repo --with-makefile

``secops.toml`` configuration
-----------------------------

.. code-block:: toml

   [paths]
   targets = "catalog/assets.yaml"
   items = "data/items.csv"
   remediations = "data/remediations"
   remediations_dir = "data/remediations"
   inbox = "inbox"
   outbox = "outbox"
   cve_cache = "catalog/cve-cache.json"

   [settings]
   id_prefix = "SEC"
   grace_days = 14
   strict = false

   [calendars]
   pi = { file = "data/pi_sprints.csv", section = "PI" }
   sprint = { file = "data/pi_sprints.csv", section = "Sprint" }

.. note::

   Shared ``doxtr-roadmap`` CSV calendars using display ``section`` labels
   (such as ``PI Rhythm`` or ``PI Sprints``) are classified automatically from
   the ``[calendars]`` key, ``section`` name, optional ``kind = "pi" | "sprint"``
   (or ``role``), or CSV ``row_group`` column.

Scoped ``.xlsx`` round-trip
===========================

1. Export scoped workbooks (Container → Host → Teams)
-----------------------------------------------------

.. code-block:: bash

   doxtr-secops export-xlsx --art Payments-ART --out ./outbox

Each ``team-<name>.xlsx`` workbook contains:

- **``Action Queue`` tab**:

  - **Application Health Summary** banner comparing all apps owned by the team.
  - **Locked read-only context columns** (``item_id``, ``target_id``, ``target_name``, ``component``, ``type``, ``title``, ``severity``, live ``priority`` formula, live ``score`` formula, ``due_date``, ``flags``).
  - **4 core green editable columns**: ``status``, ``planned_pi_sprint``, ``ticket``, ``notes``.
  - **Collapsible optional triage columns** (grouped with ``[+]``): ``compensating_control``, ``reachability``, ``current_version``, ``planned_date``, ``remediation_type``, ``resolved_at``.
  - Soft sheet protection keeps AutoFilter, sorting, and column-group expand/collapse enabled while protecting read-only cells.

- **``New Findings`` tab**:

  - Team-scoped ``target_id`` dropdown, ``item_type``, ``title``, offline 3×3 **Impact × Exploitability** selector (auto-computing ``severity`` & ``exploit_maturity``), and optional ``item_id`` (leave blank for deterministic ``SEC-<team>-NNN``, or supply ``CVE-YYYY-NNNN`` for offline cache enrichment).
- **Hidden ``_lists`` & ``_meta`` tabs**: Dropdown catalogs and baseline fingerprints for tamper/conflict detection.

2. One-command container ingest (``inbox/`` → sharded CSVs)
------------------------------------------------------------

.. code-block:: bash

   doxtr-secops ingest ./inbox --dry-run
   doxtr-secops ingest ./inbox --archive ./inbox/processed

``ingest`` protects canonical Git history by:

- Rejecting tampered read-only columns or unknown/cross-team ``target_id`` rows with exact file/sheet/row diagnostics.
- Skipping untouched rows (including untouched implied exposures) so Pull Requests only show genuine team updates.
- Auto-stamping ``started_at`` on transition to ``in_progress`` and ``resolved_at`` on closed statuses.
- Detecting stale-workbook conflicts if Git changed after export (blocking silent overwrites unless ``--force`` is passed).

Interactive terminal UI (``doxtr-secops tui``)
==============================================

For Champions and Security Architects working inside the container:

.. code-block:: bash

   docker run --rm -it -v "$(pwd):/workspace" -w /workspace doxtr/reactor:latest \
     doxtr-secops tui --team Checkout

Keybindings inside the Textual TUI:

- ``e`` / ``Enter``: Open the quick-triage modal with live Priority Score recalculation.
- ``n``: Log a new finding offline using the 3×3 Impact × Exploitability selector and deterministic IDs.
- ``x``: Export scoped ``.xlsx`` workbooks straight to ``outbox/``.
- ``o``: Toggle Open-only vs. All findings.
- ``r``: Reload from disk.
- ``q``: Quit.

3-command day-in-the-life ``Makefile``
======================================

When initialized with ``--with-makefile``, teams and SAs operate with three
commands:

- ``make secops-export ART=Payments-ART`` → generates scoped ``.xlsx`` files in ``outbox/``.
- ``make secops-ingest`` (or ``make secops-tui``) → validates & merges returned ``inbox/*.xlsx`` files into Git-diffable sharded CSVs.
- ``make secops-build`` → compiles 100% self-contained offline HTML (``file://`` cascading SAFe pill filters) and PDF reports.
- ``doxtr-secops status --group-by type-kev`` → prints terminal **Application Health**, **What Each Team Must Do First**, and **Active Security Findings** (``Type + KEV``) tables.
