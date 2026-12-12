# Milestone 2 Exercise Plan - Operational Service Desk (Block B01)

**Company:** Northstar Technologies - LAB (fictional)  
**Prepared:** 2026-12-09  
**Status:** Environment ready; hands-on exercises not started  
**Roles:** Charles Hawkins performs every investigation and lifecycle action. Claude acts as coach and verifier: exercise briefs, hints on request, read-only verification of the resulting records and evidence capture. Claude does not work, advance, resolve or close tickets, approve requests or publish articles.

## 1. Environment

| Item | Value | Evidence |
|---|---|---|
| Baseline | 40 LAB incidents, all New and unassigned; queues 14/5/4/3/10/4; 72 SLA records, 12 breached through ageing | E70, E71 |
| Applicable SLAs | 9 of 14 incident SLA definitions (response P1-P5, resolution P1-P4) | E72 |
| Technician | lab.tech01 - Sage Wexford, role itil, member of LAB Tier 1 Service Desk (plus platform-maintained Conditional Script Writer, M2-X2) | E73, E75 |
| Interface (assumed) | Service Operations Workspace (`/now/sow/home`); classic forms via the LAB Service Desk menu as fallback | - |
| Outbound email | Disabled; LAB notifications isolated as send-ignored | E63 |

**Working as the technician:** sign in as admin, then use *Impersonate user* and choose Sage Wexford. End the impersonation when finished. lab.tech01 has no password by design.

**Known platform behaviours to keep in mind**
- Editing an incident categorised *Inquiry / Help + Email* re-triggers a demo assignment rule (E67-X1). None of the selected incidents uses that combination.
- Twelve SLAs have already breached through ageing (M2-X1). Record the SLA state you find; it is part of the exercise.
- Draft knowledge articles are not visible to the itil role (E73); the publication exercise runs as the article author.
- KB0010002 and KB0010004 have duplicate numbers with demo articles (M2-X3); refer to LAB articles by number and title.

## 2. Incident exercises

SLA states were captured at 19:30 ET on 2026-12-09 and will continue to age.

### EX-01 - Identity and authentication
| Field | Value |
|---|---|
| Incident | **INC0010009** |
| LAB identifier | LAB-INC-0009 |
| Short description | Forgot password, cannot sign in |
| Caller | Vesper Ironwood (lab.vesper.ironwood), LAB Administration |
| Configuration item | none recorded |
| Priority | 4 - Low (P4 response 8 h, P4 resolution 2 days) |
| Assignment group | LAB Tier 1 Service Desk |
| State | New |
| Contact type | Walk-in |

- **Skills to demonstrate:** caller identity verification before any credential action; account status triage (locked, disabled, expired); password-reset procedure; documenting verification without recording secrets; user communication.
- **Suggested tools:** ServiceNow user record for the caller; KB0010004 "LAB: Unlocking accounts and resetting passwords" (Draft reference); Active Directory Users and Computers / `Get-ADUser` (when the AD lab exists; otherwise document the intended checks as planned steps).
- **Evidence required:** screenshot of the incident when picked up (state, assignee); work notes showing the verification method used (never the password); communication to the caller; resolution notes in your own words; final state and the SLA record state.

### EX-02 - Network connectivity
| Field | Value |
|---|---|
| Incident | **INC0010003** |
| LAB identifier | LAB-INC-0003 |
| Short description | Cannot reach intranet site by name |
| Caller | Blake Everhart (lab.blake.everhart), LAB Administration |
| Configuration item | LAB-WS-0092 (Dell OptiPlex 7020 Micro, Windows 11 Enterprise) |
| Priority | 3 - Moderate (P3 response 4 h, P3 resolution 1 day) |
| Assignment group | LAB Tier 1 Service Desk |
| State | New |
| Category | Network / DNS |

