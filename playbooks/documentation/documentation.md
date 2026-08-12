# Troubleshooting Documentation

## Purpose

Turn the work already done into notes another technician can trust and pick up without starting over.

## Supported Scope

- Incident and ticket updates
- Shift handoffs
- Resolution notes and root-cause summaries
- Escalations to another team

## Common Symptoms

- A ticket lists actions but not the reason they were taken
- The next technician cannot tell what was tested
- Facts, guesses, and conclusions are mixed together
- A resolved issue has no clear verification or rollback note

## Initial Questions

- Who is the audience and what decision do they need to make?
- What was reported, when did it start, and what was the impact?
- Which facts are confirmed and which ideas are still unverified?
- What changed, who approved it, and how was the result checked?

## Evidence to Collect

- User, device, service, location, timestamps, and business impact
- Exact errors, logs, commands, screenshots, and test results
- Changes made, approvals, backups, and rollback information
- Before-and-after behavior
- Current owner, next action, and escalation reference

## Possible Causes

- Likely: notes were written from memory after the work
- Likely: commands were pasted without results or context
- Possible: timeline, ownership, or verification was never recorded
- Possible: sensitive information was copied into the wrong place

## Troubleshooting Steps

### Step 1 — Build the short timeline

**Action:** Write what happened, when it happened, who was affected, and the evidence collected in order.

**Why:** A clean timeline makes the reasoning easy to follow.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** Another technician can see the problem and what has already been ruled out.

**Verification:** Check every statement against a log, result, or named source.

**Next decision:** Mark anything unsupported as a hypothesis, not a fact.

### Step 2 — Record the decision and outcome

**Action:** Note the action, reason, risk, approval, result, verification, and rollback status.

**Why:** “Restarted and fixed” is not enough for a useful handoff or future incident.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The record explains why the action made sense and whether the issue is truly resolved.

**Verification:** Have the current owner confirm the next step or closure condition.

**Next decision:** Escalate with a clear question and evidence list when the issue remains open.

## Stop Conditions

- The notes contain passwords, tokens, recovery keys, private keys, or unnecessary personal data
- Root cause is being claimed without supporting evidence
- Required logs or approvals are missing
- The destination is not approved for the information being recorded

## Escalation Criteria

Ask the incident owner for missing impact or timeline details, security for sensitive-data handling, and the technical owner for unsupported conclusions.

## Resolution Verification

- The original issue, cause or best-supported conclusion, action, and outcome are clear
- Open risks and next owners are named
- Sensitive data is removed or stored only in the approved location
- A new technician can continue without repeating completed work

## Documentation Output

- Summary: what happened and who was affected
- Evidence: what was observed and collected
- Actions: what changed, why, approval, and result
- Verification: how normal service was confirmed
- Next steps: owner, deadline, risk, rollback, and escalation reference

## References

- Company ticket, incident, privacy, retention, and handoff standards
- OpsForge response template and engineering methodology
