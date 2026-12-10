# doxtr-secops TSV Starter Bundle

This directory contains ready-to-use tab-separated (`\t`) starter tables for `doxtr-secops`.
All sample rows pass `doxtr_secops_strict = True` with zero warnings when `doxtr_secops_today = "2026-10-20"`.

## Files in This Bundle

| File | Required | What Goes Here & Primary Key |
|---|---|---|
| `targets.tsv` | Required | Resources, servers, containers, VMs, or rebranded internal products running software components. Primary key: target_id. |
| `items.tsv` | Required | Security findings (CVEs, vendor advisories, bug bounties, risks, incidents). Primary key: item_id. |
| `remediations.tsv` | Recommended (1 row per exposure) | Single-row team remediation tracker keyed by (item_id, target_id[, component]). Exposed targets without a row become implied unpatched items. |
| `pi_sprints.tsv` | Optional (doxtr-roadmap calendar) | Program Increment (PI) and Sprint date windows referenced by remediations.planned_pi and planned_sprint. |

## Quick Start in Sphinx (`conf.py`)

```python
extensions = ["doxtr_roadmap", "doxtr_secops"]

doxtr_secops_source = "secops-template-tsv"
doxtr_secops_today = "2026-10-20"  # omit in live CI to use build date
doxtr_secops_period_calendars = {
    "secops-pi": {"file": "secops-template-tsv/pi_sprints.tsv", "section": "PI"},
    "secops-sprint": {"file": "secops-template-tsv/pi_sprints.tsv", "section": "Sprint"},
}
```

And render a view in any `.rst` page:

```rst
.. secops-view:: Security Posture
   :source: secops-template-tsv
   :view: table
   :group-by: team
```

## TSV Notes

- Fields are delimited by literal Tab characters (`\t`). Avoid raw tabs inside cell values.
- `load_secops_tables()` detects `.tsv` automatically inside a directory (`targets.tsv`, `items.tsv`, `remediations.tsv`).

## `targets.tsv` Columns (Required)

Resources, servers, containers, VMs, or rebranded internal products running software components. Primary key: target_id.

| Column | Required | Allowed Values / Format | Description | Example |
|---|---|---|---|---|
| `target_id` | **Yes** | Unique slug/ID (no spaces) | Unique resource identifier referenced by remediations.target_id. | `edge-gateway` |
| `target_name` | **Yes** | Human / product name | Display name or rebranded internal product name shown in reports. | `Customer Edge Gateway` |
| `team` | **Yes** | Owning engineering team | Team responsible for triage and remediation; used for :team: filters and rollups. | `Edge Routing` |
| `value_stream` | No | SAFe Value Stream name | Optional SAFe Value Stream for portfolio rollups (:value-stream: / :vs:). | `Digital Commerce` |
| `art` | No | SAFe Agile Release Train | Optional SAFe Agile Release Train for ART-level rollups (:art:). | `Platform ART` |
| `environment` | **Yes** | Dropdown: prod \| staging \| qa \| dev \| homelab (or custom org mapping) | Deployment lifecycle environment used for :env: filters and risk weighting. | `prod` |
| `exposure` | **Yes** | Multi-value: internet, partner, dmz, intranet, isolated (or zone:component) | Network reachability zones separated by ';' (e.g. 'internet;intranet' for dual-homed bridges, or 'internet:envoy;intranet:postgres'). | `internet;intranet` |
| `components` | **Yes** | name:version;name2:version2 | Semicolon/comma-separated upstream packages & deployed versions matched against items.affected_components. | `nginx:1.25.3;openssl:3.2.1` |
| `criticality` | **Yes** | Dropdown: critical (CR0) \| high (CR1) \| medium (CR2) \| low (CR3) (or custom org mapping) | Mandatory asset tier reflecting business criticality (defaults to CR0–CR3; overridable in conf.py). | `critical (CR0)` |
| `data_classification` | No | Dropdown: restricted \| confidential \| internal \| public (or custom org mapping) | Optional data sensitivity tier of data processed/stored by the target. | `restricted` |
| `auth_boundary` | No | Dropdown: unauthenticated \| customer_auth \| corp_sso \| privileged | Optional authentication barrier protecting the exposed interface. | `unauthenticated` |
| `compliance` | No | tag1;tag2 (e.g. PCI-DSS;ISO27001;NIS2) | Optional semicolon/comma regulatory/compliance frameworks applicable to the target. | `PCI-DSS;ISO27001` |