- **Skills to demonstrate:** separating name-resolution faults from connectivity faults; scoping (one user vs. many); CI review; deciding when to escalate to LAB Network Operations.
- **Suggested tools:** `ipconfig /all`, `nslookup`, `Resolve-DnsName`, `ipconfig /flushdns`, `Test-NetConnection`, `ping`; CI record LAB-WS-0092 and the DNS servers LAB-SRV-DC01/DC02; KB0010002 "LAB: Resolving internal DNS name resolution problems".
- **Evidence required:** CI and related-incident review; command output from your own workstation where applicable, labelled as lab output; work notes with findings and reasoning; escalation or resolution decision with justification; SLA state.

### EX-03 - Windows endpoint
| Field | Value |
|---|---|
| Incident | **INC0010012** |
| LAB identifier | LAB-INC-0012 |
| Short description | Windows update stuck at 'Working on updates' |
| Caller | Quill Thornfield (lab.quill.thornfield), LAB Administration |
| Configuration item | LAB-WS-0095 (Dell OptiPlex 7020 Micro, Windows 11 Enterprise) |
| Priority | 4 - Low (P4 response 8 h, P4 resolution 2 days) |
| Assignment group | LAB Tier 1 Service Desk |
| State | New |
| Category | Software / Operating System |

- **Skills to demonstrate:** Windows Update troubleshooting sequence; checking disk space and OS version against the CI record; safe repair commands; knowing when to hand off to Tier 2.
- **Suggested tools:** Settings > Windows Update history; Event Viewer (System, WindowsUpdateClient); `Get-WindowsUpdateLog`; `DISM /Online /Cleanup-Image /RestoreHealth`; `sfc /scannow`; Sysinternals Process Explorer; KB0010006 "LAB: Windows Update stuck or failing".
- **Evidence required:** CI review (OS version recorded on LAB-WS-0095); diagnostic steps and observations in work notes; screenshots of any tool output you collect yourself; resolution or escalation to LAB Tier 2 Technical Support with handover notes; SLA state.

### EX-04 - Application support
| Field | Value |
|---|---|
| Incident | **INC0010016** |
| LAB identifier | LAB-INC-0016 |
| Short description | Outlook stuck on 'Trying to connect' |
| Caller | Avery Kestrelby (lab.avery.kestrelby), LAB Administration |
| Configuration item | LAB-WS-0089 (Dell OptiPlex 7020 Micro, Windows 11 Enterprise) |
| Priority | 4 - Low (P4 response 8 h, P4 resolution 2 days) |
| Assignment group | LAB Tier 1 Service Desk |
| State | New |
| Category | Software / Email |

- **Skills to demonstrate:** isolating client vs. service vs. network; comparing desktop client and webmail; profile and offline-mode checks; clear user communication and confirmation before closure.
- **Suggested tools:** Outlook connection status and offline mode; Control Panel > Mail (profiles); Microsoft Support and Recovery Assistant; `Test-NetConnection` to the mail service; KB0010008 "LAB: Email client cannot connect".
- **Evidence required:** triage notes distinguishing client vs. service; steps taken and their observed results (your own); caller communication; resolution notes; SLA state.

### EX-05 - Security escalation
| Field | Value |
|---|---|
| Incident | **INC0010032** |
| LAB identifier | LAB-INC-0032 |
| Short description | User clicked link in suspicious email |
| Caller | Greer Juniperlane (lab.greer.juniperlane), LAB Human Resources |
| Configuration item | LAB-WS-0007 (Dell Latitude 5450, Windows 11 Enterprise) |
| Priority | 2 - High (P2 response 1 h - **breached**; P2 resolution 8 h) |
| Assignment group | LAB Security Operations |
| State | New |
| Category | Software / Email |

- **Skills to demonstrate:** recognising a credential-compromise scenario; containment-first thinking (credential reset, session revocation, device isolation decision); evidence preservation; escalation and communication under a breached response SLA; linking to the phishing knowledge article.
- **Suggested tools:** incident and CI record for LAB-WS-0007; caller's other incidents and requests; KB0010009 "LAB: Recognising and reporting phishing"; email header review; SIEM CI LAB-SRV-SIEM01 as the documented log source.
- **Evidence required:** triage notes with timeline; containment decisions and their justification; escalation or communication record; screenshot of the SLA breach as found; post-incident notes. Note: this incident sits in LAB Security Operations, which lab.tech01 is not a member of. Work it as the SOC analyst (admin), or document Tier 1 intake and handover as the technician.

