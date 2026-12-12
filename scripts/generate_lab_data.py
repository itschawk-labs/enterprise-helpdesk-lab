#!/usr/bin/env python3
"""
Enterprise IT Service Desk Laboratory - Milestone 1 synthetic data generator.

Generates the six CSV datasets for Northstar Technologies - LAB, validates them,
and writes an import manifest and a data validation report.

Usage (from the repository root):
    python scripts/generate_lab_data.py            # generate + validate
    python scripts/generate_lab_data.py --validate # validate existing files only

Standard library only. Output is deterministic (fixed seed), so re-running
produces byte-identical files and stable identifiers for re-imports.
All people, phone numbers, addresses and devices are fictional:
  - email: @example.com (RFC 2606 reserved domain)
  - phone: 555-01xx (fictional-use range)
  - IP:    RFC 1918 private ranges
  - MAC:   locally administered addresses (02:xx:...)
"""
import argparse
import csv
import datetime
import hashlib
import ipaddress
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "documentation"
SEED = 20261209
COMPANY = "Northstar Technologies - LAB"

DEPARTMENTS = ["LAB Human Resources", "LAB Finance", "LAB Engineering",
               "LAB Operations", "LAB Administration"]
GROUPS = ["LAB Tier 1 Service Desk", "LAB Tier 2 Technical Support",
          "LAB Network Operations", "LAB Identity and Access Management",
          "LAB Security Operations", "LAB Systems Administration"]
CI_CLASSES = ["cmdb_ci_win_server", "cmdb_ci_linux_server", "cmdb_ci_ip_router",
              "cmdb_ci_ip_switch", "cmdb_ci_ip_firewall", "cmdb_ci_storage_server"]
CATEGORIES = {
    "software": ["os", "email"],
    "hardware": [],
    "network": ["dns", "vpn", "wireless", "dhcp", "ip address"],
    "password_reset": [],
    "inquiry": ["antivirus", "email", "internal application"],
    "database": [],
}
CONTACT_TYPES = ["phone", "email", "self-service", "walk-in", "chat"]
# Exact catalog item names verified active and orderable in the instance on 2026-12-09.
# Note the keyboard item name contains TWO spaces between "and" and "mouse".
CATALOG_ITEMS = ["Standard Laptop", "Install Software", "Loaner Laptop",
                 "Wireless keyboard and  mouse"]
EXISTING_MANUFACTURERS = ["Dell Inc.", "Cisco", "Hewlett-Packard"]

# Records created during configuration testing; generated data must never reuse them.
PILOT = {
    "employee_number": {"LAB-EMP-0000"},
    "user_name": {"lab.pilot.user", "lab.guard.test"},
    "email": {"pilot.user@example.com"},
    "ci_name": {"LAB-WS-0000", "LAB-SRV-0000"},
    "asset_tag": {"LAB-PC-0000"},
    "serial_number": {"LABSN-PC-0000", "LABSN-SRV-0000"},
    "ci_id": {"LAB-CI-0000"},
    "ip_address": {"10.20.0.10", "10.10.0.10"},
}

HEADERS = {
    "lab_users.csv": ["employee_number", "user_name", "first_name", "last_name", "email",
                      "title", "department", "company", "phone", "manager_user_name", "active"],
    "lab_computers.csv": ["asset_tag", "name", "serial_number", "manufacturer", "model_number",
                          "os", "os_version", "cpu_type", "ram_mb", "disk_space_gb",
                          "ip_address", "mac_address", "assigned_to_user_name", "department",
                          "company", "install_status"],
    "lab_infrastructure_cis.csv": ["ci_id", "ci_class", "name", "serial_number", "ip_address",
                                   "mac_address", "manufacturer", "model_number", "os",
                                   "os_version", "short_description", "support_group",
                                   "company", "install_status"],
    "lab_incidents.csv": ["lab_id", "caller_user_name", "short_description", "description",
                          "category", "subcategory", "impact", "urgency", "contact_type",
                          "assignment_group", "cmdb_ci_name", "company", "scenario"],
    "lab_kb_articles.csv": ["article_id", "short_description", "text", "knowledge_base",
                            "workflow_state", "author_user_name", "meta"],
    "lab_service_requests.csv": ["request_id", "catalog_item", "requested_for_user_name",
                                 "quantity", "notes"],
}
EXPECTED_COUNTS = {"lab_users.csv": 100, "lab_computers.csv": 100,
                   "lab_infrastructure_cis.csv": 20, "lab_incidents.csv": 40,
                   "lab_kb_articles.csv": 10, "lab_service_requests.csv": 15}
# Maximum lengths of the ServiceNow staging-table columns (u_lab_*_import).
MAX_LEN = {
    "lab_users.csv": {"phone": 40, "active": 10, "_default": 100},
    "lab_computers.csv": {"asset_tag": 40, "ram_mb": 20, "disk_space_gb": 20, "ip_address": 40,
                          "mac_address": 40, "install_status": 10, "_default": 100},
    "lab_infrastructure_cis.csv": {"ci_id": 40, "ci_class": 80, "ip_address": 40,
                                   "mac_address": 40, "short_description": 255,
                                   "install_status": 10, "_default": 100},
    "lab_incidents.csv": {"lab_id": 40, "short_description": 160, "description": 4000,
                          "category": 40, "subcategory": 40, "impact": 5, "urgency": 5,
                          "contact_type": 40, "scenario": 40, "_default": 100},
    "lab_kb_articles.csv": {"article_id": 40, "short_description": 160, "text": 65000,
                            "knowledge_base": 100, "workflow_state": 40, "meta": 500,
                            "_default": 100},
    "lab_service_requests.csv": {"_default": 4000},  # not staged; ordered through the catalog
}

FIRST_NAMES = ["Avery", "Blake", "Camden", "Dara", "Ellis", "Finley", "Greer", "Harlow",
               "Indigo", "Jules", "Kendry", "Linden", "Marlo", "Nyle", "Orrin", "Perrin",
               "Quill", "Rowan", "Sable", "Tamsin", "Umber", "Vesper", "Wren", "Yarrow",
               "Zephyr"]
LAST_NAMES = ["Ashcombe", "Brightwater", "Coldridge", "Dunmore", "Everhart", "Fallowmere",
              "Greystone", "Hollowell", "Ironwood", "Juniperlane", "Kestrelby", "Larkspur",
              "Mossgrove", "Northwick", "Oakhaven", "Pinecrest", "Quarrington", "Ravensby",
              "Stillwater", "Thornfield"]

