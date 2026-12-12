# Architecture and workflow diagrams (E91)

Six diagrams, written in Mermaid so they render on GitHub and can be reviewed as text diffs. Every element is traceable to an evidence file listed under each diagram.

| # | Diagram | Answers |
|---|---|---|
| 1 | [Laboratory architecture and trust boundaries](01_lab_architecture.md) | What runs where, who acts, how data and evidence move |
| 2 | [Milestone 1 data population pipeline](02_data_population_pipeline.md) | How 285 synthetic records reached native tables through guarded transforms and the CMDB IRE |
| 3 | [Service desk organisation and routing (WF-01)](03_service_desk_routing_model.md) | Queues, the technician account, routing rules and escalation paths |
| 4 | [Incident lifecycle, SLA behaviour and WF-02](04_incident_lifecycle_and_sla.md) | States, SLA start/pause/re-attach behaviour, breach escalation |
| 5 | [Request approval (WF-03) and knowledge publication (EX-07)](05_request_and_knowledge_workflows.md) | Native approval flows and the knowledge access-control lesson |
| 6 | [Diagnostic toolkit and evidence-to-publication pipeline](06_toolkit_and_evidence_pipeline.md) | Read-only collection, redaction, sanitisation and the publication gate |

Conventions: dashed arrows are human or assistant actions; solid arrows are data flows; a crossed arrow (`-x`) is a path that is deliberately blocked. Diagrams were drawn in Milestone 3 from the evidence files; they describe the system as built, not a target design.
