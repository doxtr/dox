Prioritization, exposure, and custom classifications
****************************************************

Why do two systems affected by the exact same CVE not deserve the same urgency?
An unauthenticated vulnerability on an **internet-facing production gateway**
processing regulated customer data can be exploited from anywhere within hours,
whereas the same software version on an **internal staging service** behind
corporate SSO carries far less immediate blast radius.

``doxtr_secops`` keeps raw finding **severity** (what the vendor or CVE says)
and raw asset **criticality** (how important the system is) separate, then
combines them with network reachability, threat intelligence, and runtime
controls into an easy-to-read **Action Priority** and numeric **Priority Score
(0–100)**.

.. contents:: On this page
   :local:
   :depth: 2

Action Priority levels (SSVC + P0–P3)
=====================================

Every exposure is assigned a plain-English **SSVC** action tier paired with a
universally familiar **P0–P3** code so engineering, SecOps, and leadership
share one clear vocabulary:

.. list-table::
   :header-rows: 1
   :widths: 20 12 28 40

   * - Priority Label
     - Score Range
     - Plain-English Meaning
     - Typical Remediation Posture & Example
   * - ``immediate (P0)``
     - ``75–100``
     - **Drop everything and patch now.** Active risk to exposed systems.
     - Emergency hotfix or out-of-band patch; e.g., critical/high KEV or RCE on an ``internet`` ``prod`` ``critical (CR0)`` gateway.
   * - ``urgent (P1)``
     - ``55–74``
     - **Prioritize in the current sprint.** High risk needing rapid action.
     - Current-sprint commitment (days, not quarters); e.g., high CVE on ``internet`` ``prod`` with auth, or critical CVE on ``intranet`` ``prod``.
   * - ``scheduled (P2)``
     - ``30–54``
     - **Plan into the upcoming cycle.** Moderate or mitigated risk.
     - Normal PI/sprint backlog; e.g., medium finding on internal service, or an internet finding temporarily dampened by a strong ACL/WAF.
   * - ``defer (P3)``
     - ``0–29``
     - **Monitor or batch with routine maintenance.** Low real-world risk.
     - Address during regular OS/library upgrades; e.g., low-severity finding in ``homelab`` or ``dev``, or a confirmed ``unreachable`` code path.

.. tip::

   Default table sorting (when ``:sort:`` is omitted) automatically brings **open**
   findings to the top ordered by **Priority Score (highest first)** and
   explicitly elevates **internet-facing** targets ahead of non-internet ones.

Multi-angle network exposure (``exposure``)
===========================================

Organizations rarely have only "external" or "internal" apps—a single API
gateway or identity broker often accepts public traffic *and* talks directly to
back-office intranet databases. ``targets.exposure`` is **mandatory** and
accepts one or more semicolon- or comma-separated network zones:

.. list-table::
   :header-rows: 1
   :widths: 16 14 70

   * - Zone
     - Aliases
     - Meaning & Risk Impact
   * - ``internet``
     - ``public``, ``external``, ``wan``, ``edge``
     - Directly reachable from the public internet (highest reachability weight; elevates target in default sort order).
   * - ``partner``
     - ``extranet``, ``b2b``, ``third_party``
     - Exposed to external business partners, SaaS webhooks, or dedicated B2B circuits.
   * - ``dmz``
     - ``perimeter``
     - Screened perimeter zone behind edge firewalls/proxies without direct corporate LAN access.
   * - ``intranet``
     - ``internal``, ``corp``, ``lan``, ``private``
     - Internal corporate network or VPC only reachable via LAN/VPN.
   * - ``isolated``
     - ``airgapped``, ``offline``
     - Segmented, offline, or air-gapped enclave with no routed external/corp access.

Dual-homed network bridges (``[BRIDGE]``)
-----------------------------------------

When a target declares **both** an external zone (``internet``, ``partner``, or
``dmz``) **and** ``intranet`` (for example ``internet;intranet``),
``doxtr_secops`` automatically marks it as a **network bridge**
(``is_network_bridge = True``), adds a ``[BRIDGE]`` badge in the ``Exposure``
column, and adds a lateral-movement bridge bonus to the priority score.

Because all zones remain preserved on the target, you can inspect the ledger
from multiple angles at once:

- ``:exposure: internet`` → includes both pure public edge nodes and ``internet;intranet`` bridges.
- ``:exposure: intranet`` → includes both pure internal apps and ``internet;intranet`` bridges.
- ``:exposure: internet,!intranet`` → isolates pure perimeter edge targets only.
- ``:bridge: true`` → isolates dual-homed pivot targets spanning external and internal networks.
- ``:internet-facing: true`` → convenience boolean filter for any internet-reachable exposure.

Component-scoped exposure (``zone:component``)
----------------------------------------------

If one host runs multiple software components with different reachability (for
example, a reverse proxy listening on the public internet forwarding to a
component only reachable from the intranet), you can scope zones per component:

.. code-block:: text

   internet:nginx;intranet:openssl

An advisory affecting ``nginx`` evaluates as ``internet``, while an advisory
affecting ``openssl`` evaluates as ``intranet``—while still recognizing that
the host bridges both networks. Unscoped tokens in the same cell apply as the
target-wide default (for example ``dmz;intranet:postgres``).

Asset and threat classification fields
======================================

Targets (``targets`` table)
---------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 12 30 36

   * - Column
     - Required
     - Default Values (Aliases)
     - How It Influences Priority
   * - ``exposure``
     - **Yes**
     - ``internet``, ``partner``, ``dmz``, ``intranet``, ``isolated`` (multi-value / ``zone:comp``)
     - Primary reachability weight + ``[BRIDGE]`` bonus + internet-facing default sort elevation.
   * - ``criticality``
     - **Yes**
     - ``critical (CR0)``, ``high (CR1)``, ``medium (CR2)``, ``low (CR3)`` (accepts ``CR0``–``CR3`` or ``critical``–``low``)
     - Business/mission tier of the system (overridable in :file:`conf.py`).
   * - ``environment``
     - **Yes**
     - ``prod``, ``staging``, ``qa``, ``dev``, ``homelab`` (overridable in :file:`conf.py`)
     - Separates live production systems from non-prod/lab environments.
   * - ``data_classification``
     - No
     - ``restricted`` (``DC0``), ``confidential`` (``DC1``), ``internal`` (``DC2``), ``public`` (``DC3``)
     - Captures breach impact when PII, PCI, secrets, or sensitive IP are at stake.
   * - ``auth_boundary``
     - No
     - ``unauthenticated``, ``customer_auth``, ``corp_sso``, ``privileged``
     - Rewards authentication barriers (unauthenticated public apps score higher than SSO-gated apps).
   * - ``compliance``
     - No
     - Semicolon-separated frameworks (e.g. ``PCI-DSS;ISO27001;NIS2``)
     - Adds regulatory scope boost and enables ``:compliance:`` filtering.