TITLES = {
    "LAB Human Resources": ("Director of Human Resources", "HR Manager",
                            ["HR Generalist", "Recruiter", "Benefits Specialist",
                             "HR Coordinator", "Payroll Specialist"]),
    "LAB Finance": ("Director of Finance", "Finance Manager",
                    ["Financial Analyst", "Accountant", "Accounts Payable Specialist",
                     "Accounts Receivable Specialist", "Budget Analyst"]),
    "LAB Engineering": ("Director of Engineering", "Engineering Manager",
                        ["Software Engineer", "QA Engineer", "DevOps Engineer",
                         "Systems Engineer", "Data Engineer"]),
    "LAB Operations": ("Director of Operations", "Operations Manager",
                       ["Operations Analyst", "Logistics Coordinator", "Facilities Specialist",
                        "Procurement Specialist", "Project Coordinator"]),
    "LAB Administration": ("Director of Administration", "Office Manager",
                           ["Administrative Assistant", "Executive Assistant",
                            "Records Coordinator", "Receptionist", "Compliance Analyst"]),
}


# --------------------------------------------------------------------------- generation
def gen_users(rng):
    """100 users, 20 per department: 1 director, 2 managers, 17 staff.
    Rows are ordered directors -> managers -> staff, so every manager precedes reports."""
    pairs = [(f, l) for l in LAST_NAMES for f in FIRST_NAMES]
    rng.shuffle(pairs)
    names = iter(pairs)
    plan = []
    for d in DEPARTMENTS:
        plan.append((0, d))
    for d in DEPARTMENTS:
        plan += [(1, d), (1, d)]
    for d in DEPARTMENTS:
        plan += [(2, d)] * 17
    users, directors, managers = [], {}, {d: [] for d in DEPARTMENTS}
    for i, (level, dept) in enumerate(plan, start=1):
        first, last = next(names)
        uname = f"lab.{first.lower()}.{last.lower()}"
        director_t, manager_t, staff_t = TITLES[dept]
        if level == 0:
            title, mgr = director_t, ""
            directors[dept] = uname
        elif level == 1:
            title, mgr = manager_t, directors[dept]
            managers[dept].append(uname)
        else:
            title = staff_t[(i - 1) % len(staff_t)]
            mgr = managers[dept][i % 2]
        users.append({
            "employee_number": f"LAB-EMP-{i:04d}",
            "user_name": uname,
            "first_name": first,
            "last_name": last,
            "email": f"{first.lower()}.{last.lower()}@example.com",
            "title": title,
            "department": dept,
            "company": COMPANY,
            # 555-0101..555-0199 then 555-0100 is avoided (pilot); user 100 uses another area code
            "phone": f"207-555-01{i:02d}" if i < 100 else "617-555-0100",
            "manager_user_name": mgr,
            "active": "true",
        })
    return users


def gen_computers(rng, users):
    models = {"LAB Engineering": ("Precision 3680 Tower", "Intel Core i7-14700", 32768, 1024),
              "LAB Operations": ("Latitude 7450", "Intel Core Ultra 7 165U", 16384, 512),
              "LAB Finance": ("OptiPlex 7020 Micro", "Intel Core i5-14500T", 16384, 512),
              "LAB Human Resources": ("Latitude 5450", "Intel Core Ultra 5 135U", 16384, 512),
              "LAB Administration": ("OptiPlex 7020 Micro", "Intel Core i5-14500T", 16384, 512)}
    versions = ["11 Enterprise 23H2 (build 22631)", "11 Enterprise 24H2 (build 26100)"]
    rows = []
    for i, u in enumerate(users, start=1):
        model, cpu, ram, disk = models[u["department"]]
        rows.append({
            "asset_tag": f"LAB-PC-{i:04d}",
            "name": f"LAB-WS-{i:04d}",
            "serial_number": f"LABSN-PC-{i:04d}",
            "manufacturer": "Dell Inc.",
            "model_number": model,
            "os": "Windows",
            "os_version": versions[1] if rng.random() < 0.35 else versions[0],
            "cpu_type": cpu,
            "ram_mb": str(ram),
            "disk_space_gb": str(disk),
            "ip_address": f"10.20.1.{10 + i}",
            "mac_address": f"02:4C:41:42:01:{i:02X}",
            "assigned_to_user_name": u["user_name"],
            "department": u["department"],
            "company": COMPANY,
            "install_status": "1",
        })
    return rows


