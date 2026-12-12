# E88 - Security and history audit before publication (D25)

**Date:** 2026-12-10 · **Performed by:** Claude (AI assistant), read-only, on the project owner's local repository · **Scope:** working tree, staged and uncommitted changes, every object in the Git object database (reachable and unreachable), commit identities and messages, and all 44 images (count corrected 2026-12-11; see section 6).

This report deliberately names *categories and locations* of sensitive data, never the values.

## 1. Method
| Step | Tool / technique | Coverage |
|---|---|---|
| Pattern scan of the working tree | `tools/validate_repository.py` (17 rules: instance hostnames, PDI identifiers, non-reserved email domains, RFC 1918 addresses outside the synthetic 10.0.0.0/8 plan, Windows profile paths, SIDs, private keys, cloud and GitHub tokens, JWTs, bearer/basic credentials, hard-coded secrets, raw local password-policy and account values) | 139 files (138 tracked + 1 untracked at audit time) |
| Pattern scan of history | `validate_repository.py --history` (every blob from `git cat-file --batch-all-objects`, including the dangling pre-amend initial commit) | 5 commits (4 reachable + 1 dangling) and all blobs |
| Commit metadata | author/committer identities and messages | 5 commits |
| Diff review | uncommitted working-tree changes against HEAD | 22 modified + 1 untracked file |
| Image metadata | byte scan for EXIF/GPS, XMP, PNG text chunks, embedded paths and hostnames | 44 images |
| Image content | every screenshot opened and reviewed visually | 44 images |
| Remotes and hooks | `git remote -v`, `.git/hooks` | none configured |

## 2. Findings
| ID | Severity | Finding | Location | Disposition |
|---|---|---|---|---|
| A-01 | **High** (publication blocker) | Unsanitised diagnostic output in committed history: private IPv4 addresses of the workstation's adapters, gateway and DNS server; local password-policy values (minimum length, age, history); password age/expiry and last-logon timestamps; stored-credential count | Private commit `2c7e0a3` (HEAD): 11 blobs = 10 diagnostic report files (5 TXT/JSON pairs from run 1 and run 2) and the committed revision of E83 itself, which quoted one adapter address. 22 blobs carry some finding when A-03 is included | Working tree was already sanitised in Milestone 2 (E83). **History not rewritten** (Milestone 3 constraint). Public candidate built with a new, unrelated history (D26, E89) |
| A-02 | **High** (documentation accuracy) | E83 and PROJECT_STATUS.md stated that commit `2c7e0a3` had been amended so that "no reachable commit holds the raw values". The reflog shows no amend after `2c7e0a3`, and HEAD still contains the raw values | E83 "History" section; PROJECT_STATUS.md open items | Statements corrected in both files (2026-12-10) |
| A-03 | Medium | ServiceNow Personal Developer Instance hostname | 10 configuration evidence files (E08-E12, E46-E50) and the transform-map export; present in every historical revision | Kept in the private repository; replaced by `<instance>.service-now.com` in the public candidate (rule R1/R2) |
| A-04 | Low | A real public webmail domain used as the deliberately invalid input of the user-guard test | E47 | Domain replaced by `<non-reserved-domain>` in the public candidate (rule R3); the test meaning is preserved |
| A-05 | Low | Project owner's name (attribution) in 53 text locations and 2 screenshots (E81c work note; E83a console command line) | evidence, reports, toolkit run header | **Kept intentionally**: attribution is required to separate AI-executed from personally performed work. Owner may choose otherwise (see section 4) |
| A-06 | Low | E83a console screenshot shows the Windows profile folder name and repository path | screenshot only | **Redacted 2026-12-11** (owner decision): the folder name is covered by a solid box on all 7 path lines; repository path and attribution kept |
| A-07 | Info | Workstation software inventory in diagnostics: Windows build and patch level, Office build, Defender signature version, hardware vendor driver updates, disk free space | run 1 and run 2 diagnostic outputs | Point-in-time, already superseded by later patching; kept as genuine evidence; listed in SECURITY_FINDINGS_AND_LIMITATIONS.md |
| A-08 | Info | Every image carries a C2PA provenance manifest stating it was provided by Claude | 43 of 44 images | Not sensitive; supports the AI-assistance disclosure; kept. E83a no longer carries its manifest: it was re-saved when redacted on 2026-12-11 (A-06) |
| A-09 | Info | Dangling commit from the original initial-commit amend | object store | Contains only README and .gitignore with a placeholder email; harmless; not in public candidate |
| A-10 | Info | Toolkit default output folder (`diagnostic-output/`) and the training-guide practice folder (`practice/`) were not git-ignored, so a future run could commit unsanitised host data | .gitignore | Both added to .gitignore (2026-12-10) |
| A-11 | Info | Toolkit redaction intentionally keeps RFC 1918 addresses; this is the root cause of A-01 | `scripts/diagnostics/LabDiagCommon.ps1` | Documented in the toolkit README; outputs must be reviewed before any commit |

## 3. Negative results (checked, nothing found)
- No passwords, API keys, OAuth/bearer tokens, session cookies, private keys or `.env` files in any file or any historical blob.
- No ServiceNow credentials: all instance access was through an authenticated browser session; no credential was ever written to disk.
- No real personal data in the synthetic dataset: 100 users on `example.com`, phone numbers in the 555-01xx fictional range, IP addresses in 10.0.0.0/8, MAC addresses locally administered (`02:4C:41:42:...`). Names appearing in screenshots besides the fictional LAB users are stock ServiceNow demonstration users.
- No EXIF, GPS, XMP or PNG text metadata in any image; no browser address bar or instance hostname visible in any screenshot.
- Commit identities use a GitHub noreply address; no personal mailbox in any commit header or message.
- No Git remote configured: nothing from the private history has left the workstation.

## 4. Owner decisions recorded or required
| Decision | Default applied | Alternative |
|---|---|---|
| Rewrite private history to purge A-01 | **Not done** (prohibited in Milestone 3). Private repository must never be pushed to a public remote as-is | Owner may later purge with `git filter-repo` if the private repository is ever pushed anywhere |
| Owner name in public materials | Kept, as attribution | Replace in text with a role label; E81c and E83a would also need image redaction |
| Licence for the public repository | None added (all rights reserved by default) | Add a licence file before publishing if reuse is intended |

## 5. Result
**Original repository: NOT publishable as-is** (A-01 in history, A-03 in tree). **Public candidate: publishable after owner review** - see E89 (sanitisation manifest) and E97 (publication readiness validation).

## 6. Corrections and additional redactions (2026-12-11)
Recorded during final publication preparation, at the owner's direction; performed by Claude (AI assistant).

| ID | Change | Files |
|---|---|---|
| A-06 | Windows profile folder name covered by a solid box on all 7 path lines of the console screenshot. Re-saving the image removed its C2PA manifest (A-08) | `screenshots/milestone-2/E83a_toolkit_run2_console.png` |
| A-12 (new, Low) | Run-1 identity report showed the workstation's computer name in the session-user line; run 2 already redacted it. Replaced with `<HOST>`, matching run 2 | `Invoke-LabIdentityDiagnostics_20261209-200452.txt` and `.json` |
| Count | This audit and other documents stated 45 images; the repository holds 44 in every revision checked. The parser-check screenshot cited in E83 was supplied during the session but never added to the repository. Counts corrected to 44 | README.md, EVIDENCE_INDEX.md, TECHNICAL_GUIDE.md, INTERVIEW_AND_DEMO_GUIDE.md, M3_PUBLICATION_READINESS_REPORT.md, this file, build script (E89 text) |

No other evidence values were changed.
