# Security findings and limitations

Consolidated register of every security-relevant finding and every known limitation recorded in Milestones 1-3. Severity is the project's own assessment for a single-user lab instance, not a vendor rating. Status as of 2026-12-10.

## 1. ServiceNow platform and configuration findings
| ID | Finding | Severity | Status | Evidence |
|---|---|---|---|---|
| M2-X2 | **Least privilege cannot be enforced for the technician.** Scripting governance auto-adds every new user to *Conditional Script Writer* (role `snc_required_script_writer_permission`). An approved removal was re-created by the platform in the same second by the business rule *Contextual Writer Group Management*. A durable fix needs a global security-control change, which was out of scope. | Low (role is not elevated; itil ACLs still govern records) | **Open** - recheck after the weekly membership job on 2026-12-14 | E73, E75 |
| E82 | **A new knowledge base is readable by everyone by default.** On creation the platform added *Any User* read and *has a role* contribute criteria; an ACME demo user could read the newly published LAB article. | Medium (silent over-exposure of internal knowledge) | Resolved for the LAB base by removing the two defaults; verified with LAB, ACME and role-holding users | E82 section 2 |
| M2-X4 | **Naming a KB manager grants roles automatically**: knowledge_manager (direct) plus knowledge, canvas_user, actsub_user, and the script-writer permission (M2-X2 pattern). | Low | Accepted risk by owner decision (the manager needs the role to approve publications); include in access reviews | E82, E86 |
| E86 | Demo IT knowledge base restricted to ACME users; LAB articles placed there were invisible to their audience. | Info (governance) | Resolved by a dedicated LAB base; demo base unchanged | E86 |
| E80-1 | **LAB Security Operations has no members**, so P2 security incidents (for example credentials entered on a phishing page) cannot be picked up; the P2 response SLA breached. | Medium (operational gap in a security path) | Open - recommendation: add a SOC analyst account with approval | E80 |
| E80-2 | The incident *Escalation* field is read-only to forms and the Table API; an edit is silently ignored, which can make a work note claim an escalation that never happened. | Low | Mitigated: correction note added; WF-02 is the governed path | E80, E84 |
| SLA-OBS-1 | Reassigning an incident and clearing *Assigned to* re-attaches a response SLA back-dated to the opened time, double-counting breaches. | Low (reporting accuracy) | Documented; practice: assign a named engineer in the same update | E84 |
| SLA-OBS-2 | LAB users have no time zone, so business-hour SLAs run on US/Pacific. | Info | Documented | E84 |
| M2-X1 | SLA breaches through ageing and system updates on P1 incidents before any work began. | Info | Documented as baseline | E70 |
| M2-X3 | Duplicate KB numbers between LAB and demo articles (for example KB0010002). | Info | Open, unchanged | E70 |
| E67-X1 | A demo data-lookup rule with run-on-update re-assigns *Inquiry/Help + Email* incidents to a demo user on any edit. | Low | Remediated for the affected record by recategorisation; rule unchanged | E67 |
| E69-X1 | Demo approval rule routes laptop requests over $1,000 to a demo approver. | Info | Preserved as native behaviour | E69 |
| WF-03-1 | Catalog fulfilment tasks route to the demo group *Procurement*. | Info | Preserved | E81 |
| E87 | 391 send-ready demo emails (to `example.com`) would become eligible to send if SMTP were enabled. | Low (latent) | Control: keep `glide.email.smtp.active` = false | E87 |

### Lessons from the security case (EX-05)
- Credentials typed into a phishing page are compromised regardless of endpoint health; a clean Defender scan does not reduce that risk.
- Tier 1 records facts and hands containment (password reset, session and token revocation, MFA review, mailbox-rule review, message trace and purge) to Security Operations; none of those steps was simulated as done.

