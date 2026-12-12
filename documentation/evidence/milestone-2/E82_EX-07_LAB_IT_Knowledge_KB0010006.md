# E82 - EX-07: LAB IT Knowledge base and KB0010006 publication lifecycle (D21)

**Authorisation:** Charles Hawkins chose Option A on 2026-12-09 at 20:17 ET and authorised the publication lifecycle for KB0010006 only. **Who did the work:** Claude (AI assistant), as admin for configuration, impersonating the author (Marlo Ravensby) to submit and the knowledge manager (Zephyr Fallowmere) to approve. All identities are fictional.

## 1. Before
- The 10 LAB articles (KB0010001-KB0010010) were Draft in the demo **IT** knowledge base (52 articles total), mod count 1, no category, no task links (m2m_kb_task = 0), no cross-references to other KB numbers in their text.
- Why they could not proceed: see the governance case study E86.
- Integrity baseline recorded for each article: sys_id, number, author, state, text length, SHA-256 of text and title.

## 2. Configuration created (20:25 ET)
| Record | Value |
|---|---|
| Knowledge base | **LAB IT Knowledge** (KB v3), owner and manager **Zephyr Fallowmere** (Engineering Manager; line manager of the KB0010006 author) |
| Publish / retire flow | Knowledge - Approval Publish / Knowledge - Approval Retire (same native flows as the IT base) |
| Can read | user criteria "LAB KB - Northstar LAB users (read)" = company Northstar Technologies - LAB |
| Can contribute | user criteria "LAB KB - Northstar LAB contributors" = the six LAB IT support groups, plus LAB Engineering and LAB Operations (the subject-matter experts who authored the drafts) |
| Cannot read / contribute | Guest User (platform default, kept) |

### Platform side effects found and handled
1. On creation the platform automatically added **"Any User" (read)** and **"Has at least one role apart from snc_internal" (contribute)** to the new base. A test then showed an ACME user (Abel Tuter) **could read** the published article. These two default mappings on the new LAB base were removed (20:32 ET); nothing outside the LAB base was changed.
2. **Finding M2-X4:** setting Zephyr Fallowmere as knowledge-base manager made the platform grant him **knowledge_manager** (direct) and, by inheritance, knowledge, canvas_user and actsub_user; separately, user "system" granted **snc_required_script_writer_permission** (the M2-X2 pattern). Not removed: knowledge_manager is what lets a KB manager act on the publication flow. Open for the project owner's decision.

## 3. Move of the 10 drafts (20:26 ET)
Each article's Knowledge base field changed from IT to LAB IT Knowledge (10 updates, no new articles).

| Integrity check after move | Result |
|---|---|
| Articles with "LAB:" titles | 10 (no duplicates) |
| sys_id, number, author, state, text hash, title hash | identical for all 10 |
| IT base article count | 52 -> 42 |
| kb_version rows | 10 (one per article, unchanged) |
| Task links / cross-references | none before, none after |

## 4. Publication lifecycle - KB0010006 "LAB: Windows Update stuck or failing"
| Time (ET) | Actor (impersonated) | Event |
|---|---|---|
| 20:28 | Marlo Ravensby (author) | Publish clicked; state **Draft -> Review**; approval created for Zephyr Fallowmere |
| 20:29 | Zephyr Fallowmere (KB manager) | Approval **Approved** with review comment and AI-execution attribution |
| 20:29 | system flow | state **Published**, published date 2026-12-10 (UTC) |

Notifications: three emails were generated ("awaiting approval", "is approved", "new article published"). All three were set to **send-ignored**; SMTP remains disabled; send-ready count still 391.

## 5. Access verification (after removing the defaults)
| User | Company / group | Read LAB IT Knowledge | Contribute |
|---|---|---|---|
| Sage Wexford (lab.tech01) | Northstar, LAB Tier 1 | **KB0010006 published, readable** (also sees the 9 drafts, as a contributor) | allowed by criteria (not exercised to avoid creating a record) |
| Greer Hollowell | Northstar, LAB Finance | KB0010006 only | **403 rejected** |
| Abel Tuter | ACME, no roles | **nothing** | **403 rejected** |
| Beth Anglin | ACME, has roles | - | **403 rejected** |

No test article was created (all unauthorised inserts were rejected). Remaining nine articles: **Draft**.

Screenshots: E82a_KB0010006_draft_in_LAB_IT_Knowledge_with_platform_messages.jpg (shows the automatic role messages), E82b_KB0010006_published_viewed_as_sage_wexford.jpg.

## Result: PASS, with findings M2-X4 (automatic knowledge_manager grant) and the default-criteria behaviour documented above.
