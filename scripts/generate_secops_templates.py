#!/usr/bin/env python3
"""Generate documented starter templates for all ``doxtr-secops`` input formats.

Outputs are written under ``source/extensions/secops/templates/``:
- ``secops-template.xlsx`` (Excel workbook with README, dropdowns, header notes)
- ``secops-template.ods`` (OpenDocument spreadsheet with Calc dropdowns & notes)
- ``secops-template.fods`` (Flat OpenDocument XML spreadsheet with Calc dropdowns)
- ``csv/`` + ``secops-template-csv.zip`` (targets.csv, items.csv, remediations.csv, pi_sprints.csv, README.md)
- ``tsv/`` + ``secops-template-tsv.zip`` (targets.tsv, items.tsv, remediations.tsv, pi_sprints.tsv, README.md)
"""

from __future__ import annotations

import csv
import datetime
import html
import os
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple
from xml.dom import minidom

import openpyxl
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "source" / "extensions" / "secops" / "templates"
FIXED_ZIP_DT = (2026, 12, 7, 0, 0, 0)

# Dropdown value catalogs (stored in hidden `_lists` tab & ODF content-validations)
LISTS: Dict[str, Tuple[str, ...]] = {
    "severity": ("critical", "high", "medium", "low"),
    "criticality": ("critical (CR0)", "high (CR1)", "medium (CR2)", "low (CR3)"),
    "exposure": (
        "internet",
        "internet;intranet",
        "partner",
        "partner;intranet",
        "dmz",
        "dmz;intranet",
        "intranet",
        "isolated",
    ),
    "environment": ("prod", "staging", "qa", "dev", "homelab"),
    "data_classification": ("restricted", "confidential", "internal", "public"),
    "auth_boundary": ("unauthenticated", "customer_auth", "corp_sso", "privileged"),
    "item_type": ("cve", "advisory", "bug_bounty", "risk", "incident"),
    "exploit_maturity": ("active", "poc", "unproven", "none"),
    "status": (
        "unpatched",
        "in_progress",
        "patched",
        "upgraded",
        "mitigated",
        "accepted",
        "not_applicable",
    ),
    "remediation_type": (
        "patch",
        "version_upgrade",
        "config_mitigation",
        "workaround",
        "risk_acceptance",
    ),
    "compensating_control": ("none", "partial", "strong"),
    "reachability": ("verified", "assumed", "unreachable"),
    "boolean": ("true", "false"),
    "section": ("PI", "Sprint", "Quarter", "Release"),
}


@dataclass(frozen=True)
class ColumnSpec:
    """Metadata describing one template column."""

    name: str
    required: bool
    allowed_or_format: str
    description: str
    example: str
    width: int
    is_date: bool = False
    is_float: bool = False
    dropdown_key: Optional[str] = None  # key in LISTS or "fk_item_id" / "fk_target_id" / "fk_period"
    dropdown_strict: str = "stop"  # "stop" | "warning" | "information"
    range_check: Optional[str] = None  # "cvss" | "epss"


TARGET_COLUMNS: Tuple[ColumnSpec, ...] = (
    ColumnSpec(
        "target_id",
        True,
        "Unique slug/ID (no spaces)",
        "Unique resource identifier referenced by remediations.target_id.",
        "edge-gateway",
        18,
    ),
    ColumnSpec(
        "target_name",
        True,
        "Human / product name",
        "Display name or rebranded internal product name shown in reports.",
        "Customer Edge Gateway",
        26,
    ),
    ColumnSpec(
        "team",
        True,
        "Owning engineering team",
        "Team responsible for triage and remediation; used for :team: filters and rollups.",
        "Edge Routing",
        20,
    ),
    ColumnSpec(
        "value_stream",
        False,
        "SAFe Value Stream name",
        "Optional SAFe Value Stream for portfolio rollups (:value-stream: / :vs:).",
        "Digital Commerce",
        22,
    ),
    ColumnSpec(
        "art",
        False,
        "SAFe Agile Release Train",
        "Optional SAFe Agile Release Train for ART-level rollups (:art:).",
        "Platform ART",
        20,
    ),
    ColumnSpec(
        "environment",
        True,
        "Dropdown: prod | staging | qa | dev | homelab (or custom org mapping)",
        "Deployment lifecycle environment used for :env: filters and risk weighting.",
        "prod",
        15,
        dropdown_key="environment",
        dropdown_strict="information",
    ),
    ColumnSpec(
        "exposure",
        True,
        "Multi-value: internet, partner, dmz, intranet, isolated (or zone:component)",
        "Network reachability zones separated by ';' (e.g. 'internet;intranet' for dual-homed bridges, or 'internet:envoy;intranet:postgres').",
        "internet;intranet",
        24,
        dropdown_key="exposure",
        dropdown_strict="information",
    ),
    ColumnSpec(
        "components",
        True,
        "name:version;name2:version2",
        "Semicolon/comma-separated upstream packages & deployed versions matched against items.affected_components.",
        "nginx:1.25.3;openssl:3.2.1",
        34,
    ),
    ColumnSpec(
        "criticality",
        True,
        "Dropdown: critical (CR0) | high (CR1) | medium (CR2) | low (CR3) (or custom org mapping)",
        "Mandatory asset tier reflecting business criticality (defaults to CR0–CR3; overridable in conf.py).",
        "critical (CR0)",
        18,
        dropdown_key="criticality",
        dropdown_strict="information",
    ),
    ColumnSpec(
        "data_classification",
        False,
        "Dropdown: restricted | confidential | internal | public (or custom org mapping)",
        "Optional data sensitivity tier of data processed/stored by the target.",
        "restricted",
        18,
        dropdown_key="data_classification",
        dropdown_strict="information",
    ),
    ColumnSpec(
        "auth_boundary",
        False,
        "Dropdown: unauthenticated | customer_auth | corp_sso | privileged",
        "Optional authentication barrier protecting the exposed interface.",
        "unauthenticated",
        18,
        dropdown_key="auth_boundary",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "compliance",
        False,
        "tag1;tag2 (e.g. PCI-DSS;ISO27001;NIS2)",
        "Optional semicolon/comma regulatory/compliance frameworks applicable to the target.",
        "PCI-DSS;ISO27001",
        22,
    ),
)

