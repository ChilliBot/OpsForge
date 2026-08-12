# Event Viewer

## Purpose

Use Windows logs to build a timeline and find useful evidence without treating every warning as the cause.

## Supported Scope

- Windows 10 and Windows 11
- System, Application, Security, and task-specific event logs
- Local troubleshooting and exported `.evtx` files

## Common Symptoms

- An application crashes or a service stops unexpectedly
- Windows freezes, restarts, or reports a hardware error
- Sign-in, update, network, or device problems leave no obvious screen error
- A technician needs evidence around a known time

## Initial Questions

- What exactly happened, and at what local time?
- Can the problem be reproduced safely?
- Which app, service, device, user, or update was involved?
- Has the system clock or time zone changed?

## Evidence to Collect

- Exact start/end time and time zone
- Log name, provider, event ID, level, message, and record ID
- Events immediately before and after the symptom
- Reliability Monitor history and matching application logs
- Exported filtered `.evtx` file when escalation is needed

## Possible Causes

- Likely: application, service, driver, or update failure near the symptom
- Possible: dependency, permissions, resource, storage, or hardware problem
- Possible: a warning that is related but not causal
- Unverified: an old or recurring event with no link to the current issue

## Troubleshooting Steps

### Step 1 — Build a narrow timeline

**Action:** Filter the smallest relevant time window and start with logs tied to the failing component.

**Why:** Large logs create noise and make ordinary warnings look important.

**Risk level:** Low. **Administrator access:** Sometimes.

**Expected result:** A short list of events lines up with the reported symptom.

**Verification:** Match timestamps with the user report, monitoring, or a safe reproduction.

**Next decision:** Follow the component-specific playbook instead of fixing the event itself.

### Step 2 — Check whether the event is repeatable

**Action:** Compare earlier occurrences and, when safe, reproduce the issue while watching the filtered log.

**Why:** A repeatable event is stronger evidence than a one-off warning.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The same provider and event appear with the same symptom.

**Verification:** Export the relevant events and note the reproduction steps.

**Next decision:** Escalate with the timeline if the owner or fix is outside the current scope.

## Stop Conditions

- Security logs suggest compromise or deliberate tampering
- Reproducing the problem could interrupt production or lose data
- Clearing logs, changing audit policy, or increasing production logging would be required

## Escalation Criteria

Send security events to security operations. Send repeatable application, driver, service, hardware, or infrastructure events to the owning team with the filtered export.

## Resolution Verification

- The original symptom no longer occurs
- The linked error does not return during the repeat test
- No new critical events appear in the same window

## Documentation Output

- Symptom, time zone, timeline, log/provider/event IDs, key messages, and reproduction steps
- Export location, likely owner, action taken, and verification result

## References

- Microsoft Event Viewer and Windows event-log documentation
- Company logging, retention, and security-escalation procedures
