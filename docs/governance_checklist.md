# Governance Checklist for Agent Deployment

Complete this checklist before deploying any agent to a production or staging environment.

## Pre-Deployment

### Identity and Ownership
- [ ] Named human owner assigned (not a team, a person)
- [ ] Agent has a unique identifier logged in all traces
- [ ] Purpose is documented in one paragraph: what it does, what it never does

### Data and Privacy
- [ ] Data classification completed (public / internal / confidential / restricted)
- [ ] PII handling reviewed: no PII in logs, traces, or LLM prompts unless explicitly approved
- [ ] Data retention policy documented

### Security
- [ ] Security review completed (or waived with documented justification)
- [ ] Secrets management: all credentials in env vars or secrets manager, not in code
- [ ] Tool scope limited to minimum required permissions
- [ ] Prompt injection mitigations in place
- [ ] Sandboxed execution for any code execution tools

### Reliability
- [ ] Eval suite with pass/fail criteria defined
- [ ] Eval suite passes at ≥95%
- [ ] Guardrails in place: max steps, cost limit, timeout, scope constraint
- [ ] Human escalation path defined for out-of-scope or high-stakes decisions

### Observability
- [ ] Structured tracing enabled (OTel or equivalent)
- [ ] Cost per run tracked
- [ ] Alert configured for anomalous cost or error rate

### Compliance
- [ ] Vendor approved by procurement/legal
- [ ] Model data usage policy reviewed (no training on your data unless approved)
- [ ] Audit trail complete: every agent action is logged with timestamp and actor

### Rollout
- [ ] Rollback plan documented (what to disable and how)
- [ ] Staged rollout plan (internal test → limited users → full)
- [ ] Incident response owner named

## Post-Deployment

- [ ] First 100 traces reviewed by owner within 48 hours
- [ ] Weekly review cadence established for first month
- [ ] Quarterly review scheduled thereafter
