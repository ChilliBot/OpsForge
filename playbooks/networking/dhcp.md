# DHCP Address Assignment

## Purpose

Diagnose missing, incorrect, or unstable IPv4 configuration received through DHCP.

## Supported Scope

- Windows 10 and Windows 11 clients
- Wired, wireless, and VPN adapters
- Enterprise and small-network DHCP services

## Common Symptoms

- Address begins with `169.254`
- Client has no default gateway or receives the wrong subnet
- Connectivity returns briefly after reconnecting
- `ipconfig /renew` times out or reports that a DHCP server is unavailable

## Initial Questions

- Is one client affected or are multiple clients on the same VLAN affected?
- Does a known-good device obtain a valid lease on the same connection?
- Is the adapter configured for automatic addressing?
- Did the issue follow a network, VLAN, scope, reservation, or hardware change?

## Evidence to Collect

- Complete `ipconfig /all` output
- Adapter link state, VLAN or SSID, MAC address, and lease timestamps
- `Get-NetIPConfiguration` and DHCP Client event logs
- Result of a known-good client test on the same network segment
- DHCP scope availability and relay information when infrastructure access exists

## Possible Causes

- Likely: exhausted or unavailable DHCP scope
- Likely: client connected to the wrong VLAN or SSID
- Possible: disabled DHCP client service or static adapter configuration
- Possible: relay, switch-port, wireless, or firewall failure
- Unverified: conflicting reservation or duplicate address

## Troubleshooting Steps

### Step 1 — Validate link and current configuration

**Action:** Record `ipconfig /all`, adapter status, and the connected VLAN or SSID.

**Why:** This identifies APIPA addresses, missing options, and configuration drift before changes.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The client shows a valid lease, gateway, and DNS assignment for its segment.

**Verification:** Compare with a known-good device on the same segment.

**Next decision:** Use the Wi-Fi or physical-network path if link state is down.

### Step 2 — Test lease renewal

**Action:** During an approved interruption, run `ipconfig /release` followed by `ipconfig /renew`.

**Why:** A renewal confirms whether the client can complete the DHCP exchange.

**Risk level:** Medium because connectivity is interrupted. **Administrator access:** Usually yes.

**Expected result:** A valid address and lease are issued promptly.

**Verification:** Re-run `ipconfig /all`, ping the gateway, and test DNS resolution.

**Next decision:** Escalate with timestamps and client MAC address if renewal fails.

## Stop Conditions

- Multiple production clients or an entire site are affected
- Network changes would be required
- Releasing the lease would interrupt a critical session
- Duplicate-address or security concerns appear

## Escalation Criteria

Escalate to network services when multiple clients fail, the scope is exhausted, the relay is unreachable, or the server does not observe the client request.

## Resolution Verification

- Client receives the expected address, mask, gateway, DNS servers, and lease duration
- Gateway, DNS, and required application tests succeed
- Configuration remains valid after reconnecting the adapter

## Documentation Output

- Device, user, adapter MAC, location, VLAN or SSID, and impact
- Original and final IP configuration
- Lease-renewal results and timestamps
- Confirmed cause, action, verification, and escalation owner

## References

- Microsoft documentation for `ipconfig` and `Get-NetIPConfiguration`
- Organization-approved DHCP scope and network-segmentation documentation
