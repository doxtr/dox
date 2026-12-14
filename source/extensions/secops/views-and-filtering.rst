Views, filtering, grouping, and sorting
****************************************

All directives (``.. secops-active-findings::``, ``.. secops-view::``,
``.. secops-table::``, ``.. secops-matrix::``, ``.. secops-summary::``,
``.. secops-timeline::``, ``.. secops-top-actions::``,
``.. secops-app-health::``, and ``.. secops-filter-bar::``) share the same
SAFe filtering, grouping, and sorting pipeline.

Open critical & high triage queue
=================================

By default (when ``:sort:`` is omitted), tables sort **open** exposures ahead of
closed ones, ranked by **Priority Score** and elevating **internet-facing**
targets first. You can also filter by ``:state: open``, ``:priority:``,
``:exposure:``, ``:internet-facing:``, ``:bridge:``, ``:criticality:``, or
``:severity:`` to tailor triage queues:

.. code-block:: rst

   .. secops-view:: Urgent Open Triage Queue
      :view: table
      :state: open
      :priority: P0,P1
      :columns: Item,Priority,Score,Severity,Target,Exposure,Criticality,Team,Status,Planned / Due,Ticket
      :today: 2026-10-20

.. secops-view:: Urgent Open Triage Queue
   :view: table
   :state: open
   :priority: P0,P1
   :columns: Item,Priority,Score,Severity,Target,Exposure,Criticality,Team,Status,Planned / Due,Ticket
   :today: 2026-10-20

CVE & CISA KEV spotlight
========================

Combine ``:type: cve,advisory``, ``:kev: true``, and CVE metadata columns
(``CVEs``, ``CVSS``, ``EPSS``, ``KEV``, ``Fixed Ver``) to isolate actively
exploited vulnerabilities:

.. code-block:: rst

   .. secops-table:: Known Exploited Vulnerabilities (KEV)
      :type: cve,advisory
      :kev: true
      :columns: Item,CVEs,CVSS,EPSS,Target,Team,Status,Fixed Ver,TTF (d)
      :sort: -epss
      :today: 2026-10-20

.. secops-table:: Known Exploited Vulnerabilities (KEV)
   :type: cve,advisory
   :kev: true
   :columns: Item,CVEs,CVSS,EPSS,Target,Team,Status,Fixed Ver,TTF (d)
   :sort: -epss
   :today: 2026-10-20

SAFe rollups, Top-N triage & negated filters
============================================

Every string filter accepts comma-separated values and ``!`` negation. Use
``:team: !Homelab`` or ``:env: prod,staging`` with ``:group-by: art`` (or
``:group-by: value-stream``) to produce clean enterprise ART/Value Stream views
while keeping personal/homelab assets separate:

.. code-block:: rst

   .. secops-table:: Enterprise Findings by ART
      :team: !Homelab
      :group-by: art
      :columns: Item,Severity,Target,Team,Env,State,Status,TTF (d),Planned / Due
      :today: 2026-10-20

.. secops-table:: Enterprise Findings by ART
   :team: !Homelab
   :group-by: art
   :columns: Item,Severity,Target,Team,Env,State,Status,TTF (d),Planned / Due
   :today: 2026-10-20

Executive views & offline SAFe pill filtering
---------------------------------------------

Combine ``.. secops-filter-bar::``, ``.. secops-active-findings::``,
``.. secops-app-health::``, and ``.. secops-top-actions::`` for a 100%
offline, ``file://``-compatible VS/ART triage portal:

.. code-block:: rst

   .. secops-filter-bar:: Filter by SAFe Hierarchy & Category
      :facets: vs,art,team,target,category,kev,priority,severity,status,state,pi
      :scope: enterprise

   .. secops-active-findings:: Ongoing Security Work (Type + KEV)
      :team: !Homelab
      :group-by: type-kev
      :type: cve,secadv,risk
      :scope: enterprise
      :today: 2026-10-20

   .. secops-app-health:: Application Health Summary
      :team: !Homelab
      :scope: enterprise
      :today: 2026-10-20

   .. secops-top-actions:: What Each Team Must Do First
      :team: !Homelab
      :top-n: 2
      :scope: enterprise
      :today: 2026-10-20

