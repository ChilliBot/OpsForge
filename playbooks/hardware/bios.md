# BIOS and Firmware

## Purpose

Diagnose startup, device-detection, and firmware problems without making risky firmware changes too early.

## Supported Scope

- Business Windows desktops, laptops, and workstations
- UEFI settings and manufacturer firmware updates

## Common Symptoms

- Device does not boot or hardware is missing before Windows loads
- Firmware update fails or loops
- Secure Boot, TPM, virtualization, or boot order is wrong
- Problems begin after a BIOS change or reset

## Initial Questions

- What is the exact device model, BIOS version, and error?
- Did the issue begin after an update, reset, battery event, or hardware change?
- Is BitLocker enabled and is the recovery key available?
- Can the current settings be photographed or exported before changes?

## Evidence to Collect

- Model, service tag, BIOS version/date, and update history
- Current boot mode, Secure Boot, TPM, storage mode, and boot order
- BitLocker status and confirmed recovery-key location
- Firmware logs, error text, and manufacturer diagnostic results
- Power, dock, battery, and recently changed hardware details

## Possible Causes

- Likely: incorrect or reset firmware setting
- Possible: failed, interrupted, or incompatible update
- Possible: CMOS battery, power, dock, or peripheral problem
- Possible: motherboard or detected-device failure

## Troubleshooting Steps

### Step 1 — Record before changing

**Action:** Capture the current version, settings, error, BitLocker state, and recent changes.

**Why:** Firmware changes can affect boot, encryption, and device detection.

**Risk level:** Low. **Administrator access:** Firmware access may be restricted.

**Expected result:** There is a safe baseline and recovery path.

**Verification:** Confirm the recovery key and approved firmware package before proceeding.

**Next decision:** Stop if recovery information or stable power is unavailable.

### Step 2 — Apply the smallest approved correction

**Action:** Correct only the confirmed setting or use the manufacturer-approved update method with stable AC power.

**Why:** Broad resets can create unrelated boot and security problems.

**Risk level:** High for updates; medium for settings. **Administrator access:** Yes.

**Expected result:** Firmware completes normally and the expected hardware or boot path returns.

**Verification:** Re-enter firmware, confirm settings/version, then boot Windows and check BitLocker and Device Manager.

**Next decision:** Escalate failed recovery or suspected board faults.

## Stop Conditions

- BitLocker recovery key is unavailable
- Power is unstable or the battery cannot support the update
- Firmware package, model, or rollback support is uncertain
- The device shows heat, liquid, or electrical damage

## Escalation Criteria

Escalate failed flashes, boot blocks, firmware passwords, and suspected motherboard faults to authorized hardware support.

## Resolution Verification

- Firmware reports the expected version and settings
- Windows boots normally and encryption remains healthy
- The missing device or original feature works after a cold restart

## Documentation Output

- Device identifiers, old/new version, settings changed, recovery-key confirmation, outcome, and escalation reference

## References

- Manufacturer service manual and firmware release notes
- Microsoft BitLocker, Secure Boot, and TPM guidance
