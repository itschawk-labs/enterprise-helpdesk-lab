# E60 - Synthetic dataset validation (D05)
Generator: scripts/generate_lab_data.py (Python 3 standard library, seed 20261209). Full report: documentation/DATA_VALIDATION_REPORT.md
- 285 records across 6 files; 87/87 checks passed (headers, counts, uniqueness, references, choice values, fictional-identity rules, pilot exclusion, column lengths)
- Instance cross-check (read-only): no generated username, email (incl. 610 demo @example.com users), CI name or serial existed beforehand
- Upload copies attached to the conversation matched the original SHA-256 checksums for all five import files and passed 87/87 checks again before staging
- A replacement ZIP ("regenerated alternative dataset") was received and rejected: 5/87 checks failed (unknown product models, 8 blank manufacturers, keyboard catalog name with one space, non-procedural KB text). It was not used and is not stored in the repository.
- Dataset revision after import: LAB-INC-0018 category changed inquiry/email -> software/email to match the E67-X1 remediation. The imported file (SHA-256 prefix 488f8fe4d2da3911) is the original; the regenerated file reflects the corrected instance state.
