# E73 - LAB technician account and access verification (D13)
Created 2026-12-09 19:28 ET (00:28 UTC) by admin, as requested in Block B01.

| Attribute | Value |
|---|---|
| User ID | lab.tech01 |
| Name | Sage Wexford (fictional) |
| Email | sage.wexford@example.com (reserved domain) |
| Employee number | LAB-TECH-0001 |
| Title | IT Service Desk Technician (Tier 1) |
| Company | Northstar Technologies - LAB |
| Password | not set (access tested by impersonation only) |
| Notification | Disable |
| Direct roles | itil only (not an elevated-privilege role); 48 effective roles via inheritance, none admin-type (admin, security_admin, user_admin, impersonator, maint absent) |
| Groups | LAB Tier 1 Service Desk (assigned); Conditional Script Writer (added by the platform, see M2-X2) |
| Emails generated | 0 (a notification device "Primary email device" was created automatically) |

## Access test (controlled impersonation, 19:29-19:30 ET)
Started with the platform impersonation endpoint, all checks read-only, then returned to admin (confirmed session user = admin).

| Test as lab.tech01 | Result | Expected |
|---|---|---|
| Session user | lab.tech01 (Sage Wexford) | yes |
| Tier 1 queue (active, LAB Tier 1 Service Desk) | 200, 14 records | yes |
| All LAB incidents | 200, 40 | itil reads all incidents |
| Read single incident | 200 | yes |
| LAB CIs (cmdb_read) | 200, 122 | yes |
| Draft LAB knowledge articles | 403 Insufficient rights | Drafts are hidden from itil; the KB exercise needs the author / KB owner |
| Business rules (sys_script) | 403 User Not Authorized | denied |
| System properties | 200, 0 rows | hidden by ACL |
| Records changed by lab.tech01 | 0 audit entries, 0 updates, 0 inserts | none |

## Observation M2-X2 - automatic "Conditional Script Writer" membership
Within 12 seconds of creation, user "system" added lab.tech01 to the Non-Assignable group "Conditional Script Writer" (role snc_required_script_writer_permission; 96 members). The group description states that new members are added automatically by the auto-provisioning job when scripting governance has not been configured. The technician does not need script-writing permission (least privilege). Remediation approved and attempted 19:43 ET; blocked by the platform - see E75 (M2-X2 Least-Privilege Access Remediation).

Screenshots: screenshots/milestone-2/E73a_technician_direct_roles_itil_only.jpg, E73b_technician_group_memberships.jpg, E73c_impersonated_technician_tier1_queue.jpg
