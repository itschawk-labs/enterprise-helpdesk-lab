# E86 - Governance case study: why LAB articles could not be published in the IT knowledge base

## Situation
Milestone 1 imported 10 Northstar LAB articles into the demo knowledge base **IT** ("The ACME North America IT Service Desk Knowledge Base", owner Bernard Laboy). EX-07 required one to go through review and publication.

## What the configuration said (read-only inspection, 2026-12-09)
| Control | IT knowledge base setting |
|---|---|
| Can contribute | The ACME North America IT Department |
| Can read | All ACME North America employees; All ACME Corporation employees; members of "Problem Analyzers" and "Problem Solving" |
| Cannot read / contribute | none |
| Publish flow | Knowledge - Approval Publish |

## Effect tested
- Northstar users (for example Greer Hollowell, LAB Finance) returned **0 published IT articles**: the read criteria are enforced.
- The KB0010006 author is a Northstar engineer with no roles, so he could not submit, and even a published article would have been invisible to every Northstar employee and to the LAB technician.

## Options considered
| Option | Effect | Decision |
|---|---|---|
| A. Dedicated LAB IT Knowledge base with Northstar criteria | isolates the LAB, demo untouched | **chosen** by the project owner (E82) |
| B. Add Northstar criteria to the IT base | modifies demonstration configuration | rejected (constraint: preserve demo configuration) |
| C. Defer EX-07 | no publication evidence | not needed |

## Lessons for a service desk
1. Knowledge access in KB v3 is driven by user criteria on the base, not by roles alone; an article in the wrong base is invisible to its audience even when published.
2. A new base is **not** private by default: the platform adds "Any User" read and "has a role" contribute criteria. Always review and remove them before publishing (E82 section 2).
3. Naming a knowledge manager grants roles automatically (M2-X4); include that in access reviews.

The IT knowledge base itself was not modified.