def gen_infra():
    win = "Windows"
    rhel = "Linux Red Hat"
    spec = [
        # class, name, ip, manufacturer, model, os, os_version, description, support group
        ("cmdb_ci_win_server", "LAB-SRV-DC01", "10.10.1.11", "Dell Inc.", "PowerEdge R660", win, "Server 2022 Datacenter (build 20348)", "Primary domain controller, AD DS and internal DNS", "LAB Identity and Access Management"),
        ("cmdb_ci_win_server", "LAB-SRV-DC02", "10.10.1.12", "Dell Inc.", "PowerEdge R660", win, "Server 2022 Datacenter (build 20348)", "Secondary domain controller, AD DS and internal DNS", "LAB Identity and Access Management"),
        ("cmdb_ci_win_server", "LAB-SRV-DHCP01", "10.10.1.13", "Dell Inc.", "PowerEdge R450", win, "Server 2022 Standard (build 20348)", "DHCP server for user and device VLANs", "LAB Network Operations"),
        ("cmdb_ci_win_server", "LAB-SRV-FS01", "10.10.1.14", "Dell Inc.", "PowerEdge R760", win, "Server 2022 Standard (build 20348)", "Departmental file shares and home folders", "LAB Systems Administration"),
        ("cmdb_ci_win_server", "LAB-SRV-APP01", "10.10.1.15", "Dell Inc.", "PowerEdge R660", win, "Server 2025 Standard (build 26100)", "Line-of-business application server (Northstar Portal)", "LAB Systems Administration"),
        ("cmdb_ci_win_server", "LAB-SRV-SQL01", "10.10.1.16", "Dell Inc.", "PowerEdge R760", win, "Server 2022 Standard (build 20348)", "SQL Server database host for business applications", "LAB Systems Administration"),
        ("cmdb_ci_linux_server", "LAB-SRV-WEB01", "10.10.1.21", "Dell Inc.", "PowerEdge R450", rhel, "Red Hat Enterprise Linux 9.4", "Intranet web server node 1", "LAB Systems Administration"),
        ("cmdb_ci_linux_server", "LAB-SRV-WEB02", "10.10.1.22", "Dell Inc.", "PowerEdge R450", rhel, "Red Hat Enterprise Linux 9.4", "Intranet web server node 2", "LAB Systems Administration"),
        ("cmdb_ci_linux_server", "LAB-SRV-SIEM01", "10.10.1.23", "Dell Inc.", "PowerEdge R760", rhel, "Red Hat Enterprise Linux 9.4", "Security log collection and SIEM", "LAB Security Operations"),
        ("cmdb_ci_linux_server", "LAB-SRV-MON01", "10.10.1.24", "Dell Inc.", "PowerEdge R450", rhel, "Red Hat Enterprise Linux 9.4", "Infrastructure monitoring and alerting", "LAB Systems Administration"),
        ("cmdb_ci_ip_router", "LAB-RTR-CORE01", "10.0.0.1", "Cisco", "ISR 4451", "", "", "Core router for headquarters campus", "LAB Network Operations"),
        ("cmdb_ci_ip_router", "LAB-RTR-WAN01", "10.0.0.2", "Cisco", "Catalyst 8300", "", "", "WAN edge router for branch connectivity", "LAB Network Operations"),
        ("cmdb_ci_ip_switch", "LAB-SW-CORE01", "10.0.0.11", "Cisco", "Catalyst 9500", "", "", "Core distribution switch", "LAB Network Operations"),
        ("cmdb_ci_ip_switch", "LAB-SW-ACC01", "10.0.0.21", "Cisco", "Catalyst 9300", "", "", "Access switch, floor 1", "LAB Network Operations"),
        ("cmdb_ci_ip_switch", "LAB-SW-ACC02", "10.0.0.22", "Cisco", "Catalyst 9300", "", "", "Access switch, floor 2", "LAB Network Operations"),
        ("cmdb_ci_ip_switch", "LAB-SW-ACC03", "10.0.0.23", "Cisco", "Catalyst 9300", "", "", "Access switch, floor 3", "LAB Network Operations"),
        ("cmdb_ci_ip_firewall", "LAB-FW-EDGE01", "10.0.0.254", "Cisco", "Secure Firewall 3110", "", "", "Internet edge firewall", "LAB Security Operations"),
        ("cmdb_ci_ip_firewall", "LAB-FW-VPN01", "10.0.0.253", "Cisco", "Secure Firewall 1150", "", "", "Remote access VPN gateway", "LAB Network Operations"),
        ("cmdb_ci_storage_server", "LAB-NAS-01", "10.10.2.11", "Hewlett-Packard", "StoreEasy 1670", "", "", "Network-attached storage for backups", "LAB Systems Administration"),
        ("cmdb_ci_storage_server", "LAB-NAS-02", "10.10.2.12", "Dell Inc.", "PowerStore 500T", "", "", "Primary storage array for virtual workloads", "LAB Systems Administration"),
    ]
    rows = []
    for i, (cls, name, ip, mfr, model, os_, osv, desc, grp) in enumerate(spec, start=1):
        rows.append({
            "ci_id": f"LAB-CI-{i:04d}",
            "ci_class": cls,
            "name": name,
            "serial_number": f"LABSN-CI-{i:04d}",
            "ip_address": ip,
            "mac_address": f"02:4C:41:42:02:{i:02X}",
            "manufacturer": mfr,
            "model_number": model,
            "os": os_,
            "os_version": osv,
            "short_description": desc,
            "support_group": grp,
            "company": COMPANY,
            "install_status": "1",
        })
    return rows


