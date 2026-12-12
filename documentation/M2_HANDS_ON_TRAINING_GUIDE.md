# Milestone 2 - Condensed Hands-On Training Guide

For Charles Hawkins to practise the service desk workflow himself. The evidence in E76-E84 shows a completed reference run. Use it as an answer key **after** you try each step.

## 0. Setup (5 minutes)
1. Sign in to the PDI as admin. To work as the technician, open lab.tech01 (Sage Wexford) and use **Impersonate User**. End impersonation when you finish.
2. Open **LAB Service Desk > Tier 1 queue**. Use the new training incidents (for example INC0010001-0010040 not already worked), not INC0010003/09/12/16/32, which now hold the reference run.
3. In PowerShell (not elevated), from the repository root:
   `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\diagnostics\Invoke-LabDiagnostics.ps1 -OutDir .\practice -ExecutedBy "Charles Hawkins"`
   Reports go to `practice\` as TXT and JSON. Add `practice/` to .gitignore before committing.

## 1. The lifecycle for every incident
| Step | What to do | Check |
|---|---|---|
| Capture | Screenshot the incident and its SLA list before touching it | Priority, group, SLA stage |
| Classify | Confirm category, impact, urgency; correct if wrong | Priority recalculates |
| Assign | Assign to yourself **in the same update** as the state change | Response SLA stops (SLA-OBS-1) |
| Diagnose | Run the matching script; read every WARN/FAIL/ACCESS_DENIED | Separate ACTUAL from what you would do on the caller's device |
| Work note | ACTUAL findings, SIMULATED steps, LIMITATION, DECISION | One note per stage |
| Communicate | Draft caller text in a note (email is disabled) | Plain language, one ask |
| Decide | Resolve only if you truly fixed it; otherwise On Hold (with reason) or escalate | Resolution SLA paused or still running |
| Evidence | After-screenshot and SLA list | Compare with before |

## 2. Exercise drills
- **Identity (password/lockout):** run Identity diagnostics. Note that the Security log is ACCESS_DENIED without elevation. Verify identity by method; never write answers in notes. Escalate to LAB IAM, keep an assignee if possible.
- **Network/DNS:** run Network diagnostics. Is it name resolution (NXDOMAIN, timeouts) or connectivity (gateway, TCP)? Escalate DNS-zone problems to Network Operations.
- **Endpoint/update:** run Endpoint diagnostics. Look at free space (< 10 % is a WARN) and a pending reboot before anything else. Put on hold awaiting the caller's figures.
- **Application/Outlook:** run Application diagnostics. Any HTTP status from the M365 endpoints proves reachability; then move to the client profile.
- **Security/phishing:** run Security collection. Credentials typed into a phishing page are compromised even when Defender is clean. Tier 1 records the facts and hands containment to Security Operations. Escalation is raised by WF-02 or the SOC, not by editing the field.

## 3. Request and knowledge drills
- **Approval:** impersonate the approver shown on the RITM's Approvers list, approve with a reason, then confirm the stage moves to Order Fulfillment and an SCTASK appears.
- **Knowledge:** in LAB IT Knowledge, impersonate an article's author, click Publish (Draft -> Review), then impersonate Zephyr Fallowmere and approve. Confirm Published and view it as Sage Wexford. Nine drafts are available for practice; get owner approval before publishing any of them.

## 4. Self-check questions
1. Why did INC0010003 show two P3 response breaches?
2. Why is "No events were found" in the Security log not proof of "no lockouts"?
3. Why could an ACME user read a brand-new knowledge base?
4. What does a clean Defender scan tell you about phished credentials?
5. Where do you record a caller's identity-verification answers? (Nowhere - only the method.)

Answers: E84 section 1, E83 run-1 defects, E82 section 2, E80 section 3, E76 section 3.
