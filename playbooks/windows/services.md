# Windows Services

## Purpose

Find out why a Windows service will not start, stops unexpectedly, or leaves an application partly working.

## Supported Scope

- Windows 10 and Windows 11 services
- Built-in and approved third-party services
- Local service dependencies and startup configuration

## Common Symptoms

- A service is stopped or stuck in starting/stopping
- Windows reports error 1053, 1068, 1079, or a logon failure
- An application fails because a required service is unavailable
- A service stops again shortly after restart

## Initial Questions

- What is the service name, display name, state, and exact error?
- Is the service supposed to run on this device?
- Did the issue follow an update, password, policy, application, or configuration change?
- What depends on the service, and what does the service depend on?

## Evidence to Collect

- `Get-Service <name>` and `sc.exe qc <name>` output
- Startup type, service account, executable path, and dependencies
- Service Control Manager events around the failure
- Application-specific logs and recent change history
- Current CPU, memory, disk, and port availability where relevant

## Possible Causes

- Likely: dependency stopped or startup configuration changed
- Likely: service-account password, rights, or permissions problem
- Possible: damaged application files, invalid path, port conflict, or timeout
- Possible: policy, update, resource, or security-product interference

## Troubleshooting Steps

### Step 1 — Read the service configuration

**Action:** Record state, startup type, account, path, dependencies, and nearby Service Control Manager events.

**Why:** Restarting first can hide the original error and does not explain why it stopped.

**Risk level:** Low. **Administrator access:** Usually read-only access is enough.

**Expected result:** The failing dependency, account, path, or application error becomes visible.

**Verification:** Compare the configuration with an approved baseline or known-good device.

**Next decision:** Correct only the confirmed issue through the owning application or support process.

### Step 2 — Restart only when impact is understood

**Action:** If approved, restart the service and watch its events and dependent application.

**Why:** A controlled restart shows whether the failure is persistent while limiting disruption.

**Risk level:** Medium. **Administrator access:** Yes.

**Expected result:** The service reaches Running and stays there.

**Verification:** Check dependencies, the original application, and fresh events.

**Next decision:** Escalate repeated crashes, account failures, or stuck states with logs and configuration.

## Stop Conditions

- The service is tied to security, encryption, backup, database, or production workloads
- Restart impact or dependencies are unclear
- A service-account password change or executable-path edit would be required
- Malware or tampering is suspected

## Escalation Criteria

Send application-owned services to the application team, account/rights failures to identity, and suspicious configuration changes to security.

## Resolution Verification

- Service starts normally and remains stable
- Dependencies and the original application work
- No matching errors return after restart or reboot where appropriate

## Documentation Output

- Service name, device, state, account, startup type, dependencies, errors, and impact
- Change, restart approval, outcome, and owner or escalation reference

## References

- Microsoft Windows Services, Service Control Manager, `Get-Service`, and `sc.exe` documentation
- Company change and service-account procedures