## 2. Lab workstation observations (from the read-only toolkit, ACTUAL)
| Observation | Assessment |
|---|---|
| Daily account is a standard user, not a local administrator | Good practice |
| Defender real-time and tamper protection on, signatures current, no detections; all firewall profiles on; UAC on | Good baseline |
| Security log not readable from a standard session | Expected; lockout and logon evidence must come from an administrator |
| System drive at about 4 % free space; reboot pending | Would block feature/cumulative updates; flagged WARN |
| Workgroup device, no domain or Entra join; Windows Time service trigger-start | Expected for a home lab; Kerberos skew checks not applicable |
| Local password and lockout policy values, password dates and the stored-credential count | **Withheld from publication** (E83). Lockout threshold and duration (10 attempts / 10 minutes) are kept because E76 relies on them |

These describe the owner's workstation at a point in time, not the fictional callers' devices.

## 3. Repository and publication findings (Milestone 3 audit, E88)
| ID | Finding | Severity | Status |
|---|---|---|---|
| A-01 | Unsanitised diagnostic values (private IPs, local password policy and dates, credential count) in private commit `2c7e0a3` | High for publication | Contained: public candidate uses a new history; private history not rewritten by constraint |
| A-02 | Records claimed the history had been amended; it had not | High (accuracy) | Corrected in E83 and PROJECT_STATUS.md |
| A-03 | PDI hostname in 10 evidence files and the transform export | Medium | Redacted in the public candidate |
| A-04 | Real webmail domain in the guard-test description | Low | Redacted in the public candidate |
| A-05/A-06 | Owner name and profile folder name in text and two screenshots | Low | Kept intentionally for attribution |
| A-07 | OS build, patch level and Office build in diagnostics | Info | Kept; point-in-time |
| A-10 | Toolkit output folders were not git-ignored | Info | Fixed |
| A-11 | Toolkit keeps private IPv4 by design | Info | Documented; review before committing |

No passwords, tokens, keys or instance credentials were found anywhere in the tree or history.

## 4. Diagnostic toolkit limitations
See [scripts/diagnostics/README.md](../scripts/diagnostics/README.md#limitations-read-before-sharing-output): private IPv4 and some account values not redacted; one residual version-string false positive; results describe the local machine only; Security-log checks need elevation; not tested on domain-joined devices.

## 5. Evidence and project limitations
1. **AI execution.** ServiceNow work in Milestones 1 and 2 was executed by an AI assistant through the owner's browser session, with the owner's approval. The Milestone 2 reference run is not a record of the owner handling tickets (see the [README](../README.md#development-method-and-authorship)).
2. **Self-verification.** Live verification (M2 report section 8) and this audit were performed by the same AI assistant that did the work; there has been no independent review. Re-verification did find and correct three documentation errors in Milestone 2 and one false statement about history (A-02) in Milestone 3.
3. **Simulated infrastructure.** No directory, DNS zone, mail system, SIEM or caller devices exist. Steps that would need them are labelled SIMULATED and never claimed as performed.
4. **Exports are not update sets.** Configuration exports are JSON/CSV/JS from Table API reads; WF-01, WF-02 and the knowledge criteria are documented, not exported (TECHNICAL_GUIDE.md section 9).
5. **Screenshots** were taken in a narrow side panel at reduced zoom; some columns are cut off. Evidence files hold the complete values. The menu was not captured as rendered.
6. **Email proof** rests on the instance's own records; external relay logs are not available for a PDI (E87).
7. **Instance lifetime.** PDIs are reclaimed after a period of inactivity. The repository evidence remains valid, but live re-verification may become impossible.
8. **Provisional registers.** Deliverable IDs D12-D34 are this project's working register; the original D01-D30 register was not available for reconciliation.
9. **Infrastructure transform script hash.** E47 recorded SHA-256 values of the deployed guard scripts before Milestone 1. Four of five local copies still match; the Infrastructure CI script was intentionally changed in Milestone 1 (model lookup, E62) and its deployed hash was not re-recorded (E90).