ITEM_COLUMNS: Tuple[ColumnSpec, ...] = (
    ColumnSpec(
        "item_id",
        True,
        "Unique finding ID",
        "Canonical ID referenced by remediations.item_id (e.g. CVE-2026-1001, SA-014, RISK-001).",
        "CVE-2026-1001",
        20,
    ),
    ColumnSpec(
        "item_type",
        True,
        "Dropdown: cve | advisory | bug_bounty | risk | incident",
        "Classification of the finding for :type: filtering and breakdowns.",
        "cve",
        14,
        dropdown_key="item_type",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "title",
        True,
        "Short text summary",
        "Concise human-readable title rendered in tables, timelines, and tooltips.",
        "Reverse proxy HTTP/2 frame parsing DoS",
        38,
    ),
    ColumnSpec(
        "severity",
        True,
        "Dropdown: critical | high | medium | low",
        "Severity rating used for sorting, SLA policies, and badge colors.",
        "high",
        13,
        dropdown_key="severity",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "affected_components",
        False,
        "Semicolon/comma component names",
        "Upstream component names matched case-insensitively against targets.components (leave blank for manual items).",
        "nginx",
        22,
    ),
    ColumnSpec(
        "affected_versions",
        False,
        "Version range (e.g. <1.25.4, >=5.3.0,<5.3.18 || ==5.3.18)",
        "PEP-440/SemVer/wildcard/scoped range filter against deployed target component versions.",
        "<1.25.4",
        24,
    ),
    ColumnSpec(
        "fixed_version",
        False,
        "Version string",
        "Upstream version containing the fix (shown in the Fixed Ver column).",
        "1.25.4",
        15,
    ),
    ColumnSpec(
        "raised_at",
        True,
        "Date YYYY-MM-DD",
        "Date CVE/advisory was published or finding was raised/detected (required for TTF and age metrics).",
        "2026-09-10",
        14,
        is_date=True,
    ),
    ColumnSpec(
        "due_date",
        False,
        "Date YYYY-MM-DD (>= raised_at)",
        "Optional SLA or policy deadline; triggers overdue warnings if still open past due_date.",
        "2026-10-25",
        14,
        is_date=True,
    ),
    ColumnSpec(
        "owner_team",
        False,
        "Owning / coordinating team",
        "Optional lead/triage team coordinating cross-team rollouts.",
        "Edge Routing",
        20,
    ),
    ColumnSpec(
        "cve_ids",
        False,
        "CVE-YYYY-NNNN (comma/semicolon)",
        "Explicit CVE identifiers; auto-populated when item_id already matches CVE-YYYY-NNNN.",
        "CVE-2026-1001",
        18,
    ),
    ColumnSpec(
        "cvss_score",
        False,
        "Decimal 0.0 to 10.0",
        "Optional CVSS base score validated in range 0.0..10.0.",
        "7.5",
        13,
        is_float=True,
        range_check="cvss",
    ),
    ColumnSpec(
        "cvss_vector",
        False,
        "CVSS vector string",
        "Optional full CVSS v3/v4 vector string.",
        "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H",
        38,
    ),
    ColumnSpec(
        "cwe",
        False,
        "CWE-NNN (comma/semicolon)",
        "Optional weakness classification identifier(s).",
        "CWE-400",
        13,
    ),
    ColumnSpec(
        "kev",
        False,
        "Dropdown: true | false",
        "Whether the finding is listed in CISA Known Exploited Vulnerabilities (true/false/yes/no/1/0).",
        "false",
        10,
        dropdown_key="boolean",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "epss",
        False,
        "Decimal 0.0..1.0 (or 38%)",
        "Optional EPSS exploitation probability (0.0..1.0 or percentage).",
        "0.38",
        11,
        is_float=True,
        range_check="epss",
    ),
    ColumnSpec(
        "exploit_maturity",
        False,
        "Dropdown: active | poc | unproven | none",
        "Optional exploitation status (useful for advisories/0-days outside CISA KEV).",
        "poc",
        16,
        dropdown_key="exploit_maturity",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "url",
        False,
        "https://... or :xlink:`id`",
        "Optional reference URL or doxtr-xlink key (auto-linked from item title/ID).",
        "https://nvd.nist.gov/vuln/detail/CVE-2026-1001",
        38,
    ),
    ColumnSpec(
        "tags",
        False,
        "tag1;tag2",
        "Semicolon/comma-separated tags usable in :filter: expressions.",
        "perimeter;http2",
        20,
    ),
)

REMEDIATION_COLUMNS: Tuple[ColumnSpec, ...] = (
    ColumnSpec(
        "item_id",
        True,
        "Dropdown FK -> items!item_id",
        "Foreign key matching an existing items.item_id row.",
        "CVE-2026-1001",
        20,
        dropdown_key="fk_item_id",
        dropdown_strict="warning",
    ),
    ColumnSpec(
        "target_id",
        True,
        "Dropdown FK -> targets!target_id",
        "Foreign key matching an existing targets.target_id row.",
        "edge-gateway",
        18,
        dropdown_key="fk_target_id",
        dropdown_strict="warning",
    ),
    ColumnSpec(
        "component",
        False,
        "Component name",
        "Optional component disambiguator when an item affects multiple components on the same target.",
        "nginx",
        16,
    ),
    ColumnSpec(
        "status",
        True,
        "Dropdown: open (unpatched, in_progress) | closed (patched, upgraded, mitigated, accepted, not_applicable)",
        "Deterministic remediation status; determines Open vs Closed state bucket.",
        "upgraded",
        18,
        dropdown_key="status",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "current_version",
        False,
        "Version string",
        "Deployed version observed after upgrade/patch or during triage.",
        "1.25.4",
        16,
    ),
    ColumnSpec(
        "remediation_type",
        False,
        "Dropdown: patch | version_upgrade | config_mitigation | workaround | risk_acceptance",
        "Method used (or planned) to address the exposure.",
        "version_upgrade",
        20,
        dropdown_key="remediation_type",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "compensating_control",
        False,
        "Dropdown: none | partial | strong",
        "Optional temporary protection (e.g. WAF partial mitigation or ACL/disabled feature strong dampening) reducing effective priority while open.",
        "partial",
        20,
        dropdown_key="compensating_control",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "reachability",
        False,
        "Dropdown: verified | assumed | unreachable",
        "Optional VEX-style reachability assessment (verified boosts priority; unreachable lowers priority).",
        "verified",
        15,
        dropdown_key="reachability",
        dropdown_strict="stop",
    ),
    ColumnSpec(
        "reported_by",
        False,
        "Team or person name",
        "Engineer or team submitting the status update.",
        "Edge Routing",
        18,
    ),
    ColumnSpec(
        "started_at",
        False,
        "Date YYYY-MM-DD (>= raised_at)",
        "Date remediation work actively began; used to compute active remediation duration.",
        "2026-09-12",
        14,
        is_date=True,
    ),
    ColumnSpec(
        "resolved_at",
        False,
        "Date YYYY-MM-DD (required for closed statuses)",
        "Date the exposure reached a closed state (>= raised_at and >= started_at); omit for open statuses.",
        "2026-09-18",
        14,
        is_date=True,
    ),
    ColumnSpec(
        "planned_pi",
        False,
        "Dropdown FK -> pi_sprints!name (or custom PI)",
        "Planned Program Increment identifier for open items (resolved against configured period calendars).",
        "PI-2026-Q4",
        16,
        dropdown_key="fk_period",
        dropdown_strict="information",
    ),
    ColumnSpec(
        "planned_sprint",
        False,
        "Dropdown FK -> pi_sprints!name (or custom Sprint)",
        "Planned Sprint identifier for open items (takes precedence over planned_pi if both set).",
        "S26-4",
        16,
        dropdown_key="fk_period",
        dropdown_strict="information",
    ),
    ColumnSpec(
        "planned_date",
        False,
        "Date YYYY-MM-DD",
        "Explicit target remediation date when not relying solely on PI/sprint calendars.",
        "2027-01-15",
        14,
        is_date=True,
    ),
    ColumnSpec(
        "ticket",
        False,
        "Ticket key, URL, or :xlink:`id`",
        "Jira/GitHub/change reference; auto-linked via doxtr-xlink or doxtr_secops_ticket_url_template.",
        "SEC-101",
        16,
    ),
    ColumnSpec(
        "notes",
        False,
        "Short text",
        "Concise engineering remediation, verification, or risk-acceptance rationale.",
        "Rolled out zero-downtime nginx upgrade",
        40,
    ),
)

PI_SPRINT_COLUMNS: Tuple[ColumnSpec, ...] = (
    ColumnSpec(
        "section",
        True,
        "Dropdown: PI | Sprint | Quarter | Release",
        "Period calendar category matching doxtr_secops_period_calendars['...']['section'].",
        "PI",
        14,
        dropdown_key="section",
        dropdown_strict="information",
    ),
    ColumnSpec(
        "name",
        True,
        "Period identifier (e.g. PI-2026-Q4, S26-4)",
        "Period name referenced by remediations.planned_pi or remediations.planned_sprint.",
        "PI-2026-Q4",
        18,
    ),
    ColumnSpec(
        "start",
        True,
        "Date YYYY-MM-DD",
        "Inclusive period start date used for timeline bar positioning.",
        "2026-10-01",
        14,
        is_date=True,
    ),
    ColumnSpec(
        "end",
        True,
        "Date YYYY-MM-DD (>= start)",
        "Inclusive period end date used for timeline extents and overdue checks.",
        "2026-12-31",
        14,
        is_date=True,
    ),
)