# (short_description, description, category, subcategory, impact, urgency, contact, group, ci_kind)
# ci_kind: "pc" = the caller's workstation, a CI name, or "" for none. Symptoms only; no resolutions.
STANDARD_INCIDENTS = [
    ("Unable to connect to VPN from home", "Remote access client reports that the connection attempt timed out. Home internet works for browsing. Started this morning.", "network", "vpn", 3, 2, "phone", "LAB Tier 1 Service Desk", "LAB-FW-VPN01"),
    ("VPN disconnects every few minutes", "The VPN session drops roughly every 5-10 minutes and must be re-established. Occurs on home Wi-Fi and on a mobile hotspot.", "network", "vpn", 3, 2, "chat", "LAB Network Operations", "LAB-FW-VPN01"),
    ("Cannot reach intranet site by name", "Browsing to the intranet by hostname fails with 'server not found'. Other websites load normally.", "network", "dns", 2, 2, "self-service", "LAB Tier 1 Service Desk", "pc"),
    ("Internal hostnames resolving slowly", "Several users on floor 2 report long delays before internal sites load. External sites are unaffected.", "network", "dns", 2, 2, "email", "LAB Network Operations", "LAB-SRV-DC01"),
    ("Laptop has no network after docking", "After connecting to the docking station the laptop shows 'No internet' and an address starting with 169.254.", "network", "dhcp", 3, 2, "walk-in", "LAB Tier 1 Service Desk", "pc"),
    ("Wi-Fi keeps dropping in conference room B", "Wireless connection drops repeatedly in conference room B during meetings. Wired connections in the room are fine.", "network", "wireless", 2, 3, "phone", "LAB Network Operations", "LAB-SW-ACC02"),
    ("IP address conflict warning on workstation", "Windows displays an IP address conflict warning and network access is intermittent.", "network", "ip address", 3, 2, "chat", "LAB Tier 2 Technical Support", "pc"),
    ("Account locked out after password change", "User changed their password yesterday and is now locked out each morning when signing in.", "password_reset", "", 3, 1, "phone", "LAB Identity and Access Management", ""),
    ("Forgot password, cannot sign in", "User returned from leave and cannot remember their password. Unable to sign in to the workstation.", "password_reset", "", 3, 2, "walk-in", "LAB Tier 1 Service Desk", ""),
    ("MFA prompts not arriving on phone", "Sign-in requests additional verification but no push notification arrives on the registered phone.", "password_reset", "", 3, 2, "phone", "LAB Identity and Access Management", ""),
    ("New phone, need MFA re-registered", "User replaced their mobile phone and can no longer approve sign-in requests.", "password_reset", "", 3, 3, "self-service", "LAB Identity and Access Management", ""),
    ("Windows update stuck at 'Working on updates'", "Workstation has shown 'Working on updates 0%' for over an hour after restart.", "software", "os", 3, 2, "phone", "LAB Tier 1 Service Desk", "pc"),
    ("Blue screen after latest update", "Workstation restarts with a stop error shortly after sign-in since the latest updates were installed.", "software", "os", 3, 1, "walk-in", "LAB Tier 2 Technical Support", "pc"),
    ("Start menu and search not responding", "Clicking Start or the search box does nothing. Restarting the workstation did not change the behaviour.", "software", "os", 3, 3, "chat", "LAB Tier 1 Service Desk", "pc"),
    ("Group Policy drive mappings missing", "Department shared drive mapping is missing after sign-in. Colleagues in the same department see it.", "software", "os", 3, 2, "email", "LAB Tier 2 Technical Support", "LAB-SRV-FS01"),
    ("Outlook stuck on 'Trying to connect'", "Desktop email client shows 'Trying to connect...' in the status bar. Webmail works.", "software", "email", 3, 2, "phone", "LAB Tier 1 Service Desk", "pc"),
    ("Shared mailbox not appearing", "A shared mailbox the user was given access to does not appear in the email client.", "software", "email", 3, 3, "self-service", "LAB Tier 1 Service Desk", ""),
    ("Email attachments blocked when sending", "Sending an email with a large PDF attachment returns an error that the message is too large.", "software", "email", 3, 3, "email", "LAB Tier 1 Service Desk", ""),
    ("Northstar Portal returns HTTP 500 error", "The internal Northstar Portal shows 'HTTP 500 Internal Server Error' for all users in Finance since 9 AM.", "inquiry", "internal application", 2, 1, "phone", "LAB Systems Administration", "LAB-SRV-APP01"),
    ("Northstar Portal login page loads very slowly", "The portal login page takes more than a minute to load. Other internal sites are normal.", "inquiry", "internal application", 2, 2, "email", "LAB Tier 2 Technical Support", "LAB-SRV-APP01"),
    ("Reporting application cannot connect to database", "The finance reporting tool shows 'Cannot open database' when running month-end reports.", "database", "", 2, 1, "phone", "LAB Systems Administration", "LAB-SRV-SQL01"),
    ("Intranet site unavailable", "The intranet home page times out for multiple users across departments.", "inquiry", "internal application", 1, 2, "phone", "LAB Systems Administration", "LAB-SRV-WEB01"),
    ("Cannot access department file share", "Opening the department share returns 'Access is denied'. The user could open it last week.", "software", "os", 3, 2, "chat", "LAB Tier 2 Technical Support", "LAB-SRV-FS01"),
    ("Second monitor not detected", "The external monitor shows 'No signal' when connected to the docking station.", "hardware", "", 3, 3, "walk-in", "LAB Tier 1 Service Desk", "pc"),
    ("Laptop battery drains within an hour", "Laptop battery goes from full to empty in under an hour of normal use.", "hardware", "", 3, 3, "self-service", "LAB Tier 1 Service Desk", "pc"),
    ("Workstation very slow to start", "Workstation takes more than ten minutes from power on to usable desktop.", "hardware", "", 3, 3, "phone", "LAB Tier 1 Service Desk", "pc"),
    ("Printer queue jobs not printing", "Print jobs to the floor 1 printer stay in the queue and never print.", "hardware", "", 2, 3, "chat", "LAB Tier 1 Service Desk", ""),
    ("Antivirus definitions out of date warning", "Windows Security reports that virus definitions are out of date and the update fails.", "inquiry", "antivirus", 3, 3, "self-service", "LAB Tier 1 Service Desk", "pc"),
    ("Backup job warnings on storage array", "Monitoring shows nightly backup jobs completing with warnings for the last three nights.", "hardware", "", 2, 3, "email", "LAB Systems Administration", "LAB-NAS-01"),
    ("Branch office cannot reach headquarters systems", "Users at the branch office cannot reach any headquarters application. Branch internet access works.", "network", "ip address", 1, 1, "phone", "LAB Network Operations", "LAB-RTR-WAN01"),
]

SECURITY_INCIDENTS = [
    ("Suspected phishing email reported", "User received an email asking them to confirm payroll details through an external link. User did not click the link and forwarded the message to the service desk.", "software", "email", 2, 2, "email", ""),
    ("User clicked link in suspicious email", "User clicked a link in an email that appeared to come from the CEO and entered their credentials on the page that opened.", "software", "email", 2, 1, "phone", "pc"),
    ("Unexpected MFA push requests", "User received several multi-factor approval requests they did not initiate within a few minutes. User denied all of them.", "password_reset", "", 2, 1, "phone", ""),
    ("Antivirus quarantined file on workstation", "Endpoint protection alert shows a file downloaded from the internet was detected and quarantined on the workstation.", "inquiry", "antivirus", 3, 2, "self-service", "pc"),
    ("Ransomware-style file renaming observed", "User reports files in their documents folder now have an unfamiliar extension and a text file asking for payment appeared.", "inquiry", "antivirus", 1, 1, "phone", "pc"),
    ("VPN sign-in from unusual location", "Security alert shows a successful VPN sign-in for the user from a country they have not travelled to.", "network", "vpn", 2, 1, "email", "LAB-FW-VPN01"),
    ("Suspicious DNS queries from workstation", "Monitoring flagged repeated DNS lookups from a workstation to randomly generated domain names.", "network", "dns", 2, 2, "email", "pc"),
    ("Repeated failed sign-ins on service account", "Logs show hundreds of failed sign-in attempts against an application service account over the last hour.", "password_reset", "", 2, 1, "email", "LAB-SRV-DC01"),
    ("Lost laptop reported", "User reports their company laptop was left on public transport this morning.", "hardware", "", 3, 1, "phone", "pc"),
    ("Firewall alert for outbound traffic to known bad address", "Edge firewall logged outbound connections from an internal address to an address on a threat intelligence blocklist.", "network", "ip address", 2, 1, "email", "LAB-FW-EDGE01"),
]


def gen_incidents(rng, users, computers):
    pc_of = {c["assigned_to_user_name"]: c["name"] for c in computers}
    staff = [u for u in users]
    callers = rng.sample(staff, 40)
    rows = []
    items = [(s, "standard") for s in STANDARD_INCIDENTS] + \
            [((sd, d, c, sc, im, ur, ct, "LAB Security Operations", ci), "security")
             for (sd, d, c, sc, im, ur, ct, ci) in SECURITY_INCIDENTS]
    for i, ((sd, desc, cat, sub, imp, urg, ct, grp, ci), scen) in enumerate(items, start=1):
        caller = callers[i - 1]
        ci_name = pc_of[caller["user_name"]] if ci == "pc" else ci
        rows.append({
            "lab_id": f"LAB-INC-{i:04d}",
            "caller_user_name": caller["user_name"],
            "short_description": sd,
            "description": desc,
            "category": cat,
            "subcategory": sub,
            "impact": str(imp),
            "urgency": str(urg),
            "contact_type": ct,
            "assignment_group": grp,
            "cmdb_ci_name": ci_name,
            "company": COMPANY,
            "scenario": scen,
        })
    return rows