## `items.tsv` Columns (Required)

Security findings (CVEs, vendor advisories, bug bounties, risks, incidents). Primary key: item_id.

| Column | Required | Allowed Values / Format | Description | Example |
|---|---|---|---|---|
| `item_id` | **Yes** | Unique finding ID | Canonical ID referenced by remediations.item_id (e.g. CVE-2026-1001, SA-014, RISK-001). | `CVE-2026-1001` |
| `item_type` | **Yes** | Dropdown: cve \| advisory \| bug_bounty \| risk \| incident | Classification of the finding for :type: filtering and breakdowns. | `cve` |
| `title` | **Yes** | Short text summary | Concise human-readable title rendered in tables, timelines, and tooltips. | `Reverse proxy HTTP/2 frame parsing DoS` |
| `severity` | **Yes** | Dropdown: critical \| high \| medium \| low | Severity rating used for sorting, SLA policies, and badge colors. | `high` |
| `affected_components` | No | Semicolon/comma component names | Upstream component names matched case-insensitively against targets.components (leave blank for manual items). | `nginx` |
| `affected_versions` | No | Version range (e.g. <1.25.4, >=5.3.0,<5.3.18 \|\| ==5.3.18) | PEP-440/SemVer/wildcard/scoped range filter against deployed target component versions. | `<1.25.4` |
| `fixed_version` | No | Version string | Upstream version containing the fix (shown in the Fixed Ver column). | `1.25.4` |
| `raised_at` | **Yes** | Date YYYY-MM-DD | Date CVE/advisory was published or finding was raised/detected (required for TTF and age metrics). | `2026-09-10` |
| `due_date` | No | Date YYYY-MM-DD (>= raised_at) | Optional SLA or policy deadline; triggers overdue warnings if still open past due_date. | `2026-10-25` |
| `owner_team` | No | Owning / coordinating team | Optional lead/triage team coordinating cross-team rollouts. | `Edge Routing` |
| `cve_ids` | No | CVE-YYYY-NNNN (comma/semicolon) | Explicit CVE identifiers; auto-populated when item_id already matches CVE-YYYY-NNNN. | `CVE-2026-1001` |
| `cvss_score` | No | Decimal 0.0 to 10.0 | Optional CVSS base score validated in range 0.0..10.0. | `7.5` |
| `cvss_vector` | No | CVSS vector string | Optional full CVSS v3/v4 vector string. | `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H` |
| `cwe` | No | CWE-NNN (comma/semicolon) | Optional weakness classification identifier(s). | `CWE-400` |
| `kev` | No | Dropdown: true \| false | Whether the finding is listed in CISA Known Exploited Vulnerabilities (true/false/yes/no/1/0). | `false` |
| `epss` | No | Decimal 0.0..1.0 (or 38%) | Optional EPSS exploitation probability (0.0..1.0 or percentage). | `0.38` |
| `exploit_maturity` | No | Dropdown: active \| poc \| unproven \| none | Optional exploitation status (useful for advisories/0-days outside CISA KEV). | `poc` |
| `url` | No | https://... or :xlink:`id` | Optional reference URL or doxtr-xlink key (auto-linked from item title/ID). | `https://nvd.nist.gov/vuln/detail/CVE-2026-1001` |
| `tags` | No | tag1;tag2 | Semicolon/comma-separated tags usable in :filter: expressions. | `perimeter;http2` |