# Canonical sample dataset (identical across all formats, zero warnings in strict mode at 2026-10-20)
TARGET_ROWS: List[List[str]] = [
    [
        "edge-gateway",
        "Customer Edge Gateway",
        "Edge Routing",
        "Digital Commerce",
        "Platform ART",
        "prod",
        "internet;intranet",
        "nginx:1.25.3;openssl:3.2.1",
        "critical (CR0)",
        "restricted",
        "unauthenticated",
        "PCI-DSS;ISO27001",
    ],
    [
        "auth-service",
        "Identity Provider",
        "Identity Platform",
        "Digital Commerce",
        "Trust ART",
        "prod",
        "internet",
        "pingfederate:11.2.0;openssl:3.2.1",
        "critical (CR0)",
        "restricted",
        "customer_auth",
        "SOC2;ISO27001",
    ],
    [
        "homelab-proxy",
        "Homelab Reverse Proxy",
        "Homelab",
        "",
        "",
        "homelab",
        "intranet",
        "nginx:1.25.4;openssl:3.2.2",
        "medium (CR2)",
        "internal",
        "corp_sso",
        "",
    ],
]

ITEM_ROWS: List[List[str]] = [
    [
        "CVE-2026-1001",
        "cve",
        "Reverse proxy HTTP/2 frame parsing DoS",
        "high",
        "nginx",
        "<1.25.4",
        "1.25.4",
        "2026-09-10",
        "2026-10-25",
        "Edge Routing",
        "CVE-2026-1001",
        "7.5",
        "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H",
        "CWE-400",
        "false",
        "0.38",
        "poc",
        "https://nvd.nist.gov/vuln/detail/CVE-2026-1001",
        "perimeter;http2",
    ],
    [
        "VENDOR-SA-2026-014",
        "advisory",
        "Identity provider token validation bypass",
        "critical",
        "pingfederate",
        "<11.2.1",
        "11.2.1",
        "2026-10-01",
        "2026-11-15",
        "Identity Platform",
        "CVE-2026-2002",
        "9.8",
        "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H",
        "CWE-287",
        "true",
        "0.89",
        "active",
        "https://advisories.example.org/VENDOR-SA-2026-014",
        "iam;kev",
    ],
    [
        "RISK-2026-001",
        "risk",
        "Legacy TLS session ticket rotation interval",
        "medium",
        "openssl",
        "<3.2.2",
        "3.2.2",
        "2026-09-15",
        "2026-12-31",
        "Security & IAM",
        "",
        "5.3",
        "",
        "CWE-327",
        "false",
        "",
        "none",
        "",
        "tls;hardening",
    ],
]

REMEDIATION_ROWS: List[List[str]] = [
    [
        "CVE-2026-1001",
        "edge-gateway",
        "nginx",
        "upgraded",
        "1.25.4",
        "version_upgrade",
        "none",
        "verified",
        "Edge Routing",
        "2026-09-12",
        "2026-09-18",
        "",
        "",
        "",
        "SEC-101",
        "Rolled out zero-downtime nginx upgrade",
    ],
    [
        "VENDOR-SA-2026-014",
        "auth-service",
        "pingfederate",
        "in_progress",
        "11.2.0",
        "version_upgrade",
        "partial",
        "verified",
        "Identity Platform",
        "2026-10-04",
        "",
        "PI-2026-Q4",
        "S26-4",
        "",
        "IAM-412",
        "Canary validated; WAF rule mitigating external token abuse until cutover",
    ],
    [
        "RISK-2026-001",
        "edge-gateway",
        "openssl",
        "accepted",
        "3.2.1",
        "risk_acceptance",
        "partial",
        "assumed",
        "Edge Routing",
        "",
        "2026-09-20",
        "",
        "",
        "",
        "SEC-072",
        "Compensating short ticket lifetime approved",
    ],
    [
        "RISK-2026-001",
        "auth-service",
        "openssl",
        "unpatched",
        "3.2.1",
        "",
        "none",
        "assumed",
        "Identity Platform",
        "",
        "",
        "PI-2027-Q1",
        "S27-1",
        "2027-01-15",
        "IAM-430",
        "Scheduled with next quarterly OS baseline",
    ],
]

PI_SPRINT_ROWS: List[List[str]] = [
    ["PI", "PI-2026-Q4", "2026-10-01", "2026-12-31"],
    ["PI", "PI-2027-Q1", "2027-01-01", "2027-03-31"],
    ["Sprint", "S26-4", "2026-10-15", "2026-10-28"],
    ["Sprint", "S26-5", "2026-10-29", "2026-11-11"],
    ["Sprint", "S27-1", "2027-01-04", "2027-01-17"],
]

SHEET_CATALOG: Tuple[Tuple[str, str, str, Tuple[ColumnSpec, ...], List[List[str]], int], ...] = (
    (
        "targets",
        "Required",
        "Resources, servers, containers, VMs, or rebranded internal products running software components. Primary key: target_id.",
        TARGET_COLUMNS,
        TARGET_ROWS,
        500,
    ),
    (
        "items",
        "Required",
        "Security findings (CVEs, vendor advisories, bug bounties, risks, incidents). Primary key: item_id.",
        ITEM_COLUMNS,
        ITEM_ROWS,
        500,
    ),
    (
        "remediations",
        "Recommended (1 row per exposure)",
        "Single-row team remediation tracker keyed by (item_id, target_id[, component]). Exposed targets without a row become implied unpatched items.",
        REMEDIATION_COLUMNS,
        REMEDIATION_ROWS,
        500,
    ),
    (
        "pi_sprints",
        "Optional (doxtr-roadmap calendar)",
        "Program Increment (PI) and Sprint date windows referenced by remediations.planned_pi and planned_sprint.",
        PI_SPRINT_COLUMNS,
        PI_SPRINT_ROWS,
        200,
    ),
)


def _header_note(col: ColumnSpec) -> str:
    req = "REQUIRED" if col.required else "Optional"
    return (
        f"[{req}] {col.name}\n"
        f"Format / Values: {col.allowed_or_format}\n"
        f"{col.description}\n"
        f"Example: {col.example or '(leave empty if N/A)'}"
    )


def _typed_value(raw: str, col: ColumnSpec) -> Any:
    if not raw:
        return ""
    if col.is_date:
        return datetime.date.fromisoformat(raw)
    if col.is_float:
        return float(raw)
    return raw


