# E69 - Service catalog request validation (D11)
Collected 2026-12-09 16:18-16:27 ET. Method: Service Catalog REST API (sn_sc order_now, the same order process as "Order Now") and read-only Table API queries in the authenticated browser session.

Source: data/lab_service_requests.csv (SHA-256 prefix 982cf03fefef2ac8)
Catalog items verified before ordering: Standard Laptop, Install Software, Loaner Laptop, "Wireless keyboard and  mouse" (two spaces) - all active, orderable, in the Service Catalog.
Traceability: each order carries its LAB-REQ-nnn tag in a text variable (Additional software requirements / software / when needed / justification).
Process: 1 pilot order (LAB-REQ-001) inspected, then 14 orders. The browser tool dropped the response of the 14-order batch; existence was checked before any retry and no retry was needed (all 14 had been created, no duplicates).

| Measure | Expected | Actual |
|---|---|---|
| Requests (sc_request) for LAB users | 15 | 15 (REQ0010001-REQ0010015; total 1 -> 16) |
| Requested items (sc_req_item) | 15 | 15 (RITM0010001-RITM0010015), exactly one per request |
| Requested-for matches source user (request and item) | 15 | 15 |
| Quantity 1 | 15 | 15 |
| LAB-REQ tags present and unique | 15 | 15 |
| Items: Standard Laptop / Install Software / Loaner Laptop / Wireless keyboard and mouse | 4/4/3/4 | 4/4/3/4 |
| Catalog tasks (sc_task) | native | 8 (Install Software: 2 per item - Field Services open, Software pending) |
| Approvals generated | native | 8, all Requested; none approved or rejected by Claude |
| Approvals to LAB managers (keyboard items, manager of requested-for) | 4 | 4 (Greer Juniperlane, Orrin Ravensby, Zephyr Fallowmere, Rowan Dunmore - each the employee's LAB manager) |
| Approvals to Eric Schroeder (request > $1000) | 4 | 4 (Standard Laptop, price $1,100) |
| Notification emails generated | isolated | 38 (sc_request 26, sysapproval_approver 8, sc_task 4) - all set to send-ignored, 0 sent |
| send-ready queue after isolation | 391 (demo baseline) | 391 |
| Outbound email | disabled | glide.email.smtp.active=false |

Lifecycle state at completion:
- Standard Laptop (4): request Pending Approval (Eric Schroeder), item Waiting for Approval
- Install Software (4): request approved, item stage Assess or Scope Task, fulfilment tasks created
- Loaner Laptop (3): request approved; the item has no workflow or flow, so no fulfilment stage is shown
- Wireless keyboard and mouse (4): request approved, item awaiting LAB manager approval

## Exception E69-X1 (native behaviour, no remediation)
Standard Laptop requests route to demo user Eric Schroeder, not to the requester's LAB manager.
Cause: active demo approval rule "Catalog Request Approval > $1000" (price>1000) on sc_request with Eric Schroeder as approver. Requests <= $1000 use "Catalog Request Default Approval". Item-level manager approval for the keyboard item correctly routes to the LAB manager.
Decision: preserved as native platform behaviour per instruction (no approver impersonation, no bypass). The approvals remain pending as Milestone 2 material.

Result: PASS - 15 requests submitted through the native catalog process with native approvals and fulfilment preserved
Screenshots: screenshots/E69a_lab_requested_items_15.jpg, screenshots/E69b_lab_request_approvals_8.jpg
