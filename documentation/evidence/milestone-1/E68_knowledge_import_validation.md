# E68 - Knowledge article import validation (D10)
Collected 2026-12-09 16:15-16:20 ET. Method: read-only Table API queries in the authenticated browser session.

Source: data/lab_kb_articles.csv (SHA-256 prefix c8b37ca0fcd0be94)
Staging: ISET0010009 -> u_lab_kb_import (LAB Knowledge Import), 10 rows, LAB-KB-001..010
Transform: LAB Knowledge Transform -> kb_knowledge (map confirmed on run page), run TH0001011, approved by user 16:09 ET

| Measure | Expected | Actual |
|---|---|---|
| Transform state | Complete | Complete |
| Total / inserts | 10 / 10 | 10 / 10 |
| Updates / errors / skipped / ignored | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| kb_knowledge total | 53 -> 63 | 53 -> 63 |
| LAB articles | 0 -> 10 | 0 -> 10 (KB0010001-KB0010010, version 0.01, latest) |
| Knowledge base IT | 10 | 10 (IT articles 42 -> 52) |
| Author matches source | 10 | 10 |
| Keywords (meta) match source | 10 | 10 |
| Body text matches source | 10 | 10 after normalising apostrophes (HTML sanitiser stores ' as &#39;; renders identically) |
| Duplicate titles | 0 | 0 |
| Category | not in dataset | none (dataset has no category column) |
| Article read access | KB default | inherits IT knowledge base user criteria; no article-level overrides |
| Existing articles modified | 0 | 0 |
| Workflow state | published (source) | draft - publication deferred to Milestone 2 (see E68-X1) |

## Exception E68-X1
All 10 articles were created in state Draft although the source specified published.
Cause: Knowledge Management v3 sets new articles to Draft and publishes only through the knowledge base's publish flow. The IT knowledge base uses "Knowledge - Approval Publish" (owner Bernard Laboy, a demo user), so publishing requires approval. No approval records were created by the import.
Decision (user, 16:17 ET): keep all 10 articles in Draft; do not submit approval requests or bypass the publication workflow. Recorded as expected platform behaviour, not an import defect. Publishing the articles through the approval flow is a Milestone 2 knowledge-management exercise.

Result: ACCEPTED - D10 accepted with deferred publication

Screenshots: screenshots/E68a_kb_transform_TH0001011.jpg, screenshots/E68b_lab_kb_articles_list_10.jpg