# ---------------------------------------------------------------------------
# XLSX Generator
# ---------------------------------------------------------------------------
def _generate_xlsx(out_path: Path) -> None:
    wb = openpyxl.Workbook()
    # Replace default sheet with README
    readme_ws = wb.active
    assert readme_ws is not None
    readme_ws.title = "README"

    # Palette matching Doxtr Aubergine
    fill_banner = PatternFill("solid", fgColor="3B0764")
    fill_section = PatternFill("solid", fgColor="EDE9FE")
    fill_req = PatternFill("solid", fgColor="5B21B6")
    fill_opt = PatternFill("solid", fgColor="334155")
    fill_zebra = PatternFill("solid", fgColor="FAF8FC")
    fill_white = PatternFill("solid", fgColor="FFFFFF")

    font_banner = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
    font_sub = Font(name="Calibri", size=10, italic=True, color="475569")
    font_section = Font(name="Calibri", size=11, bold=True, color="5B21B6")
    font_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    font_body = Font(name="Calibri", size=10, color="111318")
    font_bold = Font(name="Calibri", size=10, bold=True, color="111318")
    font_mono = Font(name="Consolas", size=9, color="1E293B")

    thin = Side(border_style="thin", color="D5CBE3")
    border_cell = Border(left=thin, right=thin, top=thin, bottom=thin)

    # Create hidden _lists sheet first so formulas reference exact coordinates
    lists_ws = wb.create_sheet("_lists")
    list_ranges: Dict[str, str] = {}
    for col_idx, (key, values) in enumerate(LISTS.items(), start=1):
        col_letter = get_column_letter(col_idx)
        lists_ws[f"{col_letter}1"] = key
        for idx, val in enumerate(values, start=2):
            lists_ws[f"{col_letter}{idx}"] = val
        list_ranges[key] = f"=_lists!${col_letter}$2:${col_letter}${len(values) + 1}"
    lists_ws.sheet_state = "hidden"

    # Build data worksheets before finalizing README
    for sheet_name, _status, _desc, cols, rows, max_row in SHEET_CATALOG:
        ws = wb.create_sheet(sheet_name)
        ws.views.sheetView[0].showGridLines = True
        ws.freeze_panes = "A2"

        # Header row
        ws.row_dimensions[1].height = 24
        for col_idx, col in enumerate(cols, start=1):
            cell = ws.cell(row=1, column=col_idx, value=col.name)
            cell.fill = fill_req if col.required else fill_opt
            cell.font = font_hdr
            cell.alignment = Alignment(horizontal="left", vertical="center")
            cell.border = border_cell
            cell.comment = Comment(_header_note(col), "doxtr-secops")
            ws.column_dimensions[get_column_letter(col_idx)].width = col.width

        # Sample rows
        for r_idx, row_vals in enumerate(rows, start=2):
            ws.row_dimensions[r_idx].height = 20
            row_fill = fill_zebra if r_idx % 2 == 0 else fill_white
            for col_idx, col in enumerate(cols, start=1):
                raw_val = row_vals[col_idx - 1]
                typed = _typed_value(raw_val, col)
                c = ws.cell(row=r_idx, column=col_idx, value=typed if typed != "" else None)
                c.fill = row_fill
                c.font = font_body
                c.border = border_cell
                c.alignment = Alignment(horizontal="left", vertical="center")
                if col.is_date:
                    c.number_format = "yyyy-mm-dd"
                elif col.name == "epss":
                    c.number_format = "0.00"
                elif col.name == "cvss_score":
                    c.number_format = "0.0"

        # Pre-format empty template rows so manual dates/floats preserve ISO formatting
        for r_idx in range(len(rows) + 2, len(rows) + 22):
            for col_idx, col in enumerate(cols, start=1):
                if col.is_date or col.is_float:
                    c = ws.cell(row=r_idx, column=col_idx, value=None)
                    if col.is_date:
                        c.number_format = "yyyy-mm-dd"
                    elif col.name == "epss":
                        c.number_format = "0.00"
                    elif col.name == "cvss_score":
                        c.number_format = "0.0"

        ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(rows) + 1}"

        # Add Excel DataValidation dropdowns and numeric/date constraints across A2..max_row
        for col_idx, col in enumerate(cols, start=1):
            col_ltr = get_column_letter(col_idx)
            sqref = f"{col_ltr}2:{col_ltr}{max_row}"

            if col.dropdown_key:
                if col.dropdown_key == "fk_item_id":
                    formula = "=items!$A$2:$A$500"
                elif col.dropdown_key == "fk_target_id":
                    formula = "=targets!$A$2:$A$500"
                elif col.dropdown_key == "fk_period":
                    formula = "=pi_sprints!$B$2:$B$200"
                else:
                    formula = list_ranges[col.dropdown_key]

                dv = DataValidation(
                    type="list",
                    formula1=formula,
                    allow_blank=True,
                    errorStyle=col.dropdown_strict,
                    showInputMessage=True,
                    showErrorMessage=True,
                    promptTitle=col.name,
                    prompt=col.allowed_or_format[:250],
                    errorTitle=f"Invalid {col.name}",
                    error=f"Expected: {col.allowed_or_format}"[:220],
                )
                # IMPORTANT in openpyxl: showDropDown=False SHOWS the in-cell arrow!
                dv.showDropDown = False
                ws.add_data_validation(dv)
                dv.add(sqref)

            elif col.is_date:
                dv = DataValidation(
                    type="date",
                    operator="greaterThanOrEqual",
                    formula1="DATE(2000,1,1)",
                    allow_blank=True,
                    errorStyle="warning",
                    showInputMessage=True,
                    showErrorMessage=True,
                    promptTitle=f"{col.name} (Date)",
                    prompt="Enter an ISO date YYYY-MM-DD (e.g. 2026-10-20).",
                    errorTitle=f"Invalid date in {col.name}",
                    error="Use a valid spreadsheet date formatted as YYYY-MM-DD.",
                )
                ws.add_data_validation(dv)
                dv.add(sqref)

            elif col.range_check == "cvss":
                dv = DataValidation(
                    type="decimal",
                    operator="between",
                    formula1="0",
                    formula2="10",
                    allow_blank=True,
                    errorStyle="stop",
                    showInputMessage=True,
                    showErrorMessage=True,
                    promptTitle="cvss_score",
                    prompt="Enter a CVSS base score between 0.0 and 10.0.",
                    errorTitle="Invalid CVSS Score",
                    error="CVSS score must be between 0.0 and 10.0.",
                )
                ws.add_data_validation(dv)
                dv.add(sqref)

            elif col.range_check == "epss":
                dv = DataValidation(
                    type="decimal",
                    operator="between",
                    formula1="0",
                    formula2="1",
                    allow_blank=True,
                    errorStyle="warning",
                    showInputMessage=True,
                    showErrorMessage=True,
                    promptTitle="epss",
                    prompt="Enter EPSS probability between 0.0 and 1.0 (e.g. 0.38 = 38%).",
                    errorTitle="Invalid EPSS Value",
                    error="EPSS probability should be between 0.0 and 1.0.",
                )
                ws.add_data_validation(dv)
                dv.add(sqref)

    # Move _lists to the very end so data tabs appear in logical order
    wb._sheets.append(wb._sheets.pop(wb._sheets.index(lists_ws)))

    # Populate README tab cleanly
    readme_ws.views.sheetView[0].showGridLines = True
    readme_ws.merge_cells("A1:E1")
    readme_ws["A1"] = "doxtr-secops Starter Workbook (.xlsx) — Quick Start & Schema Reference"
    readme_ws["A1"].fill = fill_banner
    readme_ws["A1"].font = font_banner
    readme_ws["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    readme_ws.row_dimensions[1].height = 30

    readme_ws.merge_cells("A2:E2")
    readme_ws["A2"] = (
        "Replace or extend the 3 sample targets, 3 sample items, and 4 sample remediations "
        "(valid with strict=True at 2026-10-20). Note: macro-enabled .xlsm uses this exact same sheet layout."
    )
    readme_ws["A2"].font = font_sub
    readme_ws.row_dimensions[2].height = 20

    # Header color legend
    readme_ws["A4"] = "Header Color Legend"
    readme_ws["A4"].font = font_section
    readme_ws["A5"] = "Purple Header (#5B21B6)"
    readme_ws["A5"].fill = fill_req
    readme_ws["A5"].font = font_hdr
    readme_ws["B5"] = "Required column — must exist cleanly for Sphinx builds."
    readme_ws["B5"].font = font_body
    readme_ws["A6"] = "Slate Header (#334155)"
    readme_ws["A6"].fill = fill_opt
    readme_ws["A6"].font = font_hdr
    readme_ws["B6"] = "Optional column — enrich metadata, SLA windows, or filters when needed."
    readme_ws["B6"].font = font_body

    # Quick Start & conf.py snippet
    row = 8
    readme_ws[f"A{row}"] = "1. Quick Start & Sphinx Configuration"
    readme_ws[f"A{row}"].font = font_section
    readme_ws[f"A{row}"].fill = fill_section
    readme_ws.merge_cells(f"A{row}:E{row}")
    row += 1
    quick_steps = [
        ("Step 1", "Populate the 'targets' tab with your servers, apps, containers, or rebranded products and their upstream components (name:version;...)."),
        ("Step 2", "Add CVEs, vendor advisories, bug bounties, risks, or incidents to 'items' (include affected_components + affected_versions for auto-matching)."),
        ("Step 3", "Record one row per (item_id, target_id) in 'remediations' using the dropdown menus (cross-sheet dropdowns pull IDs from targets/items/pi_sprints)."),
        ("Step 4", "Optionally customize PI / Sprint windows in 'pi_sprints', then point conf.py to this workbook:"),
    ]
    for step_lbl, step_txt in quick_steps:
        readme_ws[f"A{row}"] = step_lbl
        readme_ws[f"A{row}"].font = font_bold
        readme_ws.merge_cells(f"B{row}:E{row}")
        readme_ws[f"B{row}"] = step_txt
        readme_ws[f"B{row}"].font = font_body
        row += 1

    conf_snippet = (
        'extensions = ["doxtr_roadmap", "doxtr_secops"]\n'
        'doxtr_secops_source = "secops/secops-template.xlsx"\n'
        'doxtr_secops_period_calendars = {\n'
        '    "secops-pi": {"file": "secops/secops-template.xlsx", "sheet": "pi_sprints", "section": "PI"},\n'
        '    "secops-sprint": {"file": "secops/secops-template.xlsx", "sheet": "pi_sprints", "section": "Sprint"},\n'
        '}'
    )
    readme_ws[f"A{row}"] = "conf.py snippet"
    readme_ws[f"A{row}"].font = font_bold
    readme_ws.merge_cells(f"B{row}:E{row}")
    readme_ws[f"B{row}"] = conf_snippet
    readme_ws[f"B{row}"].font = font_mono
    readme_ws[f"B{row}"].alignment = Alignment(vertical="top", wrap_text=True)
    readme_ws.row_dimensions[row].height = 84
    row += 2

    # Sheet overview table
    readme_ws[f"A{row}"] = "2. Workbook Sheets Overview"
    readme_ws[f"A{row}"].font = font_section
    readme_ws[f"A{row}"].fill = fill_section
    readme_ws.merge_cells(f"A{row}:E{row}")
    row += 1
    for c_i, hdr in enumerate(("Sheet Name", "Requirement", "What Goes Here & Primary Key"), start=1):
        cell = readme_ws.cell(row=row, column=c_i, value=hdr)
        cell.fill = fill_opt
        cell.font = font_hdr
        cell.border = border_cell
    readme_ws.merge_cells(start_row=row, start_column=3, end_row=row, end_column=5)
    row += 1
    for s_name, s_req, s_desc, _cols, _rows, _max_r in SHEET_CATALOG:
        c1 = readme_ws.cell(row=row, column=1, value=s_name)
        c2 = readme_ws.cell(row=row, column=2, value=s_req)
        c3 = readme_ws.cell(row=row, column=3, value=s_desc)
        c1.font = font_bold
        c2.font = font_body
        c3.font = font_body
        c3.alignment = Alignment(wrap_text=True, vertical="center")
        for col_k in range(1, 6):
            readme_ws.cell(row=row, column=col_k).border = border_cell
        readme_ws.merge_cells(start_row=row, start_column=3, end_row=row, end_column=5)
        readme_ws.row_dimensions[row].height = 28
        row += 1

    row += 1
    # Complete field reference table
    total_cols = sum(len(cols) for _sn, _req, _desc, cols, _rows, _mr in SHEET_CATALOG)
    readme_ws[f"A{row}"] = f"3. Complete Column & Validation Reference (all {total_cols} columns)"
    readme_ws[f"A{row}"].font = font_section
    readme_ws[f"A{row}"].fill = fill_section
    readme_ws.merge_cells(f"A{row}:E{row}")
    row += 1
    field_hdrs = ("Sheet", "Column Name", "Required", "Allowed Values / Dropdown / Format", "Purpose & Example")
    for c_i, hdr in enumerate(field_hdrs, start=1):
        cell = readme_ws.cell(row=row, column=c_i, value=hdr)
        cell.fill = fill_req
        cell.font = font_hdr
        cell.border = border_cell
    row += 1
    for s_name, _req, _desc, cols, _rows, _mr in SHEET_CATALOG:
        for col in cols:
            r_vals = (
                s_name,
                col.name,
                "Yes" if col.required else "No",
                col.allowed_or_format,
                f"{col.description} (e.g. {col.example})" if col.example else col.description,
            )
            r_fill = fill_zebra if row % 2 == 0 else fill_white
            for c_i, val in enumerate(r_vals, start=1):
                c = readme_ws.cell(row=row, column=c_i, value=val)
                c.fill = r_fill
                c.font = font_bold if c_i == 2 else font_body
                c.border = border_cell
                c.alignment = Alignment(wrap_text=True, vertical="center")
            readme_ws.row_dimensions[row].height = 28
            row += 1

    readme_widths = {"A": 20, "B": 24, "C": 14, "D": 44, "E": 56}
    for col_ltr, w in readme_widths.items():
        readme_ws.column_dimensions[col_ltr].width = w

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


# ---------------------------------------------------------------------------
# ODF (ODS + FODS) Generator
# ---------------------------------------------------------------------------
def _xml_esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def _odf_validation_defs() -> str:
    """Build <table:content-validations> XML for LibreOffice/Collabora Calc."""
    def list_cond(vals: Sequence[str]) -> str:
        joined = ";".join(f"&quot;{_xml_esc(v)}&quot;" for v in vals)
        return f"of:cell-content-is-in-list({joined})"

    item_col_letters = {
        col.name: get_column_letter(idx)
        for idx, col in enumerate(ITEM_COLUMNS, start=1)
    }
    cvss_ltr = item_col_letters["cvss_score"]
    epss_ltr = item_col_letters["epss"]

    defs: List[Tuple[str, str, str, str, str, str]] = [
        ("val_severity", "critical", list_cond(LISTS["severity"]), "stop", "Finding Severity", "Choose critical, high, medium, or low."),
        ("val_criticality", "critical (CR0)", list_cond(LISTS["criticality"]), "information", "Asset Criticality", "Choose critical (CR0), high (CR1), medium (CR2), or low (CR3) (or custom org mapping)."),
        ("val_exposure", "internet", list_cond(LISTS["exposure"]), "information", "Network Exposure", "Choose internet, partner, dmz, intranet, isolated, or ';' combinations (e.g. internet;intranet or internet:envoy;intranet:postgres)."),
        ("val_environment", "prod", list_cond(LISTS["environment"]), "information", "Environment", "Choose prod, staging, qa, dev, or homelab (or custom org mapping)."),
        ("val_data_classification", "restricted", list_cond(LISTS["data_classification"]), "information", "Data Classification", "Choose restricted, confidential, internal, or public (or custom org mapping)."),
        ("val_auth_boundary", "unauthenticated", list_cond(LISTS["auth_boundary"]), "stop", "Auth Boundary", "Choose unauthenticated, customer_auth, corp_sso, or privileged."),
        ("val_item_type", "cve", list_cond(LISTS["item_type"]), "stop", "Finding Type", "Choose cve, advisory, bug_bounty, risk, or incident."),
        ("val_exploit_maturity", "poc", list_cond(LISTS["exploit_maturity"]), "stop", "Exploit Maturity", "Choose active, poc, unproven, or none."),
        ("val_status", "unpatched", list_cond(LISTS["status"]), "stop", "Remediation Status", "Open: unpatched, in_progress; Closed: patched, upgraded, mitigated, accepted, not_applicable."),
        ("val_remediation_type", "patch", list_cond(LISTS["remediation_type"]), "stop", "Remediation Type", "Choose patch, version_upgrade, config_mitigation, workaround, or risk_acceptance."),
        ("val_compensating_control", "none", list_cond(LISTS["compensating_control"]), "stop", "Compensating Control", "Choose none, partial (WAF/rate limit), or strong (ACL/disabled feature)."),
        ("val_reachability", "assumed", list_cond(LISTS["reachability"]), "stop", "Reachability", "Choose verified, assumed, or unreachable."),
        ("val_boolean", "false", list_cond(LISTS["boolean"]), "stop", "KEV Flag", "Choose true or false."),
        ("val_section", "PI", list_cond(LISTS["section"]), "information", "Calendar Section", "Choose PI, Sprint, Quarter, or Release."),
        ("val_fk_item_id", "$items.$A$2", "of:cell-content-is-in-list([$items.$A$2:.$A$500])", "warning", "item_id", "Select an existing item_id from the items sheet."),
        ("val_fk_target_id", "$targets.$A$2", "of:cell-content-is-in-list([$targets.$A$2:.$A$500])", "warning", "target_id", "Select an existing target_id from the targets sheet."),
        ("val_fk_period", "$pi_sprints.$B$2", "of:cell-content-is-in-list([$pi_sprints.$B$2:.$B$200])", "information", "Planned Period", "Select a PI/Sprint name from pi_sprints (or enter custom period)."),
        ("val_cvss", f"$items.${cvss_ltr}$2", "of:cell-content-is-between(0;10)", "stop", "CVSS Score", "Enter a decimal score between 0 and 10."),
        ("val_epss", f"$items.${epss_ltr}$2", "of:cell-content-is-between(0;1)", "warning", "EPSS Score", "Enter an EPSS probability between 0 and 1."),
    ]
    out = ["      <table:content-validations>"]
    for name, _base, cond, msg_type, title, body in defs:
        out.append(
            f'        <table:content-validation table:name="{name}" '
            f'table:condition="{cond}" table:allow-empty-cell="true" '
            f'table:display-list="unsorted">'
        )
        out.append(
            f'          <table:help-message table:display="true" table:title="{_xml_esc(title)}">'
            f'<text:p>{_xml_esc(body)}</text:p></table:help-message>'
        )
        out.append(
            f'          <table:error-message table:display="true" table:message-type="{msg_type}" '
            f'table:title="Invalid {_xml_esc(title)}"><text:p>{_xml_esc(body)}</text:p></table:error-message>'
        )
        out.append("        </table:content-validation>")
    out.append("      </table:content-validations>")
    return "\n".join(out)


def _col_validation_name(col: ColumnSpec) -> Optional[str]:
    if col.dropdown_key:
        if col.dropdown_key in LISTS or col.dropdown_key in ("fk_item_id", "fk_target_id", "fk_period"):
            return f"val_{col.dropdown_key}"
    if col.range_check == "cvss":
        return "val_cvss"
    if col.range_check == "epss":
        return "val_epss"
    return None


def _odf_cell_xml(
    raw: str,
    col: ColumnSpec,
    *,
    style: str,
    val_name: Optional[str] = None,
) -> str:
    val_attr = f' table:content-validation-name="{val_name}"' if val_name else ""
    if not raw:
        return f'          <table:table-cell table:style-name="{style}"{val_attr}/>'
    if col.is_date:
        return (
            f'          <table:table-cell table:style-name="{style}"{val_attr} '
            f'office:value-type="date" office:date-value="{_xml_esc(raw)}">'
            f'<text:p>{_xml_esc(raw)}</text:p></table:table-cell>'
        )
    if col.is_float:
        return (
            f'          <table:table-cell table:style-name="{style}"{val_attr} '
            f'office:value-type="float" office:value="{_xml_esc(raw)}">'
            f'<text:p>{_xml_esc(raw)}</text:p></table:table-cell>'
        )
    return (
        f'          <table:table-cell table:style-name="{style}"{val_attr} '
        f'office:value-type="string"><text:p>{_xml_esc(raw)}</text:p></table:table-cell>'
    )


def _odf_automatic_styles_and_tables() -> Tuple[str, str]:
    """Return (automatic_styles_xml_body, tables_xml_body) shared by .ods and .fods."""
    styles: List[str] = [
        '    <number:date-style style:name="NISO">',
        '      <number:year number:style="long"/>',
        '      <number:text>-</number:text>',
        '      <number:month number:style="long"/>',
        '      <number:text>-</number:text>',
        '      <number:day number:style="long"/>',
        '    </number:date-style>',
        '    <style:style style:name="ta-vis" style:family="table">',
        '      <style:table-properties table:display="true" style:writing-mode="lr-tb"/>',
        '    </style:style>',
        '    <style:style style:name="ta-hid" style:family="table">',
        '      <style:table-properties table:display="false" style:writing-mode="lr-tb"/>',
        '    </style:style>',
        '    <style:style style:name="hdr-req" style:family="table-cell">',
        '      <style:table-cell-properties fo:background-color="#5B21B6" fo:border="0.5pt solid #D5CBE3" fo:padding="2pt"/>',
        '      <style:text-properties fo:color="#FFFFFF" fo:font-weight="bold"/>',
        '    </style:style>',
        '    <style:style style:name="hdr-opt" style:family="table-cell">',
        '      <style:table-cell-properties fo:background-color="#334155" fo:border="0.5pt solid #D5CBE3" fo:padding="2pt"/>',
        '      <style:text-properties fo:color="#FFFFFF" fo:font-weight="bold"/>',
        '    </style:style>',
        '    <style:style style:name="banner" style:family="table-cell">',
        '      <style:table-cell-properties fo:background-color="#3B0764" fo:padding="4pt"/>',
        '      <style:text-properties fo:color="#FFFFFF" fo:font-weight="bold" fo:font-size="13pt"/>',
        '    </style:style>',
        '    <style:style style:name="sec" style:family="table-cell">',
        '      <style:table-cell-properties fo:background-color="#EDE9FE" fo:padding="3pt"/>',
        '      <style:text-properties fo:color="#5B21B6" fo:font-weight="bold"/>',
        '    </style:style>',
        '    <style:style style:name="ce-even" style:family="table-cell">',
        '      <style:table-cell-properties fo:background-color="#FAF8FC" fo:border="0.5pt solid #D5CBE3" fo:wrap-option="wrap"/>',
        '      <style:text-properties fo:color="#111318"/>',
        '    </style:style>',
        '    <style:style style:name="ce-odd" style:family="table-cell">',
        '      <style:table-cell-properties fo:background-color="#FFFFFF" fo:border="0.5pt solid #D5CBE3" fo:wrap-option="wrap"/>',
        '      <style:text-properties fo:color="#111318"/>',
        '    </style:style>',
        '    <style:style style:name="ce-bold" style:family="table-cell">',
        '      <style:table-cell-properties fo:border="0.5pt solid #D5CBE3" fo:wrap-option="wrap"/>',
        '      <style:text-properties fo:color="#111318" fo:font-weight="bold"/>',
        '    </style:style>',
        '    <style:style style:name="dt-even" style:family="table-cell" style:data-style-name="NISO">',
        '      <style:table-cell-properties fo:background-color="#FAF8FC" fo:border="0.5pt solid #D5CBE3"/>',
        '      <style:text-properties fo:color="#111318"/>',
        '    </style:style>',
        '    <style:style style:name="dt-odd" style:family="table-cell" style:data-style-name="NISO">',
        '      <style:table-cell-properties fo:background-color="#FFFFFF" fo:border="0.5pt solid #D5CBE3"/>',
        '      <style:text-properties fo:color="#111318"/>',
        '    </style:style>',
        '    <style:style style:name="dt-blank" style:family="table-cell" style:data-style-name="NISO">',
        '      <style:table-cell-properties fo:background-color="#FFFFFF"/>',
        '    </style:style>',
    ]

    # Collect unique column widths for clean ODF column styles
    col_style_widths: Dict[str, str] = {}
    all_col_specs = [col for _sn, _sr, _sd, cols, _rs, _mr in SHEET_CATALOG for col in cols]
    for c in all_col_specs:
        sname = f"co-{c.width}"
        if sname not in col_style_widths:
            cm = max(2.2, round(c.width * 0.24, 2))
            col_style_widths[sname] = (
                f'    <style:style style:name="{sname}" style:family="table-column">'
                f'<style:table-column-properties style:column-width="{cm}cm"/>'
                f'</style:style>'
            )
    for w_cm, sname in ((5.0, "co-rm1"), (5.8, "co-rm2"), (3.2, "co-rm3"), (10.5, "co-rm4"), (13.0, "co-rm5")):
        col_style_widths[sname] = (
            f'    <style:style style:name="{sname}" style:family="table-column">'
            f'<style:table-column-properties style:column-width="{w_cm}cm"/>'
            f'</style:style>'
        )
    styles.extend(col_style_widths.values())

    tables: List[str] = []

    # 1. README sheet
    tables.append('      <table:table table:name="README" table:style-name="ta-vis">')
    for sname in ("co-rm1", "co-rm2", "co-rm3", "co-rm4", "co-rm5"):
        tables.append(f'        <table:table-column table:style-name="{sname}"/>')

    def readme_row(cells: Sequence[Tuple[str, str]]) -> None:
        tables.append("        <table:table-row>")
        for val, st in cells:
            if val:
                tables.append(
                    f'          <table:table-cell table:style-name="{st}" office:value-type="string">'
                    f'<text:p>{_xml_esc(val)}</text:p></table:table-cell>'
                )
            else:
                tables.append(f'          <table:table-cell table:style-name="{st}"/>')
        tables.append("        </table:table-row>")

    readme_row([("doxtr-secops Starter Workbook — Quick Start & Schema Reference", "banner")] + [("", "banner")] * 4)
    readme_row([("Zero strict-mode validation warnings at today=2026-10-20. Purple headers = REQUIRED; Slate headers = Optional.", "ce-odd")] + [("", "ce-odd")] * 4)
    readme_row([("1. Workbook Sheets", "sec")] + [("", "sec")] * 4)
    readme_row([("Sheet", "hdr-opt"), ("Requirement", "hdr-opt"), ("Description & Primary Key", "hdr-opt"), ("", "hdr-opt"), ("", "hdr-opt")])
    for s_name, s_req, s_desc, _cols, _rows, _mr in SHEET_CATALOG:
        readme_row([(s_name, "ce-bold"), (s_req, "ce-odd"), (s_desc, "ce-odd"), ("", "ce-odd"), ("", "ce-odd")])
    readme_row([("", "ce-odd")] * 5)
    total_cols = sum(len(cols) for _sn, _req, _desc, cols, _rows, _mr in SHEET_CATALOG)
    readme_row([(f"2. Column & Dropdown Reference (all {total_cols} columns)", "sec")] + [("", "sec")] * 4)
    readme_row([("Sheet", "hdr-req"), ("Column", "hdr-req"), ("Required", "hdr-req"), ("Allowed Values / Format", "hdr-req"), ("Purpose & Example", "hdr-req")])
    for idx_s, (s_name, _req, _desc, cols, _rows, _mr) in enumerate(SHEET_CATALOG):
        for r_i, col in enumerate(cols):
            st = "ce-even" if (idx_s + r_i) % 2 == 0 else "ce-odd"
            ex = f"{col.description} (e.g. {col.example})" if col.example else col.description
            readme_row([
                (s_name, st),
                (col.name, "ce-bold"),
                ("Yes" if col.required else "No", st),
                (col.allowed_or_format, st),
                (ex, st),
            ])
    tables.append("      </table:table>")

    # 2. Data sheets (targets, items, remediations, pi_sprints)
    for sheet_name, _req, _desc, cols, rows, max_row in SHEET_CATALOG:
        tables.append(f'      <table:table table:name="{sheet_name}" table:style-name="ta-vis">')
        for col in cols:
            tables.append(f'        <table:table-column table:style-name="co-{col.width}"/>')

        # Row 1: Headers inside <table:table-header-rows> + <office:annotation> hover comments
        tables.append("        <table:table-header-rows>")
        tables.append("          <table:table-row>")
        for col in cols:
            st = "hdr-req" if col.required else "hdr-opt"
            note_lines = "".join(f"<text:p>{_xml_esc(ln)}</text:p>" for ln in _header_note(col).splitlines())
            tables.append(
                f'            <table:table-cell table:style-name="{st}" office:value-type="string">'
                f'<office:annotation>{note_lines}</office:annotation>'
                f'<text:p>{_xml_esc(col.name)}</text:p></table:table-cell>'
            )
        tables.append("          </table:table-row>")
        tables.append("        </table:table-header-rows>")

        # Sample rows
        for r_idx, row_vals in enumerate(rows):
            even = r_idx % 2 == 0
            tables.append("        <table:table-row>")
            for col_idx, col in enumerate(cols):
                raw_val = row_vals[col_idx]
                st = ("dt-even" if even else "dt-odd") if col.is_date else ("ce-even" if even else "ce-odd")
                val_name = _col_validation_name(col)
                tables.append(_odf_cell_xml(raw_val, col, style=st, val_name=val_name))
            tables.append("        </table:table-row>")

        # Empty template rows up to max_row carrying dropdown/validation bindings cleanly
        remaining = max_row - (1 + len(rows))
        if remaining > 0:
            tables.append(f'        <table:table-row table:number-rows-repeated="{remaining}">')
            for col in cols:
                val_name = _col_validation_name(col)
                val_attr = f' table:content-validation-name="{val_name}"' if val_name else ""
                st_attr = ' table:style-name="dt-blank"' if col.is_date else ""
                tables.append(f"          <table:table-cell{st_attr}{val_attr}/>")
            tables.append("        </table:table-row>")
        tables.append("      </table:table>")

    # 3. Hidden _lists reference sheet
    tables.append('      <table:table table:name="_lists" table:style-name="ta-hid">')
    list_cols = list(LISTS.keys())
    max_len = max(len(v) for v in LISTS.values())
    tables.append(f'        <table:table-column table:number-columns-repeated="{len(list_cols)}"/>')
    tables.append("        <table:table-row>")
    for k in list_cols:
        tables.append(f'          <table:table-cell office:value-type="string"><text:p>{_xml_esc(k)}</text:p></table:table-cell>')
    tables.append("        </table:table-row>")
    for r_i in range(max_len):
        tables.append("        <table:table-row>")
        for k in list_cols:
            vals = LISTS[k]
            if r_i < len(vals):
                tables.append(f'          <table:table-cell office:value-type="string"><text:p>{_xml_esc(vals[r_i])}</text:p></table:table-cell>')
            else:
                tables.append("          <table:table-cell/>")
        tables.append("        </table:table-row>")
    tables.append("      </table:table>")

    return "\n".join(styles), "\n".join(tables)


def _generate_ods_and_fods(ods_path: Path, fods_path: Path) -> None:
    auto_styles, tables_xml = _odf_automatic_styles_and_tables()
    validations_xml = _odf_validation_defs()
    ns = (
        'xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
        'xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" '
        'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" '
        'xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0" '
        'xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0" '
        'xmlns:number="urn:oasis:names:tc:opendocument:xmlns:datastyle:1.0" '
        'xmlns:of="urn:oasis:names:tc:opendocument:xmlns:of:1.2" '
        'xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0"'
    )

    # .fods (single-file XML)
    fods_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<office:document {ns} '
        'office:mimetype="application/vnd.oasis.opendocument.spreadsheet" '
        'office:version="1.2">\n'
        '  <office:meta>\n'
        '    <meta:generator>doxtr-secops template generator</meta:generator>\n'
        '  </office:meta>\n'
        '  <office:automatic-styles>\n'
        f'{auto_styles}\n'
        '  </office:automatic-styles>\n'
        '  <office:body>\n'
        '    <office:spreadsheet>\n'
        f'{validations_xml}\n'
        f'{tables_xml}\n'
        '    </office:spreadsheet>\n'
        '  </office:body>\n'
        '</office:document>\n'
    )
    fods_path.parent.mkdir(parents=True, exist_ok=True)
    fods_path.write_text(fods_xml, encoding="utf-8")

    # .ods (ODF 1.2 ZIP package with uncompressed mimetype first)
    content_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<office:document-content {ns} office:version="1.2">\n'
        '  <office:automatic-styles>\n'
        f'{auto_styles}\n'
        '  </office:automatic-styles>\n'
        '  <office:body>\n'
        '    <office:spreadsheet>\n'
        f'{validations_xml}\n'
        f'{tables_xml}\n'
        '    </office:spreadsheet>\n'
        '  </office:body>\n'
        '</office:document-content>\n'
    )
    styles_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<office:document-styles {ns} office:version="1.2">\n'
        '  <office:styles/>\n'
        '</office:document-styles>\n'
    )
    meta_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<office:document-meta {ns} office:version="1.2">\n'
        '  <office:meta>\n'
        '    <meta:generator>doxtr-secops template generator</meta:generator>\n'
        '  </office:meta>\n'
        '</office:document-meta>\n'
    )
    manifest_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.2">\n'
        '  <manifest:file-entry manifest:full-path="/" manifest:version="1.2" manifest:media-type="application/vnd.oasis.opendocument.spreadsheet"/>\n'
        '  <manifest:file-entry manifest:full-path="content.xml" manifest:media-type="text/xml"/>\n'
        '  <manifest:file-entry manifest:full-path="styles.xml" manifest:media-type="text/xml"/>\n'
        '  <manifest:file-entry manifest:full-path="meta.xml" manifest:media-type="text/xml"/>\n'
        '</manifest:manifest>\n'
    )

    def _add_zip_bytes(zf: zipfile.ZipFile, name: str, data: bytes, compress: int) -> None:
        info = zipfile.ZipInfo(filename=name, date_time=FIXED_ZIP_DT)
        info.compress_type = compress
        zf.writestr(info, data)

    ods_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ods_path, "w") as zf:
        _add_zip_bytes(zf, "mimetype", b"application/vnd.oasis.opendocument.spreadsheet", zipfile.ZIP_STORED)
        _add_zip_bytes(zf, "content.xml", content_xml.encode("utf-8"), zipfile.ZIP_DEFLATED)
        _add_zip_bytes(zf, "styles.xml", styles_xml.encode("utf-8"), zipfile.ZIP_DEFLATED)
        _add_zip_bytes(zf, "meta.xml", meta_xml.encode("utf-8"), zipfile.ZIP_DEFLATED)
        _add_zip_bytes(zf, "META-INF/manifest.xml", manifest_xml.encode("utf-8"), zipfile.ZIP_DEFLATED)


