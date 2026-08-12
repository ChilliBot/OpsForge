# DNS Resolution

## Purpose

Diagnose name-resolution failures without confusing them with general network outages.

## Supported Scope

- Windows 10 and Windows 11 clients
- Domain-joined and workgroup devices
- Internal and public DNS resolution
- VPN-connected clients

## Common Symptoms

- Hostnames fail while IP addresses remain reachable
- Internal names fail but public names resolve
- `nslookup` times out or returns `NXDOMAIN`
- Applications report that a server or domain cannot be found

## Initial Questions

- Which exact hostname fails, and should it resolve internally or publicly?
- Does the failure affect one device, one network, or multiple users?
- Can the destination IP address be reached directly?
- Did the issue begin after a VPN, DHCP, adapter, or DNS-record change?

## Evidence to Collect

- `ipconfig /all` output, including DNS servers and suffix search list
- `Resolve-DnsName <name>` or `nslookup <name>` results
- Results for both a known public name and the affected internal name
- VPN state, active adapters, and the DNS server actually queried
- Relevant DNS Client events from Event Viewer

## Possible Causes

- Likely: incorrect or unreachable DNS server assignment
- Likely: missing, stale, or incorrect DNS record
- Possible: suffix-search or split-DNS configuration problem
- Possible: stale client or resolver cache
- Unverified: firewall, VPN policy, or DNSSEC failure

## Troubleshooting Steps

### Step 1 — Separate DNS from connectivity

**Action:** Test the destination by IP, then query the hostname with `Resolve-DnsName`.

**Why:** Successful IP connectivity with failed name resolution isolates the DNS path.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The test identifies whether connectivity or resolution is failing.

**Verification:** Record both results and the DNS server named in the response.

**Next decision:** If IP connectivity also fails, move to the appropriate network or VPN playbook.

### Step 2 — Validate the assigned resolver

**Action:** Review `ipconfig /all`, then query the assigned DNS server explicitly with `nslookup <name> <server>`.

**Why:** This distinguishes bad client configuration from a resolver or record problem.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** The configured resolver responds with the expected record.

**Verification:** Compare the answer with a known-good device on the same network.

**Next decision:** Correct DHCP, VPN, or adapter configuration if the resolver assignment differs.

### Step 3 — Clear only confirmed stale client state

**Action:** After recording the original result, run `ipconfig /flushdns` and repeat the query.

**Why:** A stale local cache can preserve an outdated negative or incorrect answer.

**Risk level:** Low. **Administrator access:** Usually yes.

**Expected result:** A fresh query returns the current resolver answer.

**Verification:** Re-run the original application test and `Resolve-DnsName`.

**Next decision:** Escalate record or resolver failures to the DNS-owning team with collected evidence.

## Stop Conditions

- The failing name is security-sensitive or appears redirected
- DNS infrastructure changes would be required
- The issue affects production services or many sites
- Required administrative access is unavailable

## Escalation Criteria

Escalate to network/DNS engineering when the assigned resolver is reachable but returns an incorrect answer, times out consistently, or differs across authoritative servers. Escalate VPN-only failures to the remote-access team.

## Resolution Verification

- The affected name resolves to the expected address from the affected client
- Both internal and public test names behave as designed
- The original application succeeds after a new lookup
- Results remain correct after reconnecting the network or VPN

## Documentation Output

- Affected hostname, users, devices, networks, and start time
- Assigned DNS servers and suffixes
- Query commands, answers, response codes, and timestamps
- Confirmed cause, action taken, and post-change verification
- Owning team and escalation reference when unresolved

## References

- Microsoft documentation for `Resolve-DnsName`, `nslookup`, and `ipconfig`
- Organization-approved DNS, DHCP, and VPN architecture documentation
