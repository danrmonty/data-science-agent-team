### Master Term List: On-Call and Tiered Support (Model Operations)

General on-call terms are shared with the data-engineering peer repository. The model-operations bullets replace that repository's warehouse bullets. A tool name grants no seat.

### On-Call Fundamentals
- On-call rotation
- Primary on-call
- Secondary on-call
- Pager / page
- Acknowledgment SLA
- Escalation policy
- Handoff
- On-call load / fairness
- Alert fatigue
- Actionable alert
- Non-actionable alert
- Composite / correlated alerts
- Severity-based routing
- Auto-remediation

### Tiered Support Model
- Tier 0 (self-service)
- Tier 1 (T1 / frontline / help desk / service desk)
- Tier 2 (T2 / technical support)
- Tier 3 (T3 / engineering / expert)
- First-contact resolution (FCR)
- Escalation path
- Ticket triage
- Knowledge base
- Service request vs incident
- Single point of contact

### Incident Management
- Incident
- Severity levels (SEV1, SEV2, SEV3, SEV4)
- Incident commander
- Incident timeline
- Status updates / communication plan
- Major incident
- Incident bridge / war room
- Mitigation vs resolution
- Root-cause analysis (RCA)
- Blameless postmortem / after-action review
- Action items / follow-ups

### Reliability & Toil Management
- Toil
- Toil budget / 50% cap
- Error budget
- SLO / SLI
- Burn-rate alerting
- Model SLO (availability, latency, drift, calibration)
- Training and serving failure modes
- Feature schema drift
- Prediction backfill
- Candidate hold / prediction quarantine
- Runbook
- Playbook
- Game day / incident simulation

### Model-Specific Support Concerns
- Model incident
- Drift breach
- Prediction volume anomaly
- Downstream decision impact / training lineage
- Consumer notification
- Evaluation or drift ticket
- Endpoint access request
- Inference latency ticket
- Retrain or prediction-backfill request
- Feature-contract or signature change request

### Processes & Culture
- Blameless culture
- Problem management (vs incident management)
- Change management
- On-call training / shadowing
- Runbook ownership and review
- Alert audit / hygiene
- Postmortem action tracking
- Support metrics (MTTR, MTTA, ticket volume, FCR rate)

### Tools & Platforms
- PagerDuty
- Opsgenie
- VictorOps / Splunk On-Call
- ServiceNow
- Jira Service Management
- Slack / Teams for incident channels
- Status page
- Observability platform (Datadog, Monte Carlo, etc.)
- Knowledge base / wiki
- On-call scheduling tools