# ---------------------------------------------------------------------------
# Delimited (CSV / TSV) Generator + Zip Bundles
# ---------------------------------------------------------------------------
def _build_delimited_readme(ext: str) -> str:
    fmt_upper = ext.upper()
    sep_desc = "comma-separated (RFC-4180)" if ext == "csv" else "tab-separated (`\\t`)"
    folder_name = f"secops-template-{ext}"
    lines = [
        f"# doxtr-secops {fmt_upper} Starter Bundle",
        "",
        f"This directory contains ready-to-use {sep_desc} starter tables for `doxtr-secops`.",
        "All sample rows pass `doxtr_secops_strict = True` with zero warnings when `doxtr_secops_today = \"2026-10-20\"`.",
        "",
        "## Files in This Bundle",
        "",
        "| File | Required | What Goes Here & Primary Key |",
        "|---|---|---|",
    ]
    for s_name, s_req, s_desc, _cols, _rows, _mr in SHEET_CATALOG:
        lines.append(f"| `{s_name}.{ext}` | {s_req} | {s_desc} |")

    lines.extend([
        "",
        "## Quick Start in Sphinx (`conf.py`)",
        "",
        "```python",
        'extensions = ["doxtr_roadmap", "doxtr_secops"]',
        "",
        f'doxtr_secops_source = "{folder_name}"',
        'doxtr_secops_today = "2026-10-20"  # omit in live CI to use build date',
        "doxtr_secops_period_calendars = {",
        f'    "secops-pi": {{"file": "{folder_name}/pi_sprints.{ext}", "section": "PI"}},',
        f'    "secops-sprint": {{"file": "{folder_name}/pi_sprints.{ext}", "section": "Sprint"}},',
        "}",
        "```",
        "",
        "And render a view in any `.rst` page:",
        "",
        "```rst",
        ".. secops-view:: Security Posture",
        f"   :source: {folder_name}",
        "   :view: table",
        "   :group-by: team",
        "```",
        "",
    ])
    if ext == "tsv":
        lines.extend([
            "## TSV Notes",
            "",
            "- Fields are delimited by literal Tab characters (`\\t`). Avoid raw tabs inside cell values.",
            "- `load_secops_tables()` detects `.tsv` automatically inside a directory (`targets.tsv`, `items.tsv`, `remediations.tsv`).",
            "",
        ])
    else:
        lines.extend([
            "## CSV Quoting Notes",
            "",
            "- Wrap any field containing commas in double quotes (`\"...\"`). Prefer `;` inside `components` (`nginx:1.25.3;openssl:3.2.1`) and `tags` to avoid extra quoting.",
            "",
        ])

    for s_name, s_req, s_desc, cols, _rows, _mr in SHEET_CATALOG:
        lines.extend([
            f"## `{s_name}.{ext}` Columns ({s_req})",
            "",
            s_desc,
            "",
            "| Column | Required | Allowed Values / Format | Description | Example |",
            "|---|---|---|---|---|",
        ])
        for col in cols:
            req_s = "**Yes**" if col.required else "No"
            fmt_s = col.allowed_or_format.replace("|", "\\|")
            desc_s = col.description.replace("|", "\\|")
            ex_s = col.example.replace("|", "\\|") if col.example else ""
            lines.append(f"| `{col.name}` | {req_s} | {fmt_s} | {desc_s} | `{ex_s}` |" if ex_s else f"| `{col.name}` | {req_s} | {fmt_s} | {desc_s} | |")
        lines.append("")

    return "\n".join(lines)