def _html(intro, steps, escalate):
    li = "".join(f"<li>{s}</li>" for s in steps)
    return (f"<h2>Overview</h2><p>{intro}</p><h2>Procedure</h2><ol>{li}</ol>"
            f"<h2>Escalation</h2><p>{escalate}</p>")


KB = [
    ("LAB: Troubleshooting VPN connection failures",
     _html("Use this procedure when a user cannot establish or keep a remote access VPN connection.",
           ["Confirm the user has general internet access by opening a public website.",
            "Confirm the VPN client is the approved version and the user is entering their current network password.",
            "Ask the user to restart the VPN client, then retry the connection.",
            "If on Wi-Fi, try a wired connection or a mobile hotspot to rule out the local network.",
            "From PowerShell, run <code>Test-NetConnection &lt;vpn-gateway-name&gt; -Port 443</code> and record whether TcpTestSucceeded is True.",
            "Check the system clock; a time difference of more than a few minutes can cause certificate errors.",
            "Record any error code shown by the client in the incident work notes."],
           "Escalate to LAB Network Operations with the error code, test results and the time of the attempts."),
     "vpn, remote access, connection, timeout"),
    ("LAB: Resolving internal DNS name resolution problems",
     _html("Use this procedure when internal hostnames do not resolve or resolve slowly while internet sites work.",
           ["Run <code>ipconfig /all</code> and confirm the DNS servers are the internal domain controllers.",
            "Run <code>nslookup &lt;internal-hostname&gt;</code> and note the answering server and result.",
            "Clear the local resolver cache with <code>ipconfig /flushdns</code> and test again.",
            "If a VPN is connected, confirm the issue occurs both on and off VPN.",
            "Check whether other users on the same floor or subnet are affected."],
           "If several users are affected or nslookup fails against the domain controllers, escalate to LAB Network Operations."),
     "dns, nslookup, flushdns, name resolution"),
    ("LAB: Workstation receives a 169.254.x.x address (DHCP failure)",
     _html("An address in 169.254.0.0/16 (APIPA) means the workstation did not receive an address from DHCP.",
           ["Check the physical connection: cable seated, link lights on, or correct dock firmware.",
            "Run <code>ipconfig /release</code> followed by <code>ipconfig /renew</code>.",
            "Confirm the network adapter is enabled in Settings &gt; Network &amp; internet.",
            "Try another network port or cable to rule out a faulty port.",
            "Note the switch port or wall jack number if the problem persists."],
           "Escalate to LAB Network Operations with the jack number and adapter details if renewal still fails."),
     "dhcp, apipa, 169.254, no network"),
    ("LAB: Unlocking accounts and resetting passwords",
     _html("Use this procedure for account lockouts and forgotten passwords. Always verify identity first.",
           ["Verify the caller's identity using the approved verification questions before making any change.",
            "In Active Directory Users and Computers, check the account's lockout status.",
            "Unlock the account, or reset the password and select 'User must change password at next logon'.",
            "If lockouts repeat after a password change, ask the user to sign out of other devices and update saved passwords on mobile devices.",
            "Record the verification method used in the work notes. Never record the password."],
           "Escalate repeated or unexplained lockouts to LAB Identity and Access Management."),
     "password, lockout, unlock, reset"),
    ("LAB: Re-registering multi-factor authentication",
     _html("Use this procedure when a user has a new phone or no longer receives MFA prompts.",
           ["Verify the caller's identity using the approved verification process.",
            "Confirm the authenticator app is installed and notifications are allowed on the phone.",
            "Check that the phone's date and time are set automatically.",
            "Following the identity team's procedure, require the user to re-register their authentication methods.",
            "Have the user complete registration and test a sign-in while still on the call."],
           "If the user reports prompts they did not initiate, treat it as a security incident and route it to LAB Security Operations."),
     "mfa, multi-factor, authenticator, push"),
    ("LAB: Windows Update stuck or failing",
     _html("Use this procedure when updates hang or repeatedly fail to install.",
           ["Allow at least 30 minutes; large cumulative updates can be slow.",
            "Restart the workstation and check Settings &gt; Windows Update for error codes.",
            "Confirm at least 20 GB of free disk space on the system drive.",
            "Run the Windows Update troubleshooter from Settings &gt; System &gt; Troubleshoot.",
            "From an elevated prompt, run <code>DISM /Online /Cleanup-Image /RestoreHealth</code> followed by <code>sfc /scannow</code>.",
            "Record the error code in the incident."],
           "Escalate to LAB Tier 2 Technical Support if the same error persists after these steps."),
     "windows update, dism, sfc, patching"),
    ("LAB: Mapped drives missing after sign-in",
     _html("Use this procedure when department network drives do not appear.",
           ["Confirm the workstation is on the corporate network or connected to VPN.",
            "Run <code>gpupdate /force</code>, then sign out and sign back in.",
            "Run <code>gpresult /r</code> and confirm the expected Group Policy objects are applied.",
            "Test direct access to the share path from File Explorer.",
            "If access is denied, confirm the user's group membership with LAB Identity and Access Management."],
           "Escalate to LAB Tier 2 Technical Support if policy does not apply."),
     "gpupdate, group policy, mapped drive, file share"),
    ("LAB: Email client cannot connect",
     _html("Use this procedure when the desktop email client shows 'Disconnected' or 'Trying to connect'.",
           ["Check whether webmail works for the same account.",
            "Confirm the workstation has network access and the correct date and time.",
            "Close and reopen the email client; check whether it is in Offline mode.",
            "Create a new mail profile from Control Panel &gt; Mail if the problem persists.",
            "Note any error message text in the incident."],
           "Escalate to LAB Tier 2 Technical Support if several users are affected."),
     "outlook, email, disconnected, profile"),
    ("LAB: Recognising and reporting phishing",
     _html("Guidance for handling suspected phishing messages.",
           ["Do not click links, open attachments or reply to the message.",
            "Check for warning signs: unexpected urgency, mismatched sender address, requests for credentials or payment.",
            "Report the message using the approved reporting method, then delete it.",
            "If the user clicked a link or entered credentials, raise a security incident immediately and reset the password."],
           "Route all confirmed clicks or credential entries to LAB Security Operations as a priority incident."),
     "phishing, security, email, credentials"),
    ("LAB: Handling a lost or stolen device",
     _html("Use this procedure when a user reports a lost or stolen company device.",
           ["Record when and where the device was last seen and whether it was locked.",
            "Identify the device in the CMDB by the user's assigned workstation.",
            "Raise a security incident assigned to LAB Security Operations.",
            "Reset the user's password and sign the user out of active sessions per the identity team's procedure.",
            "Advise the user to report theft to local authorities if applicable."],
           "LAB Security Operations decides on remote lock or wipe actions."),
     "lost device, stolen laptop, security"),
]


