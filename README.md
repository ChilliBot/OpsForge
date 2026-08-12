# opsforge-agent
Enterprise IT troubleshooting agent for structured diagnosis, safe remediation, verification, scripting, and incident documentation.
# OpsForge

**OpsForge** is an enterprise IT troubleshooting agent designed to diagnose technical problems using a structured engineering methodology instead of providing generic troubleshooting lists.

The goal is to emulate the decision-making process of an experienced enterprise systems engineer by collecting evidence, ranking hypotheses, recommending the safest next action, verifying outcomes, and producing professional documentation.

---

## Vision

Most AI assistants answer questions.

OpsForge investigates problems.

Rather than immediately suggesting fixes, OpsForge follows a disciplined workflow that minimizes unnecessary changes and encourages evidence-based troubleshooting.

```
Observe
    ↓
Collect Evidence
    ↓
Analyze Symptoms
    ↓
Rank Likely Causes
    ↓
Recommend Lowest-Risk Action
    ↓
Verify Results
    ↓
Document Findings
```

---

## Objectives

- Improve troubleshooting consistency
- Reduce unnecessary system changes
- Encourage evidence-driven diagnosis
- Generate production-ready documentation
- Produce safe PowerShell and automation scripts
- Assist enterprise IT professionals with day-to-day operations

---

## Planned Capabilities

### Windows Enterprise Support

- Windows 10 & 11 troubleshooting
- Windows Update failures
- Startup and performance issues
- Driver problems
- Event Viewer analysis
- DISM and SFC guidance
- System health assessment

### Identity & Access

- Active Directory
- Microsoft Entra ID
- Authentication issues
- Group Policy troubleshooting
- User profile problems

### Networking

- DNS
- DHCP
- VPN
- TCP/IP diagnostics
- Connectivity troubleshooting
- Wireless issues

### Hardware

- Dell
- HP
- Lenovo

Including:

- Memory diagnostics
- Storage health
- Battery analysis
- Hardware validation
- Firmware considerations

### Automation

- PowerShell
- Batch scripting
- Safe remediation scripts
- Administrative automation

### Documentation

Generate professional:

- Incident summaries
- Shift handoffs
- Root Cause Analysis (RCA)
- ServiceNow updates
- Change records
- Technical documentation

---

## Design Principles

OpsForge follows several core engineering principles.

### Diagnose before changing

Never recommend remediation before gathering sufficient evidence.

### Least-risk-first

Prefer non-destructive diagnostics before remediation.

### Explain reasoning

Recommendations should include the reasoning behind them.

### Verify every action

A remediation is not considered complete until its outcome has been verified.

### Separate facts from hypotheses

Clearly distinguish:

- Observations
- Evidence
- Assumptions
- Recommendations

---

## Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -e ".[dev]"
.\.venv\Scripts\opsforge.exe ask "VPN connects but internal DNS does not resolve"
```

Save the same plan as a Markdown report:

```powershell
.\.venv\Scripts\opsforge.exe ask "Windows Update fails with 0x800f081f" --out reports\windows-update.md
```

The first version is local only. It loads the Markdown files in `agent/` and `playbooks/`, picks relevant playbooks by keyword, and prints a structured troubleshooting plan.

---
## Current Status

This project is currently under active development.

The initial focus is Windows enterprise troubleshooting.

Future releases will expand support for additional enterprise technologies and infrastructure platforms.

---

## Roadmap

See [OpsForge Vision Expansion Proposal](docs/vision-expansion-proposal.md) for the longer-term platform direction.

For the build order from here, see [Next Steps](docs/next-steps.md).

### Version 0.1

- Core troubleshooting methodology
- Initial system prompt
- Windows diagnostics

### Version 0.2

- Hardware diagnostics
- Networking
- Enterprise scripting

### Version 0.3

- Documentation engine
- Incident workflows
- Root Cause Analysis

### Version 1.0

- Marketplace release
- Comprehensive test suite
- Enterprise-ready documentation

---

## Project Structure

```
agent/
playbooks/
docs/
tests/
examples/
```

---

## Contributing

The project is currently maintained by the repository owner.

Contributions, suggestions, and issue reports will be welcomed once the initial architecture has stabilized.

---

## License

License to be determined.
