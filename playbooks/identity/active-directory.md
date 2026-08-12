# Active Directory Sign-In and Access

## Purpose

Help narrow down domain sign-in, lockout, password, group membership, and computer trust problems without making risky account changes.

## Supported Scope

- Windows domain accounts and domain-joined computers
- On-premises Active Directory
- Kerberos, LDAP, group membership, and computer trust

## Common Symptoms

- A user cannot sign in to a domain computer
- An account keeps locking out
- Access is still wrong after a password or group change
- Windows reports that the trust relationship failed

## Initial Questions

- What is the exact username, device, error, and time of failure?
- Can the user sign in elsewhere, and can another user sign in on this device?
- Is the device on the corporate network or connected through VPN?
- Was the password, account, group membership, computer object, or time recently changed?

## Evidence to Collect

- Username, device name, domain, site, and timestamp
- Account enabled, locked, expired, and password-expiry state
- Domain controller used by the client and basic DNS/time health
- Relevant Security, Kerberos, GroupPolicy, and Netlogon events
- `whoami /all`, `gpresult /r`, and `nltest /dsgetdc:<domain>` where appropriate

## Possible Causes

- Likely: locked, disabled, expired, or mistyped account credentials
- Likely: stale credentials, group token, or replication delay
- Possible: DNS, time skew, domain-controller reachability, or VPN issue
- Possible: broken computer trust or duplicate/stale computer object
- Unverified: policy, delegation, or permissions problem

## Troubleshooting Steps

### Step 1 — Separate the user from the device

**Action:** Check whether the user works on another approved device and whether another user works on the affected device.

**Why:** This quickly separates an account problem from a computer, network, or trust problem.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The failure follows either the user, the device, or the location.

**Verification:** Record both test results and their timestamps.

**Next decision:** Follow the account path if the user fails everywhere; follow the device path if other accounts also fail there.

### Step 2 — Check identity basics before changing anything

**Action:** Confirm account state, domain-controller reachability, DNS, system time, and recent group or password changes.

**Why:** These checks explain most sign-in failures without resets or object recreation.

**Risk level:** Low. **Administrator access:** Directory read access may be required.

**Expected result:** The account is usable and the client can find and trust a domain controller.

**Verification:** Reproduce the original sign-in or access check after the confirmed issue is corrected.

**Next decision:** Escalate replication, trust, policy, or repeated lockout issues with the evidence gathered.

## Stop Conditions

- The account is privileged, service-owned, shared, or tied to a critical workload
- A compromise, unusual sign-in, or deliberate lockout is suspected
- Fixing the issue would require deleting objects, forcing replication, or resetting trust
- The user has not been properly verified

## Escalation Criteria

Send suspected compromise and unexplained privileged-account activity to security. Send replication, trust, Kerberos, and directory-object problems to the AD team.

## Resolution Verification

- The user signs in using the expected domain path
- Required resources open with the correct access
- Lockouts do not return during the agreed observation period
- Group or password changes are visible on the expected domain controllers

## Documentation Output

- User, device, location, error, timestamp, and business impact
- Account state, domain controller, DNS/time checks, events, and comparison tests
- Change made, verification, and escalation or ticket reference

## References

- Microsoft Active Directory, Kerberos, Netlogon, and Group Policy documentation
- Company identity-verification and privileged-account procedures
