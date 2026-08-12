# VPN Connectivity

## Purpose

Diagnose VPN connection, routing, authentication, and internal-resource failures safely.

## Supported Scope

- Windows remote-access clients
- User and device tunnels
- Full-tunnel and split-tunnel configurations

## Common Symptoms

- VPN fails during authentication or negotiation
- Tunnel connects but internal resources are unreachable
- Internal DNS names fail only while remote
- Connection drops or repeatedly reconnects

## Initial Questions

- What client, profile, gateway, and exact error are involved?
- Does the tunnel connect, authenticate, and receive an address?
- Are all internal resources affected or only one service?
- Does another user or network reproduce the failure?

## Evidence to Collect

- Client version, profile name, error text, and timestamps
- `ipconfig /all`, `route print`, and `Get-NetIPConfiguration`
- Internal hostname and direct-IP test results
- VPN client and Windows event logs
- MFA, certificate, system time, and account state

## Possible Causes

- Likely: expired credentials, certificate, or failed MFA
- Likely: missing route or incorrect DNS assignment
- Possible: client/profile mismatch or gateway outage
- Possible: local firewall, captive portal, or ISP filtering

## Troubleshooting Steps

### Step 1 — Identify the failing stage

**Action:** Capture the exact error and determine whether failure occurs before authentication, during tunnel setup, or after connection.

**Why:** Each stage has a different owner and evidence path.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The failure is classified as authentication, tunnel, routing, DNS, or application-specific.

**Verification:** Correlate the client timestamp with available logs.

**Next decision:** Follow the matching identity, network, or DNS path.

### Step 2 — Validate post-connect configuration

**Action:** After connecting, record assigned addresses, DNS servers, and routes; test one internal target by name and IP.

**Why:** This separates tunnel health from routing and name resolution.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** Required corporate routes and resolvers are present.

**Verification:** The approved internal target works by both name and IP.

**Next decision:** Escalate missing routes or DNS options with the captured profile and gateway.

## Stop Conditions

- Certificate, account compromise, or suspicious gateway warnings appear
- Changes to production VPN policy or routing are required
- Many users or a business-critical service are affected

## Escalation Criteria

Escalate authentication failures to identity/security and tunnel, route, gateway, or split-DNS failures to remote-access engineering.

## Resolution Verification

- Tunnel connects without warnings and remains stable
- Expected address, routes, and DNS servers are assigned
- Original internal resource works by its supported name
- Reconnection succeeds from the affected external network

## Documentation Output

- User, device, client/profile, gateway, network, and timestamps
- Exact error and failing stage
- Address, route, DNS, name/IP test, and log evidence
- Cause, action, verification, and escalation reference

## References

- Microsoft Windows VPN troubleshooting documentation
- Organization-approved VPN, identity, certificate, and routing standards
