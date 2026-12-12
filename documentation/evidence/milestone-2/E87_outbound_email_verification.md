# E87 - Outbound email verification (Milestone 2 close-out)

Collected 2026-12-09 21:20 ET by Claude (AI assistant), read-only, from the authenticated admin session.

## Why the earlier figure was not enough
Earlier reports said "send-ready count unchanged at 391". That only shows the queue did not grow. It does not prove nothing left the instance: an email could have been created and sent in between, or sent from another state. The checks below test sending directly.

## Evidence
| # | Check | Result | What it shows |
|---|---|---|---|
| 1 | `glide.email.smtp.active` | **false**, last updated 2026-12-08 19:31 (UTC), before any LAB work | The SMTP sender is disabled at the platform level |
| 2 | `glide.email.read.active` | false | Inbound mail processing also disabled |
| 3 | sys_email records of type **sent** - entire instance, all time | **0** | The instance has never recorded a sent email |
| 4 | sys_email of type send-failed / send-suspended since 2026-12-09 | 0 / 0 | No send attempt failed or was held |
| 5 | sys_email created since 2026-12-09, by type/state | send-ignored/ignored 83; send-ready/ready 5 | Every LAB-period notification was isolated |
| 6 | The 5 send-ready records from 2026-12-09 | demo scheduled jobs (3 restocking requests, 2 daily job reports), created 03:02-04:00 ET, before Milestone 1 began; recipients on example.com | No LAB or Milestone 2 email is queued for sending |
| 7 | Newest send-ready email in the instance | 2026-12-09 04:00 ET | Nothing has been queued for sending since before the LAB work |
| 8 | System log entries mentioning SMTP since 2026-12-09 | 0 | No SMTP connection activity logged |
| 9 | Scheduler | "SMTP Sender" jobs still run on schedule | Expected: they check the property and send nothing while it is false |

## Conclusion
With SMTP sending disabled since before the project began, no email of type "sent" anywhere in the instance, and no SMTP activity in the system log, there is no platform evidence that any email was sent during Milestones 1 or 2. Of the 83 LAB-period notifications, 80 were isolated in Milestone 1 and 3 in Milestone 2 (knowledge publication), all as send-ignored.

## Limitation
This rests on the instance's own records. External mail-relay logs are not available for a Personal Developer Instance. If SMTP were ever enabled, the 391 send-ready demo emails (all addressed to example.com) would become eligible to send. Keep `glide.email.smtp.active` false.
