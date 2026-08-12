# Memory Problems

## Purpose

Check whether crashes, corruption, or failed startup point to bad or incompatible system memory.

## Supported Scope

- Windows desktops, laptops, and workstations
- Soldered and replaceable RAM
- Recent upgrades and intermittent failures

## Common Symptoms

- Random blue screens, restarts, or application crashes
- Memory diagnostics report errors
- The system sees less RAM than installed
- Problems begin after a RAM or BIOS change

## Initial Questions

- What changed before the problem started?
- Are crashes tied to load, temperature, sleep, or one application?
- Does BIOS report the expected capacity?
- Is the memory vendor-approved for the device?

## Evidence to Collect

- Device model, BIOS version, installed and usable memory
- Crash codes and dump-file timestamps
- Windows Memory Diagnostic or manufacturer test results
- Module layout, part numbers, and recent hardware changes
- Relevant WHEA and Kernel-Power events

## Possible Causes

- Likely: failing or poorly seated memory
- Possible: incompatible modules, timings, or mixed kits
- Possible: BIOS configuration or firmware issue
- Possible: motherboard, CPU memory-controller, heat, or power fault

## Troubleshooting Steps

### Step 1 — Confirm the pattern

**Action:** Compare crash times, codes, installed capacity, and recent changes.

**Why:** Memory-like crashes can also come from drivers, storage, or power.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** Evidence either supports memory involvement or points elsewhere.

**Verification:** Record repeatable conditions and diagnostic results.

**Next decision:** Run an approved memory diagnostic when downtime is available.

### Step 2 — Use approved hardware isolation

**Action:** If policy and warranty allow, have qualified staff reseat or test supported modules one at a time.

**Why:** Isolation identifies a module, slot, or compatibility problem.

**Risk level:** Medium. **Administrator access:** Hardware access required.

**Expected result:** A specific configuration reproduces or clears the error.

**Verification:** Repeat diagnostics and the original workload.

**Next decision:** Replace the confirmed part or escalate the slot/controller fault.

## Stop Conditions

- The device is under warranty or not approved for opening
- BitLocker recovery information is unavailable before firmware work
- Hardware damage, swelling, heat, or electrical risk is present

## Escalation Criteria

Escalate repeatable diagnostic errors, soldered-memory faults, or slot/controller problems to hardware support.

## Resolution Verification

- BIOS and Windows report the expected memory
- Approved diagnostics pass repeatedly
- The original workload completes without crashes or WHEA errors

## Documentation Output

- Device, BIOS, module layout, crash evidence, diagnostic results, changes, and final verification

## References

- Microsoft Windows Memory Diagnostic guidance
- Manufacturer service manual and approved-parts list
