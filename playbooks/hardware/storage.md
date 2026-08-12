# Storage Health

## Purpose

Work out whether a slow, missing, or unreliable drive is a Windows issue or a real hardware problem.

## Supported Scope

- Windows 10 and Windows 11 computers
- Internal HDD, SATA SSD, and NVMe storage
- System and secondary drives

## Common Symptoms

- The drive disappears, reports errors, or becomes read-only
- Windows freezes during file access or startup
- Disk usage stays near 100 percent
- SMART, firmware, or Event Viewer reports a warning

## Initial Questions

- Is the data backed up, and is anything business-critical on the drive?
- Is the drive visible in BIOS, Disk Management, and Windows?
- Did the problem follow a drop, power loss, update, or storage change?
- Are there unusual clicks, repeated disconnects, or corruption errors?

## Evidence to Collect

- Drive model, serial, firmware, capacity, and connection type
- `Get-PhysicalDisk` health and operational status
- Disk Management layout and free space
- System log events from Disk, Ntfs, StorPort, and stornvme
- Manufacturer-approved diagnostic results

## Possible Causes

- Likely: low free space or heavy workload
- Likely: failing media, controller, cable, or connection
- Possible: file-system corruption or storage-driver problem
- Possible: outdated firmware or thermal throttling

## Troubleshooting Steps

### Step 1 — Protect the data first

**Action:** Confirm backup status and stop write-heavy tests if failure signs are present.

**Why:** Troubleshooting should not turn a recoverable drive into data loss.

**Risk level:** Low. **Administrator access:** No.

**Expected result:** Important data is protected before deeper checks.

**Verification:** Record the last successful backup and restore path.

**Next decision:** Escalate immediately if the drive clicks, disappears, or reports critical health.

### Step 2 — Compare Windows and hardware evidence

**Action:** Review health status, free space, Disk Management, and storage events; run only approved read-only diagnostics.

**Why:** Several independent signals are stronger than one generic SMART result.

**Risk level:** Low. **Administrator access:** Sometimes.

**Expected result:** The issue is narrowed to capacity, file system, driver, connection, or hardware.

**Verification:** Recheck the original operation without running destructive repairs.

**Next decision:** Send confirmed hardware faults to repair or storage support.

## Stop Conditions

- Data is not backed up
- The drive clicks, vanishes, overheats, or reports critical health
- RAID, BitLocker recovery, or production storage is involved
- A repair command could change the disk

## Escalation Criteria

Escalate suspected physical failure to hardware support and important-data recovery to the approved recovery team. Do not initialize, format, or run repair tools on an unprotected drive.

## Resolution Verification

- Health and event logs remain clean during a repeat test
- The original file or startup operation works normally
- Backup completes and the drive remains visible after restart

## Documentation Output

- Device and drive identifiers, symptoms, health results, events, and backup status
- Tests run, risk decisions, confirmed cause, outcome, and repair or recovery owner

## References

- Microsoft storage and `Get-PhysicalDisk` documentation
- Manufacturer-approved diagnostics and company data-recovery policy