def gen_kb(users):
    eng = [u for u in users if u["department"] in ("LAB Engineering", "LAB Operations")]
    rows = []
    for i, (title, text, meta) in enumerate(KB, start=1):
        rows.append({"article_id": f"LAB-KB-{i:03d}", "short_description": title, "text": text,
                     "knowledge_base": "IT", "workflow_state": "published",
                     "author_user_name": eng[i % len(eng)]["user_name"], "meta": meta})
    return rows


def gen_requests(rng, users):
    plan = [("Standard Laptop", "New hire equipment"), ("Standard Laptop", "Replacement for ageing device"),
            ("Standard Laptop", "New hire equipment"), ("Standard Laptop", "Role change requires laptop"),
            ("Install Software", "Requires PDF editing software for contract review"),
            ("Install Software", "Requires data analysis tool for monthly reporting"),
            ("Install Software", "Requires diagramming software for process documentation"),
            ("Install Software", "Requires project scheduling software"),
            ("Loaner Laptop", "Needed from next Monday for two weeks while device is repaired"),
            ("Loaner Laptop", "Needed for a one-week off-site training course"),
            ("Loaner Laptop", "Needed for three days for a client visit"),
            ("Wireless keyboard and  mouse", "Justification: ergonomic setup recommended for hot-desk area"),
            ("Wireless keyboard and  mouse", "Justification: current wired keyboard has failing keys"),
            ("Wireless keyboard and  mouse", "Justification: new hire workstation setup"),
            ("Wireless keyboard and  mouse", "Justification: docking station setup for hybrid work")]
    req_users = rng.sample(users[15:], 15)
    return [{"request_id": f"LAB-REQ-{i:03d}", "catalog_item": item,
             "requested_for_user_name": req_users[i - 1]["user_name"], "quantity": "1", "notes": note}
            for i, (item, note) in enumerate(plan, start=1)]


