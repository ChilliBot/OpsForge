# Microsoft Entra ID Sign-In

## Purpose

Help diagnose Microsoft 365 and Entra sign-in, MFA, Conditional Access, token, and device-registration problems.

## Supported Scope

- Microsoft Entra ID user sign-ins
- Microsoft 365 desktop and browser applications
- MFA, Conditional Access, and joined or registered Windows devices

## Common Symptoms

- Sign-in loops or repeatedly asks for MFA
- Access is blocked by Conditional Access
- One Microsoft 365 app works while another does not
- Windows shows a work-account or device-registration problem

## Initial Questions

- What is the exact account, app, error code, correlation ID, and timestamp?
- Does sign-in work in a private browser window or on another approved device?
- Is the problem limited to one app, network, user, or tenant?
- Were MFA methods, licenses, policies, password, device compliance, or location recently changed?

## Evidence to Collect

- Full error text, request ID, correlation ID, and UTC timestamp
- Entra sign-in log result and Conditional Access details
- MFA method state and authentication-method events
- `dsregcmd /status` output for Windows device registration
- App version, browser test, network, tenant, and device compliance state

## Possible Causes

- Likely: failed or unavailable MFA method
- Likely: Conditional Access or device-compliance requirement
- Possible: stale token, cached account, or app-specific session problem
- Possible: wrong tenant, guest-account state, license, or consent issue
- Unverified: identity-provider, federation, or service-health problem

## Troubleshooting Steps

### Step 1 — Capture the failed sign-in

**Action:** Record the exact error, correlation ID, UTC time, app, account, device, and network.

**Why:** Entra sign-in logs are easiest to use when the failure can be matched exactly.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The failure can be located in the tenant sign-in logs.

**Verification:** Match the user, app, time, request, and result in the log entry.

**Next decision:** Follow the named MFA, Conditional Access, device, or application failure.

### Step 2 — Compare the smallest safe test

**Action:** Try an approved private-browser sign-in and compare another app or device without removing accounts or MFA methods.

**Why:** This separates cached client state from a tenant-side policy or identity problem.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The issue follows either the session, app, device, network, or account.

**Verification:** Repeat the original sign-in after the confirmed cause is addressed.

**Next decision:** Escalate policy, federation, licensing, or device-compliance failures with the sign-in record.

## Stop Conditions

- The user has not been properly verified
- A risky sign-in, impossible travel, token theft, or MFA fatigue is suspected
- The account is privileged, emergency access, or service-owned
- A policy exclusion, MFA reset, or device deletion would be required

## Escalation Criteria

Send suspicious sign-ins and MFA abuse to security. Send Conditional Access, federation, tenant, licensing, and device-compliance issues to their owning teams.

## Resolution Verification

- The original app signs in without a loop or unexpected prompt
- MFA and Conditional Access complete as designed
- The sign-in log records a successful result from the expected device and location
- Access remains correct after closing and reopening the session

## Documentation Output

- User, tenant, app, device, network, UTC time, error, request ID, and correlation ID
- Sign-in result, policy details, MFA/device evidence, action taken, and verification
- Security or service-owner escalation reference where needed

## References

- Microsoft Entra sign-in logs, Conditional Access, MFA, and `dsregcmd` documentation
- Company identity-verification and security-escalation procedures