## 3. Service request exercise

| Field | Value |
|---|---|
| Exercise | EX-06 - Approval and fulfilment |
| Request / item | **REQ0010012 / RITM0010012** (LAB-REQ-012) |
| Catalog item | Wireless keyboard and mouse |
| Requested for | Avery Juniperlane (lab.avery.juniperlane), LAB Human Resources |
| Request approval | Approved (at or below $1,000, default rule) |
| Item stage | Manager Approval - pending with **Greer Juniperlane** (the requester's LAB manager) |

- **Skills to demonstrate:** following the native approval chain; acting as the approver through impersonation (your own action); observing the stage change and any fulfilment tasks created; request communication.
- **Evidence required:** approval record before and after; item stage after approval; any catalog tasks created and their assignment; notes on what the platform did automatically. Any new notification emails must remain unsent (outbound email disabled).
- Not selected: the four Standard Laptop requests that route to demo approver Eric Schroeder (E69-X1).

## 4. Knowledge publication exercise

| Field | Value |
|---|---|
| Exercise | EX-07 - Publication lifecycle |
| Article | **KB0010006 - LAB: Windows Update stuck or failing** |
| Knowledge base | IT (publish flow "Knowledge - Approval Publish", owner Bernard Laboy) |
| Author | Marlo Ravensby (lab.marlo.ravensby) |
| State | Draft, version 0.01 |
| Pairs with | EX-03 (INC0010012) |

- **Skills to demonstrate:** reviewing an article for accuracy before submission; submitting through the approval publish flow; acting as the approver; confirming the published version and its visibility to the itil technician.
- **Evidence required:** article before submission; approval record; published state and version; access check as lab.tech01 after publication.

## 5. Verification approach

After each exercise you tell me it is finished, and I verify read-only:
- the incident's state history, assignment, work notes present (content not judged for correctness by fabrication), SLA records and timestamps
- that no other LAB or demonstration record changed
- that no notification was sent
Then I record an evidence file using the next free evidence ID.

## 6. Evidence and deliverable numbering

Evidence continues from E70. Reserved:

| ID | Purpose |
|---|---|
| E70-E73 | Block B01 baseline, queues, SLA definitions, technician (complete) |
| E74 | This exercise plan |
| E75 | M2-X2 least-privilege remediation (blocked by platform control) |
| E76-E80 | EX-01 to EX-05 |
| E81 | EX-06 service request |
| E82 | EX-07 knowledge publication |

Deliverables use **provisional IDs D12-D21** (see DELIVERABLES.md). The original D01-D30 register was not found in the repository or past conversations; numbering is to be reconciled once that register is provided.

## 7. Open item

**M2-X2 Least-Privilege Access Remediation (E75):** removal of lab.tech01 from "Conditional Script Writer" was approved and executed, but the business rule "Contextual Writer Group Management" re-created the membership immediately while scripting governance is enabled. The technician retains itil and full Tier 1 access; script-writing permission remains effective. A durable fix needs a global scripting-governance change (not approved). Re-check after the weekly job on 2026-12-14.

## 8. Execution record (added 2026-12-09)
The project owner changed the mode to "Accelerated Operational Execution". EX-01 to EX-07 were executed by Claude (AI assistant) as a reference run, not by Charles Hawkins as originally planned in this document. Results: E76-E82; toolkit E83; SLA and workflows E84; acceptance report E85; governance case study E86. Hands-on practice: documentation/M2_HANDS_ON_TRAINING_GUIDE.md. Coaching-plan labels EX-08 (toolkit), EX-09 (SLA and workflow testing) and EX-10 (final operational acceptance) correspond to D22/E83, D23/E84 and D24/E85+E87.
