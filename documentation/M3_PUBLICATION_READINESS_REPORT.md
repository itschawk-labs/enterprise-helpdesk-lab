# Milestone 3 - Publication readiness report (E97)

Project: Enterprise IT Service Desk Laboratory - Northstar Technologies - LAB (fictional)
Date: 2026-12-10
Prepared for: the project owner
Decision requested: owner review of the sanitised public candidate, then a publish / do-not-publish decision.

## 1. Verdict
**The sanitised public candidate is ready for owner review. It has not been published.**
**The private working repository is not publishable as-is** and must not be pushed to a public remote: its history contains unsanitised diagnostic values (E88 A-01).

| Repository | Location | History | Status |
|---|---|---|---|
| Private working repository (original, preserved) | `enterprise-helpdesk-lab/` | 4 commits, unchanged (HEAD `2c7e0a3`); Milestone 2 corrections and Milestone 3 work uncommitted | Keep private |
| Public candidate | `enterprise-helpdesk-lab-public/` (sibling folder) | new repository, 1 commit, no remote | Ready for review |

## 2. Milestone 3 deliverables
| ID | Task | Result | Evidence |
|---|---|---|---|
| D25 | Audit repository and history for sensitive information | 139 files, every Git object (incl. unreachable), 5 commit headers, 44 images; 2 high, 1 medium, 3 low, 5 info findings; no secrets or credentials anywhere | E88 |
| D26 | Separate sanitised public repository candidate, original preserved | built by `tools/build_public_candidate.py`; rules R1-R4; manifest with SHA-256 of every file; new single-commit history | E89 |
| D27 | Reconcile deliverables, evidence and acceptance reports | 13 checks; 7 corrections; no evidence value changed | E90 |
| D28 | Six architecture and workflow diagrams | 6 Mermaid diagrams, each render-tested; every element traced to evidence | E91 |
| D29 | Professional GitHub README | with development-method and authorship section | E92 |
| D30 | Technical documentation and reproduction instructions | configuration inventory, rebuild parts A-C, known gaps | E93 |
| D31 | Diagnostic toolkit documentation | usage, parameters, status model, safety design, limitations | E94 |
| D32 | Security findings and limitations | 14 platform findings, workstation observations, audit findings, 9 limitations | E95 |
| D33 | Interview and demonstration guide | claim boundaries, demo script, 11 evidence-based answers, preparation checklist | E96 |
| D34 | Publication readiness validation | this report | E97 |

## 3. Automated validation of the public candidate
Command, run by the build script on the finished candidate:
`python tools/validate_repository.py --root ../enterprise-helpdesk-lab-public --strict --history`

| Area | Check | Result |
|---|---|---|
| Sensitive content | 17 pattern rules over every text file and image-metadata scan | 0 matches |
| History | every blob and commit header in the candidate's object database | 0 matches; commit identity is a GitHub noreply address |
| Evidence register | every path cited in EVIDENCE_INDEX.md exists; no unreferenced evidence files | PASS (48 evidence rows, 34 deliverables) |
| Cross-references | deliverables <-> evidence IDs | PASS |
| Links | relative Markdown links | all resolve |
| Data | JSON parses; CSV counts match the manifest | 13/13; 6/6 |
| Diagrams | Mermaid diagrams in documentation/diagrams | 6/6 |
| Git | remotes; working tree | none; clean |
| **Overall** | strict mode (warnings fail) | **PASS** |

## 4. Additional verification performed in Milestone 3
| Check | Result |
|---|---|
| Visual review of all 44 screenshots | no instance hostname, address bar, real email or credential visible; owner name visible in 2 (kept, A-05) |
| Diagram rendering (mermaid-cli 11.4.2, headless Chrome) | 6 diagrams + README diagram render; 2 layout fixes applied |
| Toolkit parse check, Windows PowerShell 5.1 and PowerShell 7.7 | 7/7 files, 0 errors in both |
| Toolkit static read-only check | only writes: report folder and report files |
| `Protect-LabText` redaction unit test (12 cases) | behaves as documented; private IPv4 kept; one version-string false positive confirmed and documented |
| Dataset regeneration in a scratch copy | 87/87 checks; byte-identical to published SHA-256 |
| Guard-script hashes against E47 | 4/5; fifth explained (E90) |
| Candidate file set against source | identical set of tracked + non-ignored files, plus `.gitattributes` and the manifest |
| Sanitised lines spot-checked | hostname, export JSON and guard-test email read correctly after replacement |

## 5. Constraint compliance
| Constraint | Evidence |
|---|---|
| Do not publish to GitHub | candidate has no remote; nothing pushed; private repository has no remote |
| Do not modify the live ServiceNow instance | Milestone 3 did not access the instance at all |
| Do not rewrite the original Git history | private HEAD still `2c7e0a3`; reflog unchanged; no commit, amend, rebase or filter was run in the private repository |
| Do not bypass security controls | none touched; the toolkit was not run; no elevation used |
| Distinguish AI-assisted from personal work | README section Development method and authorship; opening lines of E76-E84 |

## 6. Owner actions before publishing
1. **Review the candidate**, at least README.md and E88. Confirm or correct the authorship section; if you personally performed any item credited to the AI, add the evidence.
2. **Decide on your name** in public materials (kept by default; changing it also needs edits to screenshots E81c and E83a).
3. **Decide on a licence** (none is included; all rights reserved by default).
4. **Commit the private working repository** if you want to keep the Milestone 2 corrections and Milestone 3 work in its history (suggested message: "Milestone 3: publication audit, reconciliation, documentation and sanitised candidate"). Re-run the build afterwards so E89 records the new source commit.
5. **Publish from the candidate only**, after creating an empty GitHub repository:
   ```powershell
   cd ..\enterprise-helpdesk-lab-public
   git remote add origin https://github.com/<account>/<repository>.git
   git push -u origin main
   ```
   Never add a public remote to the private repository unless its history has first been purged of the A-01 values.
6. Recheck M2-X2 after 2026-12-14 and update E75.
7. Before interviews, complete the hands-on training guide personally (M2_HANDS_ON_TRAINING_GUIDE.md).

## 7. Residual risks after publication
| Risk | Level | Mitigation |
|---|---|---|
| Owner's name linked to a fictional company that mirrors real job titles | Low | clearly labelled fictional throughout |
| Point-in-time workstation build and patch level in diagnostics | Low | already superseded; no addresses or account data |
| Reader assumes the owner performed the reference run | Medium | disclosure at the top of the README and in every M2 evidence file |
| Future toolkit output committed unsanitised | Low | output folders git-ignored; validator catches private ranges and account values |
| Rebuilt candidate from a dirty tree | Low | E89 records source commit and whether the tree was dirty |
