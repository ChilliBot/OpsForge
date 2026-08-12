# Next Steps

This is the order I want to build OpsForge in from here.

## 1. Make the CLI feel useful

The first CLI is in place. Next, the output should use more of the matched playbooks instead of only listing them.

The next pass should:

- pull useful sections from matched playbooks
- show the first evidence to collect
- keep the response short enough to read in a terminal
- avoid pretending it knows the root cause before evidence is gathered

## 2. Improve playbook matching

The current matcher is simple on purpose. It works well enough to prove the idea, but it should get better before adding AI.

Good next improvements:

- add keywords or aliases for each playbook
- avoid weak matches that only share common words
- show why a playbook matched
- keep matching local and testable

## 3. Fill in the empty playbooks

**Status: Complete.** The current Windows, networking, hardware, identity, printing, and documentation placeholders now have practical troubleshooting content and matching tests.

Several playbooks exist as placeholders. Before adding more features, the main Windows, networking, hardware, identity, and documentation playbooks should have enough content to be useful.

A good playbook should include:

- common symptoms
- questions to ask first
- evidence to collect
- low-risk checks
- verification steps
- notes for documentation

## 4. Add saved reports

**Status: Complete.** Use `--out` to save the same Markdown plan shown in the terminal. Missing parent folders are created automatically.

Once the CLI output is useful, add an option to save it.

Example:

```powershell
opsforge ask "Windows Update fails with 0x800f081f" --out reports/windows-update.md
```

This makes OpsForge useful for handoffs, tickets, and incident notes.

## 5. Add simple scenarios for testing

**Status: Complete.** The test suite now covers the five starter scenarios below, including playbook selection and the response format shown in the terminal.

Tests should not only check functions. They should also cover real troubleshooting examples.

Start with a few small scenarios:

- Windows Update failure
- VPN connects but DNS fails
- printer stuck in queue
- user cannot sign in
- disk health warning

Each scenario should check that OpsForge picks the right playbooks and keeps the response format consistent.

## 6. Add AI later, not first

AI should sit on top of the local structure, not replace it.

Before adding an AI provider, the local CLI should already be able to:

- load the docs
- match the right playbooks
- produce a useful response
- pass tests without API keys

When AI is added, it should be optional.

## 7. Only then think about a UI

A web or desktop UI should come after the CLI is useful. The CLI gives the project a stable core that a UI can call later.

For now, the best path is:

```text
better CLI -> better playbooks -> saved reports -> optional AI -> UI
```