Findings (``items``) & Remediations (``remediations``)
------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 14 28 36

   * - Column / Signal
     - Table
     - Values
     - How It Influences Priority
   * - ``kev``, ``epss``, ``cvss_score``
     - ``items``
     - Existing CVE threat fields
     - Known active exploitation (CISA KEV), high EPSS probability, and CVSS severity boost priority.
   * - ``cvss_vector`` (auto)
     - ``items``
     - Existing CVSS v3/v4 vector string
     - Automatically awards extra points when network-exploitable (``AV:N``) and zero-click unauthenticated (``AV:N/PR:N/UI:N``).
   * - ``exploit_maturity``
     - ``items``
     - ``active``, ``poc``, ``unproven``, ``none``
     - Captures live exploitation or public PoCs even when no CISA KEV entry exists. (Deduplicated with ``kev`` so active KEVs aren't overly double-counted.)
   * - ``compensating_control``
     - ``remediations``
     - ``none``, ``partial`` (WAF/rate limit), ``strong`` (ACL/feature off)
     - Reduces priority while the item stays open—never hides unpatched findings as falsely "closed".
   * - ``reachability``
     - ``remediations``
     - ``verified``, ``assumed``, ``unreachable``
     - VEX-style exploitability check: ``verified`` boosts priority; ``unreachable`` significantly lowers it.

How Priority Score (0–100) is calculated
========================================

Priority Score starts at ``0``, sums the active risk factors and dampeners, and
clamps the result to ``0..100``:

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Signal Group
     - Default Point Contributions
   * - **Severity & CVSS**
     - ``critical`` +28, ``high`` +20, ``medium`` +11, ``low`` +4; plus CVSS ``>=9.0`` +3, ``>=7.0`` +2, ``>=4.0`` +1
   * - **Exposure & Bridge**
     - ``internet`` +22, ``partner`` +15, ``dmz`` +13, ``intranet`` +5, ``isolated`` +0; plus ``+6`` if dual-homed bridge
   * - **Threat Intelligence**
     - ``kev=true`` +14; ``exploit_maturity`` ``active`` +12 / ``poc`` +7 / ``unproven`` +1 (when both KEV & ``active``, uses ``max(14, 12) + 3 = 17``); EPSS ``>=70%`` +5 / ``>=30%`` +3 / ``>=10%`` +1; CVSS ``AV:N/PR:N/UI:N`` +4 (or ``AV:N`` +2)
   * - **Asset Context**
     - ``environment``: ``prod`` +12, ``staging`` +6, ``qa`` +3, ``dev`` +1, ``homelab`` +1; ``criticality``: ``CR0`` +16, ``CR1`` +11, ``CR2`` +6, ``CR3`` +2; ``data_classification``: ``restricted`` +10, ``confidential`` +6, ``internal`` +2; ``auth_boundary``: ``unauthenticated`` +6, ``customer_auth`` +3, ``privileged`` -2; ``compliance`` present +3
   * - **Operational Urgency**
     - ``active_incident`` (open ``incident``) +15; ``sla_overdue`` (open item past ``due_date``, planned PI/sprint end, or ``planned_date``) +10
   * - **Runtime Dampeners**
     - ``compensating_control``: ``partial`` -10, ``strong`` -22; ``reachability``: ``verified`` +6, ``unreachable`` -28

**Same CVE, two targets — side-by-side example:**

- **Customer Gateway** (``prod``, ``internet;intranet``, ``CR0``, ``restricted``, ``unauthenticated``, ``PCI-DSS``) with a ``high`` CVE (CVSS 7.5 ``AV:N/PR:N/UI:N``, EPSS 38%, PoC):
  ``20 + 2 + 22 + 6 (bridge) + 7 (poc) + 3 (EPSS) + 4 (AV:N/PR:N/UI:N) + 12 (prod) + 16 (CR0) + 10 (restricted) + 6 (unauth) + 3 (compliance) = 100`` → **``immediate (P0)``**.
- **Staging Billing API** (``staging``, ``intranet``, ``CR2``, ``internal``, ``corp_sso``) with the exact same CVE:
  ``20 + 2 + 5 (intranet) + 7 (poc) + 3 (EPSS) + 4 (AV:N/PR:N/UI:N) + 6 (staging) + 6 (CR2) + 2 (internal) = 55`` → **``urgent (P1)``** (or **``scheduled (P2)``** without PoC).

Customizing organization mappings in ``conf.py``
================================================

Many organizations already use their own tier names—such as ``C0``–``C3`` or
``RL0``–``RL3`` for asset criticality, ``PRD``/``ACC``/``TST``/``DEV`` for
environments, or ``L4``–``L1`` for data classification. Instead of editing
every spreadsheet, override the mapping tables in :file:`conf.py`:

.. code-block:: python

   # 1. String shorthand: overrides display label and auto-extracts aliases
   #    (e.g. "critical (RL0)" accepts "critical", "RL0", and "critical (RL0)")
   doxtr_secops_criticality_map = {
       "critical": "critical (RL0)",
       "high": "high (RL1)",
       "medium": "medium (RL2)",
       "low": "low (RL3)",
   }

   # 2. Structured dict form: customize aliases, scoring weights, or add new tiers (e.g. "dr")
   doxtr_secops_environment_map = {
       "prod": {"label": "PRD", "aliases": ["PRD", "production", "live"], "weight": 14},
       "staging": {"label": "ACC", "aliases": ["ACC", "acceptance", "staging"], "weight": 7},
       "dr": {"label": "DR", "aliases": ["DR", "disaster_recovery"], "rank": 4, "weight": 9},
   }

   doxtr_secops_data_classification_map = {
       "restricted": "L4-Restricted (DC0)",
       "confidential": "L3-Confidential (DC1)",
       "internal": "L2-Internal (DC2)",
       "public": "L1-Public (DC3)",
   }

   # 3. Optional priority labels and score thresholds
   doxtr_secops_priority_map = {
       "immediate": {"label": "Act Now (P0)", "min_score": 78},
       "urgent": {"label": "Next Sprint (P1)", "min_score": 55},
   }

   # 4. Optional fine-tuning of scoring weights (deep-merged onto defaults)
   doxtr_secops_priority_weights = {
       "exposure": {"internet": 26, "partner": 16},
       "network_bridge": 8,
   }

Live prioritization views
=========================

Priority scorecard grouped by ``priority``:

.. code-block:: rst

   .. secops-summary:: Exposure Posture by Action Priority
      :group-by: priority
      :today: 2026-10-20

.. secops-summary:: Exposure Posture by Action Priority
   :group-by: priority
   :today: 2026-10-20

Internet-facing & dual-homed bridge triage queue (default sort elevates internet-facing and highest priority score first):

.. code-block:: rst

   .. secops-table:: Internet-Facing Exposure Queue
      :exposure: internet
      :columns: Item,Priority,Score,Priority Drivers,Target,Exposure,Criticality,Env,Status
      :today: 2026-10-20

.. secops-table:: Internet-Facing Exposure Queue
   :exposure: internet
   :columns: Item,Priority,Score,Priority Drivers,Target,Exposure,Criticality,Env,Status
   :today: 2026-10-20

Isolating dual-homed bridge assets (``:bridge: true``):

.. code-block:: rst

   .. secops-table:: Dual-Homed Network Bridges
      :bridge: true
      :columns: Item,Priority,Score,Target,Exposure,Data Class,Auth,Compliance,Status
      :today: 2026-10-20

.. secops-table:: Dual-Homed Network Bridges
   :bridge: true
   :columns: Item,Priority,Score,Target,Exposure,Data Class,Auth,Compliance,Status
   :today: 2026-10-20
