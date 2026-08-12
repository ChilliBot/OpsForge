# Windows Update

## Purpose

This module helps OpsForge understand, diagnose, and resolve Windows Update issues using evidence-based and low-risk troubleshooting.

It covers failed updates, stuck downloads, installation rollbacks, servicing corruption, and repeated update errors.

---

## Scope

This module applies to:

- Windows workstations
- Enterprise-managed devices
- Feature updates
- Quality updates
- Driver updates delivered through Windows Update

Management platforms such as Intune or Configuration Manager may require additional organization-specific investigation.

---

## How Windows Update Works

Windows Update generally performs these stages:

1. Checks for applicable updates
2. Downloads update files
3. Stages the files
4. Installs the update
5. Restarts when required
6. Verifies or rolls back the installation

Knowing where the failure occurs helps narrow the possible cause.

---

## Common Symptoms

- Update repeatedly fails
- Download remains at the same percentage
- Installation remains pending
- Computer rolls back after restarting
- Windows displays an update error code
- Update history shows repeated failures
- Device becomes slow during servicing
- DISM or SFC reports corruption

---

## Initial Questions

Before recommending repairs, determine:

- What is the exact error code?
- Which update is failing?
- At what stage does it fail?
- How long has the issue existed?
- Is a restart pending?
- Is internet connectivity working?
- Is sufficient disk space available?
- What troubleshooting has already been completed?
- Is the device managed by enterprise update policies?

---

## Evidence to Collect

Collect only the evidence needed for the next decision.

### Windows version

```powershell
winver
```

### Update history

```powershell
Get-WinEvent -FilterHashtable @{LogName='Setup'; ProviderName='Microsoft-Windows-WindowsUpdateClient'} -MaxEvents 50
```

or from Settings:

- Settings > Windows Update > Update history

### Servicing health (DISM)

```powershell
Dism /Online /Cleanup-Image /CheckHealth
Dism /Online /Cleanup-Image /ScanHealth
Dism /Online /Cleanup-Image /RestoreHealth
```

Run as Administrator. `RestoreHealth` can take a while and may require internet access to pull files from Windows Update.

### System file check (SFC)

```powershell
sfc /scannow
```

### Disk space

```powershell
Get-PSDrive C -ErrorAction Stop | Select-Object Used, Free
```

### Pending restart

```powershell
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
```

A `True` result means a reboot is pending and Windows Update may not proceed until the system restarts.

### Relevant Event Viewer logs

- `Windows Logs > System` — look for `WUDFRd`, `Microsoft-Windows-WindowsUpdateClient`
- `Windows Logs > Application` — look for errors related to Windows Update
- `Setup` log (from update history)
- `C:\Windows\Logs\CBS\CBS.log` — servicing log

---

## Possible Causes

Common causes from most likely to least likely:

- Service or component store corruption (likely if DISM or SFC reports corruption)
- Pending restart blocking the update (confirmed if RebootPending returns `True`)
- Insufficient disk space for the update payload
- Windows Update service not running or stuck (`wuauserv`, `bits`)
- Update cache corruption (`SoftwareDistribution`)
- Third-party antivirus or security software interfering
- Enterprise policy or management platform (Intune / ConfigMgr / WSUS) blocking
- Network or proxy issues preventing download
- Driver update failure causing rollback
- Rarely: hardware failure or storage health issue

Each cause should be treated as Unverified until evidence confirms it.

---

## Troubleshooting Steps

### Step 1 — Confirm the error and the stage

**Action**

Ask the user for the exact error code and which stage fails.

**Why**

The error code and stage narrows which component is at fault.

**Risk level**

Low.

**Administrator access**

No.

**Expected result**

A clear picture of which step in the update lifecycle is failing.

**Verification**

You can reproduce or observe the failure in Update history or Event Viewer.

**Next decision**

- Fails at download → check disk space, network, update cache
- Fails at install → check servicing health
- Rolls back → check Event Viewer and driver logs

### Step 2 — Check disk space and pending restart

**Action**

```powershell
Get-PSDrive C -ErrorAction Stop | Select-Object Used, Free
Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
```

**Why**

Lack of space and a pending reboot are common blockers.

**Risk level**

Low.

**Administrator access**

No for Registry read.

**Expected result**

Know whether space is sufficient and whether a restart is pending.

**Verification**

Free space reported; True/False for pending restart.

**Next decision**

- Low space → free space first
- Restart pending → reboot and retry
- Otherwise → Step 3

### Step 3 — Check servicing health (DISM + SFC)

**Action**

```powershell
Dism /Online /Cleanup-Image /CheckHealth
Dism /Online /Cleanup-Image /ScanHealth
Dism /Online /Cleanup-Image /RestoreHealth
sfc /scannow
```

**Why**

Component store corruption is a common cause of repeated update failures.

**Risk level**

Low to medium.

**Administrator access**

Required.

**Expected result**

DISM and SFC report no corruption, or repair it.

**Verification**

Check output of each command.

**Next decision**

- Repaired → retry update
- Cannot repair → possible in-place upgrade or OS repair

### Step 4 — Reset Windows Update components

**Action**

```powershell
net stop wuauserv
net stop bits
Remove-Item -Recurse -Force 'C:\Windows\SoftwareDistribution\Download'
net start wuauserv
net start bits
```

**Why**

A corrupted or stalled update cache is a common cause of repeated failures.

**Risk level**

Medium.

**Administrator access**

Required.

**Expected result**

Services restart cleanly and download cache is cleared.

**Verification**

`net start` reports services started successfully.

**Next decision**

- Retry update
- Still failing → check third-party interference or enterprise policy

### Step 5 — Retry the update and verify

**Action**

After steps 1–4, try the update again from Settings > Windows Update.

**Why**

Confirms whether the fix resolved the original failure.

**Risk level**

Low.

**Administrator access**

No.

**Expected result**

Update downloads, installs, and completes without error.

**Verification**

Update history shows success; system stable.

**Next decision**

- Success → document outcome
- Still fails → escalate

---

## Stop Conditions

Stop when:

- Hardware failure suspected
- Data loss risk present
- Production systems affected
- Required permissions unavailable
- Security concerns discovered
- Corruption persists after Step 4 with no clear next action

---

## Escalation Criteria

Escalate when:

- Production system with no tolerated downtime
- DISM/SFC corruption cannot be repaired
- Enterprise policy or management platform is the cause
- Multiple devices affected
- Driver rollback loop with no known-good driver
- In-place upgrade needed without approval

---

## Resolution Verification

- Failing update installs successfully
- Update history shows completion
- Device stable after restart
- No new issues introduced

---

## Documentation Output

### Incident notes

- Error code and update
- Failure stage
- Evidence collected
- Actions taken
- Result

### Shift handoff

- What was tried
- What remains
- Next recommended action

### Resolution summary

- Root cause (if identified)
- Fix applied
- Verification performed

### Root Cause Analysis

- Timeline
- Evidence chain
- Contributing factors
- Preventive measures

### Escalation notes

- What was escalated
- To whom
- What information was provided

---

## References

- Microsoft Learn: Windows Update Troubleshooter
- Microsoft Learn: DISM tools (DISM.exe) concepts
- Microsoft Learn: SFC /scannow
- Microsoft Learn: CBS log file overview
- Microsoft Support: Fix Windows Update errors
