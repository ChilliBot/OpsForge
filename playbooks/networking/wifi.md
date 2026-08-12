# Wi-Fi Connectivity

## Purpose

Diagnose wireless discovery, association, authentication, signal, and roaming problems.

## Supported Scope

- Windows 10 and Windows 11 clients
- Enterprise and pre-shared-key wireless networks
- Managed laptops and approved wireless adapters

## Common Symptoms

- Expected SSID is missing
- Client cannot connect or repeatedly prompts for credentials
- Connection is slow, unstable, or drops while roaming
- Wi-Fi connects but receives no valid IP configuration

## Initial Questions

- Is one device, one access point, or a wider area affected?
- Can the device connect to another approved network?
- What SSID, location, signal level, and error are observed?
- Did the issue follow a driver, profile, password, certificate, or network change?

## Evidence to Collect

- `netsh wlan show interfaces` and `netsh wlan show drivers`
- WLAN report from `netsh wlan show wlanreport`
- Adapter model, driver version, radio state, and power state
- SSID, BSSID, band, channel, signal, and authentication type
- `ipconfig /all` after association

## Possible Causes

- Likely: weak signal, interference, or access-point issue
- Likely: stale profile or authentication failure
- Possible: driver, radio, or power-management problem
- Possible: DHCP or VLAN failure after successful association

## Troubleshooting Steps

### Step 1 — Classify the wireless stage

**Action:** Check radio state, visible networks, interface state, signal, and the exact connection error.

**Why:** Discovery, association, authentication, and IP assignment require different actions.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The failure is isolated to a specific stage.

**Verification:** Compare with a known-good client in the same location.

**Next decision:** Use the DHCP playbook if association succeeds but addressing fails.

### Step 2 — Validate profile and adapter health

**Action:** Review the saved profile, driver version, WLAN events, and approved authentication requirements before removing or changing anything.

**Why:** Evidence prevents destructive profile resets and identifies certificate or driver failures.

**Risk level:** Low. **Administrator access:** Sometimes.

**Expected result:** Profile, adapter, and authentication settings match the approved configuration.

**Verification:** Reconnect and confirm stable association plus valid IP configuration.

**Next decision:** Escalate infrastructure patterns or approved-profile mismatches to the owning team.

## Stop Conditions

- Removing a profile would erase unavailable credentials or certificates
- Multiple users, access points, or a whole site are affected
- Hardware damage or suspicious wireless behavior is suspected

## Escalation Criteria

Escalate broad signal, channel, roaming, or access-point failures to wireless engineering; escalate certificate or identity failures to the owning identity team.

## Resolution Verification

- Client consistently discovers and joins the expected SSID
- Authentication completes and valid DHCP/DNS settings are assigned
- Original application works and the connection remains stable while stationary or roaming as applicable

## Documentation Output

- Device, adapter, driver, user, SSID, BSSID, location, signal, and time
- Failure stage, exact error, and WLAN evidence
- Changes made, final IP configuration, stability test, and escalation owner

## References

- Microsoft documentation for `netsh wlan` and Windows wireless diagnostics
- Organization-approved WLAN, certificate, and authentication standards
