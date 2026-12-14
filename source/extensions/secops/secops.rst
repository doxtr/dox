******
SecOps
******

``doxtr_secops`` tracks security findings—**CVEs**, **Security Advisories**,
**Bug Bounty** reports, **Risks**, and **Security Incidents**—against concrete
deployable targets, rebranded internal products, and owning teams inside Sphinx
documentation.

It answers four core operational questions from CSV directories, Excel
(``.xlsx`` / ``.xlsm``), or OpenDocument (``.ods`` / ``.fods``) spreadsheets:

1. **Exposure**: Which team owns which resources (including rebranded internal
   products) running a vulnerable upstream component and version constraint?
2. **History & Speed**: When did the finding become public or get raised, when
   was it remediated, and what was the Time-to-Fix (``resolved_at - raised_at``)
   and active remediation duration (``resolved_at - started_at``)?
3. **Current State**: For each ``(item, target)`` pair, is it currently **open**
   or **closed**—automatically synthesizing **implied** ``unpatched`` entries
   whenever an exposed target lacks a remediation row?
4. **Forward Commitment**: For still-open findings, in which ``doxtr-roadmap``
   Program Increment (PI), sprint, or explicit date has the team planned the
   fix, and has anything slipped past SLA or sprint end?

.. tip::

   New to ``doxtr_secops``? Download a documented starter workbook or CSV/TSV
   bundle with built-in Excel/Calc dropdowns in :ref:`secops-starter-templates`.

When to use each directive
==========================

.. list-table::
   :header-rows: 1
   :widths: 24 28 48

   * - Directive / Role
     - Primary Use Case
     - When to Choose It
   * - ``.. secops-active-findings::``
     - Finding-centric active work dashboard grouped by ``Type + KEV`` (or ``status``, ``priority``, ``severity``, ``pi``)
     - Seeing which CVEs, Security Advisories (``secadv``), Risks, Bug Bounties, and Incidents teams are still working on, with live progress bars and client-side regrouping.
   * - ``.. secops-filter-bar::``
     - Offline cascading SAFe pill filter bar (``file://``-safe)
     - Top of VS, ART, or Team portal pages so leadership can slice Value Stream → ART → Team → Target → Category → KEV → Priority → Severity → Work Status → State → PI in one click.
   * - ``.. secops-app-health::``
     - Side-by-side Application Health Summary Strip
     - Comparing all targets/applications owned by a team or ART (Max Score, Active Incidents, SLA Breaches, P0/P1 counts) across HTML, PDF, EPUB, and Confluence.
   * - ``.. secops-top-actions::``
     - "What Each Team Must Do First" roll-up matrix
     - Executive bottleneck table restricted to the Top 1–N highest-scoring open items per team ordered worst-first.
   * - ``.. secops-summary::``
     - Executive KPIs + Open/Closed & Time-to-Fix charts
     - Top of a security posture page, team scorecard, or quarterly review to show open/closed ratios, overdue counts, KEV backlog, and mean/median TTF.
   * - ``.. secops-view::``
     - Unified configurable view (``:view: table | matrix | summary | timeline | top-actions | app-health | active-findings``)
     - Single canonical directive when switching rendering modes dynamically or scripting documentation templates.
   * - ``.. secops-table::``
     - Detailed finding-by-target audit table
     - Triage queues, KEV watchlists, team backlogs, and post-mortem ledgers where every row needs clickable CVE/ticket links and sortable columns.
   * - ``.. secops-matrix::``
     - Compact **Items × Targets** coverage grid
     - Cross-cutting impact reviews comparing how every service or rebranded product stands across multiple CVEs, advisories, or risks.
   * - ``.. secops-timeline::``
     - PI/sprint roadmap (``doxtr-roadmap`` PlantUML or native SVG)
     - Sprint planning, leadership alignment, and SLA slip tracking showing raised dates, active work windows, due dates, and planned PI/sprint slots.
   * - ``:secops:``
     - Live inline metrics & item/CVE status pills
     - Embedding live counts (``metric:open_count``, ``metric:ttf_avg_days``) or linked CVE summaries directly inside prose and status updates.

Live posture preview
====================

Inline prose metrics stay automatically synchronized with the underlying
spreadsheet: currently tracking :secops:`metric:total` exposures
(:secops:`metric:open_count` open, :secops:`metric:closed_count` closed,
:secops:`metric:overdue_count` overdue, mean TTF :secops:`metric:ttf_avg_days`
days), including :secops:`CVE-2024-7347` and :secops:`PING-SA-2026-014`.

.. secops-summary:: Organization & Homelab Security Posture
   :group-by: team
   :today: 2026-10-20

.. toctree::
   :maxdepth: 2
   :hidden:

   getting-started
   hub-and-spoke-workflow
   data-model-and-inputs
   prioritization-and-classifications
   views-and-filtering
   roadmap-and-validation
   reference
