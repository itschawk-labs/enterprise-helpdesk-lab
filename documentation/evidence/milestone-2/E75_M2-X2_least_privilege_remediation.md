# E75 - M2-X2: Least-Privilege Access Remediation (D13)
Approved by user 2026-12-09 19:42 ET: remove only the Conditional Script Writer membership automatically assigned to lab.tech01.
Executed 19:43-19:47 ET. Outcome: **remediation blocked by an active platform control; membership re-created automatically. Open.**

## Before (19:43 ET)
| Item | Value |
|---|---|
| Memberships | LAB Tier 1 Service Desk (created by admin); Conditional Script Writer (created by system, 00:28:26 UTC, same second as the account) |
| Effective roles | 48 (itil direct; all others inherited) |
| Script-writing role | snc_required_script_writer_permission, inherited; LAB Tier 1 Service Desk grants no roles, so the Conditional Script Writer group is its only source |
| Role purpose | "Prevents users from being blocked access to script and script-like fields across the platform" (prerequisite to writing scripts under scripting governance); not an elevated-privilege role |
| Necessity for Tier 1 work | Not required: queue reads, incident updates, work notes and CI lookups are covered by itil; Tier 1 technicians do not author scripts or conditions |
| Instance totals | sys_user_grmember 186; Conditional Script Writer members 96; LAB Tier 1 members 1; sys_user_has_role 5383 |
| Governance configuration | glide.security.scripting_governance.enabled = true; scheduled job "Update Users in Conditional Script Writer Group" active (weekly, next 2026-12-14 03:00 instance time); "Add Users To Conditional Script Writer Group" disabled |

## Action
- Verified the target record belonged to lab.tech01 and Conditional Script Writer, then deleted only that sys_user_grmember record (HTTP 204, 00:44:29 UTC). sys_audit_delete logged one deletion by admin at 00:44:32 UTC.
- Platform message on the next page: "Removing Role snc_required_script_writer_permission from lab.tech01".

## After (19:44-19:47 ET)
| Check | Result |
|---|---|
| Membership | **Re-created** by user "system" at 00:44:32 UTC (new record, same second as the delete) |
| Cause | After business rule "Contextual Writer Group Management" on sys_user_grmember (runs on insert, update and delete; condition tied to scripting governance) re-applies Conditional Script Writer membership while governance is enabled |
| itil retained | Yes (direct) |
| LAB Tier 1 Service Desk membership | Yes |
| Script-writing permission effective | **Yes** (g_user.hasRoleExactly('snc_required_script_writer_permission') = true as lab.tech01) |
| Incident read (as lab.tech01) | Tier 1 queue 200 / 14; LAB incidents 200 / 40 |
| Incident update permission (as lab.tech01, nothing saved) | INC0010001 form: Update and Resolve actions present; work notes, state, short description and assigned to rendered editable (not disabled, not read-only) |
| Admin role | No |
| Records changed during test | none (0 audit entries by lab.tech01; INC0010001 unchanged; LAB incidents 40 New, 0 assigned) |
| Unrelated changes since 19:43 ET | 0 other memberships, 0 other role records, 0 groups, 0 other users; totals unchanged (186 / 96 / 5383); email send-ready 391 |
| Retry | Not attempted (would loop; further removal requires a global control change) |

## Assessment
Least privilege cannot be enforced for lab.tech01 while scripting governance remains configured to auto-maintain Conditional Script Writer membership. Removing the membership durably would require disabling or reconfiguring a global security control (the business rule, the governance property or the governance group configuration), which is outside the approved scope and the "do not disable security controls" constraint.
Residual risk: low for a lab technician (role is not elevated; itil ACLs still govern record access), but it is a documented deviation from least privilege.
Re-check after 2026-12-14 03:00 instance time (weekly membership job). Time-zone note (added 2026-12-09): that is the admin's Pacific display; the job runs at 2026-12-14 11:00 UTC = 06:00 ET. Recheck scheduled for 09:07 ET.

Screenshots: screenshots/milestone-2/E75a_before_memberships_conditional_script_writer.jpg, E75b_before_roles_itil_and_inherited_script_writer.jpg, E75c_after_membership_readded_by_platform.jpg, E75d_after_delete_audit_single_removal.jpg