# --------------------------------------------------------------------------- validation
def read(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        header = next(r)
        rows = [dict(zip(header, row)) for row in r]
        return header, rows


def validate():
    checks = []

    def check(name, ok, detail=""):
        checks.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": detail})

    data = {}
    for fname, hdr in HEADERS.items():
        header, rows = read(fname)
        data[fname] = rows
        check(f"{fname}: exact headers", header == hdr, ",".join(header))
        check(f"{fname}: record count = {EXPECTED_COUNTS[fname]}", len(rows) == EXPECTED_COUNTS[fname], str(len(rows)))
        empty_hdr = [h for h in hdr if h]
        ragged = [i for i, r in enumerate(rows, 2) if len(r) != len(empty_hdr)]
        check(f"{fname}: no ragged rows", not ragged, str(ragged[:5]))
        lim = MAX_LEN[fname]
        over = [(i, k, len(v)) for i, r in enumerate(rows, 2) for k, v in r.items()
                if len(v) > lim.get(k, lim["_default"])]
        check(f"{fname}: values fit staging column lengths", not over, str(over[:5]))
        nonascii = [(i, k) for i, r in enumerate(rows, 2) for k, v in r.items() if not v.isascii()]
        check(f"{fname}: ASCII only", not nonascii, str(nonascii[:5]))
    total = sum(len(v) for v in data.values())
    check("Total records = 285", total == 285, str(total))

    U, C, I = data["lab_users.csv"], data["lab_computers.csv"], data["lab_infrastructure_cis.csv"]
    N, K, R = data["lab_incidents.csv"], data["lab_kb_articles.csv"], data["lab_service_requests.csv"]

    def unique(label, values):
        d = [v for v, n in Counter(values).items() if n > 1]
        check(f"Unique {label}", not d, str(d[:5]))

    unique("employee_number", [u["employee_number"] for u in U])
    unique("user_name", [u["user_name"] for u in U])
    unique("email", [u["email"] for u in U])
    unique("phone", [u["phone"] for u in U])
    unique("asset_tag", [c["asset_tag"] for c in C])
    unique("CI name (computers + infrastructure)", [c["name"] for c in C] + [c["name"] for c in I])
    unique("serial_number (computers + infrastructure)", [c["serial_number"] for c in C] + [c["serial_number"] for c in I])
    unique("ip_address (computers + infrastructure)", [c["ip_address"] for c in C] + [c["ip_address"] for c in I])
    unique("mac_address (computers + infrastructure)", [c["mac_address"] for c in C] + [c["mac_address"] for c in I])
    unique("ci_id", [c["ci_id"] for c in I])
    unique("lab_id", [n["lab_id"] for n in N])
    unique("KB article_id", [k["article_id"] for k in K])
    unique("KB title", [k["short_description"] for k in K])
    unique("request_id", [r["request_id"] for r in R])

    check("Employee IDs LAB-EMP-0001..0100", [u["employee_number"] for u in U] == [f"LAB-EMP-{i:04d}" for i in range(1, 101)])
    check("Usernames start with lab.", all(u["user_name"].startswith("lab.") for u in U))
    check("Emails use @example.com", all(re.fullmatch(r"[a-z.]+@example\.com", u["email"]) for u in U))
    check("Phones match NNN-555-01xx", all(re.fullmatch(r"\d{3}-555-01\d{2}", u["phone"]) for u in U))
    check("Users: company and active", all(u["company"] == COMPANY and u["active"] == "true" for u in U))
    check("Users: valid departments", all(u["department"] in DEPARTMENTS for u in U))
    dist = Counter(u["department"] for u in U)
    check("Users: distributed across all 5 departments", set(dist) == set(DEPARTMENTS), json.dumps(dist))
    seen, bad = set(), []
    for u in U:
        if u["manager_user_name"] and u["manager_user_name"] not in seen:
            bad.append(u["user_name"])
        seen.add(u["user_name"])
    check("Managers appear before direct reports", not bad, str(bad[:5]))
    unames = {u["user_name"] for u in U}

    check("Computers: LAB-PC/LAB-WS/LABSN-PC sequences 0001..0100",
          [c["asset_tag"] for c in C] == [f"LAB-PC-{i:04d}" for i in range(1, 101)]
          and [c["name"] for c in C] == [f"LAB-WS-{i:04d}" for i in range(1, 101)]
          and [c["serial_number"] for c in C] == [f"LABSN-PC-{i:04d}" for i in range(1, 101)])
    check("Computers: Dell Inc. / Windows / Windows 11 Enterprise / status 1",
          all(c["manufacturer"] == "Dell Inc." and c["os"] == "Windows" and c["os_version"].startswith("11 Enterprise")
              and c["install_status"] == "1" and c["company"] == COMPANY for c in C))
    assigned = [c["assigned_to_user_name"] for c in C]
    check("Computers: exactly one per employee", sorted(assigned) == sorted(unames))
    dept_of = {u["user_name"]: u["department"] for u in U}
    check("Computers: department matches assigned user", all(c["department"] == dept_of.get(c["assigned_to_user_name"]) for c in C))
    check("Computers: numeric RAM and disk", all(c["ram_mb"].isdigit() and c["disk_space_gb"].isdigit() for c in C))

    def private(ip):
        try:
            return ipaddress.ip_address(ip).is_private
        except ValueError:
            return False

    def local_mac(m):
        return bool(re.fullmatch(r"([0-9A-F]{2}:){5}[0-9A-F]{2}", m)) and (int(m[:2], 16) & 0b10) and not (int(m[:2], 16) & 0b1)

    check("All IPs are RFC 1918 private", all(private(x["ip_address"]) for x in C + I))
    check("All MACs are unicast, locally administered", all(local_mac(x["mac_address"]) for x in C + I))

    check("Infrastructure: classes in allowed list", all(c["ci_class"] in CI_CLASSES for c in I), json.dumps(Counter(c["ci_class"] for c in I)))
    check("Infrastructure: LAB-prefixed id/name/serial", all(c["ci_id"].startswith("LAB-CI-") and c["name"].startswith("LAB-") and c["serial_number"].startswith("LABSN-") for c in I))
    check("Infrastructure: valid support groups", all(c["support_group"] in GROUPS for c in I))
    check("Infrastructure: company and status 1", all(c["company"] == COMPANY and c["install_status"] == "1" for c in I))
    check("Manufacturers already exist in instance (no new companies created)", all(x["manufacturer"] in EXISTING_MANUFACTURERS for x in C + I))

    ci_names = {c["name"] for c in C} | {c["name"] for c in I}
    check("Incidents: LAB-INC-0001..0040", [n["lab_id"] for n in N] == [f"LAB-INC-{i:04d}" for i in range(1, 41)])
    check("Incidents: callers are generated employees", all(n["caller_user_name"] in unames for n in N))
    check("Incidents: CI names exist in generated CIs (or blank)", all(not n["cmdb_ci_name"] or n["cmdb_ci_name"] in ci_names for n in N))
    check("Incidents: category valid", all(n["category"] in CATEGORIES for n in N))
    check("Incidents: subcategory valid for category (or blank)", all(not n["subcategory"] or n["subcategory"] in CATEGORIES[n["category"]] for n in N))
    check("Incidents: impact and urgency integers 1-3", all(n["impact"] in ("1", "2", "3") and n["urgency"] in ("1", "2", "3") for n in N))
    check("Incidents: contact_type valid", all(n["contact_type"] in CONTACT_TYPES for n in N))
    check("Incidents: assignment group valid", all(n["assignment_group"] in GROUPS for n in N))
    sc = Counter(n["scenario"] for n in N)
    check("Incidents: 30 standard + 10 security", sc == Counter({"standard": 30, "security": 10}), json.dumps(sc))
    check("Incidents: security scenarios assigned to LAB Security Operations", all(n["assignment_group"] == "LAB Security Operations" for n in N if n["scenario"] == "security"))
    words = re.compile(r"\b(resolved|fixed|closed|resolution|work around|workaround applied)\b", re.I)
    check("Incidents: no resolution evidence in text", not any(words.search(n["short_description"] + " " + n["description"]) for n in N))

    check("KB: titles start with LAB:", all(k["short_description"].startswith("LAB:") for k in K))
    check("KB: knowledge base IT, published", all(k["knowledge_base"] == "IT" and k["workflow_state"] == "published" for k in K))
    check("KB: authors are generated employees", all(k["author_user_name"] in unames for k in K))
    check("KB: article body has a procedure", all("<ol>" in k["text"] for k in K))

    check("Requests: catalog items match verified names exactly", all(r["catalog_item"] in CATALOG_ITEMS for r in R), json.dumps(Counter(r["catalog_item"] for r in R)))
    check("Requests: requested_for are generated employees", all(r["requested_for_user_name"] in unames for r in R))
    check("Requests: quantity positive integer", all(r["quantity"].isdigit() and int(r["quantity"]) > 0 for r in R))
    check("Requests: keyboard orders carry the mandatory justification", all(r["notes"].startswith("Justification:") for r in R if r["catalog_item"] == CATALOG_ITEMS[3]))

    pilot_hits = []
    for fname, rows in data.items():
        for r in rows:
            for k, v in r.items():
                if any(v in s for s in PILOT.values()) and v:
                    pilot_hits.append((fname, k, v))
    check("Pilot records excluded (no pilot IDs, names, serials, IPs, users)", not pilot_hits, str(pilot_hits[:5]))
    blob = " ".join(v for rows in data.values() for r in rows for v in r.values())
    check("No credential-like content", not re.search(r"password\s*[:=]|api[_-]?key|token\s*[:=]|secret\s*[:=]", blob, re.I))
    check("No non-reserved email domains", not re.findall(r"@(?!example\.com\b)[a-z0-9.-]+\.[a-z]{2,}", blob, re.I))
    return checks, data


# --------------------------------------------------------------------------- outputs
def write_csv(name, rows):
    with open(DATA / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADERS[name], quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
        w.writeheader()
        w.writerows(rows)


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


IMPORT_PLAN = [
    ("lab_users.csv", "LAB User Import (u_lab_user_import)", "LAB User Transform", "sys_user", "user_name (coalesce)", "Run the transform twice if any manager lookup is skipped; rows are ordered managers-first so one pass should resolve all."),
    ("lab_computers.csv", "LAB Computer Import (u_lab_computer_import)", "LAB Computer Transform", "cmdb_ci_computer via IRE", "serial_number (Hardware identification rule)", "Requires users loaded first (assigned_to). Platform asset management will create hardware assets and may create 'Unknown' product models (see E49)."),
    ("lab_infrastructure_cis.csv", "LAB Infrastructure CI Import (u_lab_infra_ci_import)", "LAB Infrastructure CI Transform", "cmdb_ci_* classes via IRE", "serial_number (Hardware identification rule)", "Rows show 'Ignored' on success because IRE performs the write."),
    ("lab_incidents.csv", "LAB Incident Import (u_lab_incident_import)", "LAB Incident Transform", "incident", "correlation_id = lab_id", "Requires users and CIs loaded first. Existing LAB incidents are never overwritten on re-run."),
    ("lab_kb_articles.csv", "LAB Knowledge Import (u_lab_kb_import)", "LAB Knowledge Transform", "kb_knowledge", "short_description (coalesce)", "Requires users loaded first (author)."),
    ("lab_service_requests.csv", "Not imported", "Service Catalog order (normal request lifecycle)", "sc_request / sc_req_item", "request_id kept in request notes", "Do not load into request tables. Order through the catalog after approval."),
]


def write_manifest(checks):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    files = []
    for order, (fname, staging, tmap, target, key, note) in enumerate(IMPORT_PLAN, start=1):
        p = DATA / fname
        files.append({"upload_order": order, "file": f"data/{fname}", "records": EXPECTED_COUNTS[fname],
                      "bytes": p.stat().st_size, "sha256": sha256(p), "headers": HEADERS[fname],
                      "staging_table": staging, "transform_map": tmap, "target": target,
                      "unique_key": key, "notes": note})
    manifest = {"project": "Enterprise IT Service Desk Laboratory", "milestone": 1,
                "company": COMPANY, "generated": now, "generator": "scripts/generate_lab_data.py",
                "seed": SEED, "total_records": sum(EXPECTED_COUNTS.values()),
                "encoding": "UTF-8 (ASCII content), CRLF line endings, comma-delimited, RFC 4180 quoting",
                "validation": {"passed": sum(c["result"] == "PASS" for c in checks), "failed": sum(c["result"] == "FAIL" for c in checks)},
                "excluded_pilot_records": {k: sorted(v) for k, v in PILOT.items()},
                "files": files}
    (DATA / "import_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    lines = [f"# Import Manifest - Milestone 1", "", f"Generated {now} by `scripts/generate_lab_data.py` (seed {SEED}). Total records: {manifest['total_records']}.", "",
             "| Order | File | Records | Load into | Transform | Target | Unique key |", "|---|---|---|---|---|---|---|"]
    for f in files:
        lines.append(f"| {f['upload_order']} | `{f['file']}` | {f['records']} | {f['staging_table']} | {f['transform_map']} | {f['target']} | {f['unique_key']} |")
    lines += ["", "## Notes", ""] + [f"- **{f['file']}**: {f['notes']}" for f in files]
    lines += ["", "## Procedure (ServiceNow)", "",
              "1. System Import Sets > Load Data > Existing table > select the staging table > upload the CSV (header row 1).",
              "2. Review the loaded rows (count must match the Records column).",
              "3. Request approval, then run the transform from the import set's Transform link.",
              "4. Check the transform history: Errors must be 0. For CMDB files, success rows show Ignored.",
              "", "## SHA-256", ""] + [f"- `{f['file']}` {f['sha256']}" for f in files]
    (DATA / "IMPORT_MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_report(checks, data):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    passed = sum(c["result"] == "PASS" for c in checks)
    failed = len(checks) - passed
    U, N = data["lab_users.csv"], data["lab_incidents.csv"]
    lines = ["# Data Validation Report - Milestone 1", "",
             f"Generated {now}. Result: **{'PASS' if not failed else 'FAIL'}** ({passed} passed, {failed} failed).", "",
             "## Record counts", "", "| File | Records |", "|---|---|"]
    for fname in HEADERS:
        lines.append(f"| `data/{fname}` | {len(data[fname])} |")
    lines += [f"| **Total** | **{sum(len(v) for v in data.values())}** |", "",
              "## Distributions", "",
              f"- Users by department: {dict(Counter(u['department'] for u in U))}",
              f"- Users by level: 5 directors (no manager), 10 managers, 85 staff",
              f"- Incidents by category: {dict(Counter(n['category'] for n in N))}",
              f"- Incidents by group: {dict(Counter(n['assignment_group'] for n in N))}",
              f"- Incidents by scenario: {dict(Counter(n['scenario'] for n in N))}",
              f"- Incidents with a linked CI: {sum(1 for n in N if n['cmdb_ci_name'])} of {len(N)}", "",
              "## Checks", "", "| # | Check | Result | Detail |", "|---|---|---|---|"]
    for i, c in enumerate(checks, 1):
        lines.append(f"| {i} | {c['check']} | {c['result']} | {c['detail'].replace('|', '/')[:120]} |")
    lines += ["", "## Known considerations", "",
              "- `Wireless keyboard and  mouse` contains two spaces; this is the exact catalog item name in the instance.",
              "- Hardware, database and password_reset incidents have a blank subcategory, per the verified mapping list.",
              "- `os` uses existing instance choice values (Windows, Linux Red Hat); realistic versions are in `os_version`.",
              "- `model_number` is a text field; it does not set the CI's product model reference. Asset management may still create 'Unknown' models on import (evidence E49).",
              "- Network gear and storage rows intentionally leave `os`/`os_version` blank.",
              "- Incident descriptions contain symptoms only; no resolution notes, work notes or closure data.",
              ""]
    DOCS.mkdir(exist_ok=True)
    (DOCS / "DATA_VALIDATION_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return passed, failed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--validate", action="store_true", help="validate existing CSV files only")
    args = ap.parse_args()
    DATA.mkdir(exist_ok=True)
    if not args.validate:
        rng = random.Random(SEED)
        users = gen_users(rng)
        computers = gen_computers(rng, users)
        infra = gen_infra()
        incidents = gen_incidents(rng, users, computers)
        kb = gen_kb(users)
        requests = gen_requests(rng, users)
        for name, rows in [("lab_users.csv", users), ("lab_computers.csv", computers),
                           ("lab_infrastructure_cis.csv", infra), ("lab_incidents.csv", incidents),
                           ("lab_kb_articles.csv", kb), ("lab_service_requests.csv", requests)]:
            write_csv(name, rows)
    checks, data = validate()
    write_manifest(checks)
    passed, failed = write_report(checks, data)
    for c in checks:
        if c["result"] == "FAIL":
            print(f"FAIL  {c['check']}  {c['detail']}")
    print(f"{passed} checks passed, {failed} failed; {sum(len(v) for v in data.values())} records")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