.. secops-filter-bar:: Filter by SAFe Hierarchy & Category
   :facets: vs,art,team,target,category,kev,priority,severity,status,state,pi
   :scope: enterprise

Active Findings Dashboard (``Type + KEV`` grouping)
---------------------------------------------------

``.. secops-active-findings::`` aggregates exposures per finding (CVE,
Security Advisory / ``secadv``, Risk, Bug Bounty, Incident) so teams and
leadership immediately see what is still being worked on, grouped by
``type-kev`` (e.g. ``CVE (KEV)`` before non-KEV ``CVE``) with closed-target
progress bars, active work status, and client-side regrouping pills:

.. secops-active-findings:: Ongoing Security Work (Type + KEV)
   :team: !Homelab
   :group-by: type-kev
   :scope: enterprise
   :today: 2026-10-20

.. secops-app-health:: Application Health Summary
   :team: !Homelab
   :scope: enterprise
   :today: 2026-10-20

.. secops-top-actions:: What Each Team Must Do First
   :team: !Homelab
   :top-n: 2
   :scope: enterprise
   :today: 2026-10-20

Auditing overdue & implied exposures
====================================

Use ``:overdue: true`` or ``:implied: only`` to build automated audit gates for
SLAs and unacknowledged targets:

.. code-block:: rst

   .. secops-table:: Overdue & Unacknowledged Exposures
      :overdue: true
      :columns: Item,Severity,Target,Team,Status,Age (d),Planned / Due
      :today: 2026-10-20

.. secops-table:: Overdue & Unacknowledged Exposures
   :overdue: true
   :columns: Item,Severity,Target,Team,Status,Age (d),Planned / Due
   :today: 2026-10-20

Restricted AST ``:query:`` filtering
====================================

When option filters are not expressive enough, ``:query:`` evaluates a safe,
sandboxed boolean Python expression via ``doxtr-data-core`` (supporting
``priority``, ``priority_score``, ``is_internet_facing``, ``is_network_bridge``,
``exposure``, ``max_exposure``, ``criticality``, ``criticality_label``,
``data_classification``, ``auth_boundary``, ``compliance``, ``exploit_maturity``,
``compensating_control``, ``reachability``, ``cvss_score``, ``epss``, ``kev``,
``is_overdue``, ``is_implied``, ``time_to_fix_days``, ``active_days``,
``open_age_days``, ``match(pattern, text)``, and any custom functions in
``doxtr_secops_query_functions``):

.. code-block:: rst

   .. secops-table:: High-CVSS Findings (>= 7.5)
      :query: cvss_score != None and cvss_score >= 7.5
      :columns: Item,Severity,CVSS,Target,State,Status,TTF (d),Active (d)
      :sort: -cvss
      :today: 2026-10-20

.. secops-table:: High-CVSS Findings (>= 7.5)
   :query: cvss_score != None and cvss_score >= 7.5
   :columns: Item,Severity,CVSS,Target,State,Status,TTF (d),Active (d)
   :sort: -cvss
   :today: 2026-10-20

Summary scorecards across dimensions
====================================

``.. secops-summary::`` renders KPI cards (Total, Open with Internet-Facing and
Overdue counts, Closed, Mean/Median Time-to-Fix), vector stacked Open/Closed &
Time-to-Fix charts in HTML/EPUB/PDF, the summary breakdown table, and Storage
XHTML tables in Confluence. Group by ``team``, ``art``, ``value-stream``,
``priority``, ``exposure``, ``internet-facing``, ``criticality``, ``env``,
``type``, ``severity``, or ``pi``:

.. code-block:: rst

   .. secops-summary:: Posture by Environment
      :group-by: env
      :today: 2026-10-20

.. secops-summary:: Posture by Environment
   :group-by: env
   :today: 2026-10-20