## `remediations.tsv` Columns (Recommended (1 row per exposure))

Single-row team remediation tracker keyed by (item_id, target_id[, component]). Exposed targets without a row become implied unpatched items.

| Column | Required | Allowed Values / Format | Description | Example |
|---|---|---|---|---|
| `item_id` | **Yes** | Dropdown FK -> items!item_id | Foreign key matching an existing items.item_id row. | `CVE-2026-1001` |
| `target_id` | **Yes** | Dropdown FK -> targets!target_id | Foreign key matching an existing targets.target_id row. | `edge-gateway` |
| `component` | No | Component name | Optional component disambiguator when an item affects multiple components on the same target. | `nginx` |
| `status` | **Yes** | Dropdown: open (unpatched, in_progress) \| closed (patched, upgraded, mitigated, accepted, not_applicable) | Deterministic remediation status; determines Open vs Closed state bucket. | `upgraded` |
| `current_version` | No | Version string | Deployed version observed after upgrade/patch or during triage. | `1.25.4` |
| `remediation_type` | No | Dropdown: patch \| version_upgrade \| config_mitigation \| workaround \| risk_acceptance | Method used (or planned) to address the exposure. | `version_upgrade` |
| `compensating_control` | No | Dropdown: none \| partial \| strong | Optional temporary protection (e.g. WAF partial mitigation or ACL/disabled feature strong dampening) reducing effective priority while open. | `partial` |
| `reachability` | No | Dropdown: verified \| assumed \| unreachable | Optional VEX-style reachability assessment (verified boosts priority; unreachable lowers priority). | `verified` |
| `reported_by` | No | Team or person name | Engineer or team submitting the status update. | `Edge Routing` |
| `started_at` | No | Date YYYY-MM-DD (>= raised_at) | Date remediation work actively began; used to compute active remediation duration. | `2026-09-12` |
| `resolved_at` | No | Date YYYY-MM-DD (required for closed statuses) | Date the exposure reached a closed state (>= raised_at and >= started_at); omit for open statuses. | `2026-09-18` |
| `planned_pi` | No | Dropdown FK -> pi_sprints!name (or custom PI) | Planned Program Increment identifier for open items (resolved against configured period calendars). | `PI-2026-Q4` |
| `planned_sprint` | No | Dropdown FK -> pi_sprints!name (or custom Sprint) | Planned Sprint identifier for open items (takes precedence over planned_pi if both set). | `S26-4` |
| `planned_date` | No | Date YYYY-MM-DD | Explicit target remediation date when not relying solely on PI/sprint calendars. | `2027-01-15` |
| `ticket` | No | Ticket key, URL, or :xlink:`id` | Jira/GitHub/change reference; auto-linked via doxtr-xlink or doxtr_secops_ticket_url_template. | `SEC-101` |
| `notes` | No | Short text | Concise engineering remediation, verification, or risk-acceptance rationale. | `Rolled out zero-downtime nginx upgrade` |

## `pi_sprints.tsv` Columns (Optional (doxtr-roadmap calendar))

Program Increment (PI) and Sprint date windows referenced by remediations.planned_pi and planned_sprint.

| Column | Required | Allowed Values / Format | Description | Example |
|---|---|---|---|---|
| `section` | **Yes** | Dropdown: PI \| Sprint \| Quarter \| Release | Period calendar category matching doxtr_secops_period_calendars['...']['section']. | `PI` |
| `name` | **Yes** | Period identifier (e.g. PI-2026-Q4, S26-4) | Period name referenced by remediations.planned_pi or remediations.planned_sprint. | `PI-2026-Q4` |
| `start` | **Yes** | Date YYYY-MM-DD | Inclusive period start date used for timeline bar positioning. | `2026-10-01` |
| `end` | **Yes** | Date YYYY-MM-DD (>= start) | Inclusive period end date used for timeline extents and overdue checks. | `2026-12-31` |