def _generate_delimited_bundle(ext: str, delimiter: str) -> None:
    sub_dir = OUT_DIR / ext
    sub_dir.mkdir(parents=True, exist_ok=True)
    zip_path = OUT_DIR / f"secops-template-{ext}.zip"
    top_folder = f"secops-template-{ext}"

    readme_path = sub_dir / "README.md"
    readme_path.write_text(_build_delimited_readme(ext), encoding="utf-8")

    created_files: List[Path] = [readme_path]
    for s_name, _req, _desc, cols, rows, _mr in SHEET_CATALOG:
        f_path = sub_dir / f"{s_name}.{ext}"
        with f_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh, delimiter=delimiter, lineterminator="\n")
            writer.writerow([col.name for col in cols])
            for r in rows:
                writer.writerow(r)
        created_files.append(f_path)

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp in created_files:
            arcname = f"{top_folder}/{fp.name}"
            info = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_DT)
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, fp.read_bytes())


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    _generate_xlsx(OUT_DIR / "secops-template.xlsx")
    _generate_ods_and_fods(OUT_DIR / "secops-template.ods", OUT_DIR / "secops-template.fods")
    _generate_delimited_bundle("csv", ",")
    _generate_delimited_bundle("tsv", "\t")
    print("Generated all starter templates in:", OUT_DIR)
    for p in sorted(OUT_DIR.rglob("*")):
        if p.is_file():
            print(f"  {p.relative_to(OUT_DIR)} ({p.stat().st_size} B)")


if __name__ == "__main__":
    main()
