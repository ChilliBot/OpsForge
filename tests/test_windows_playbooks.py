from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks


REQUIRED = ("Common Symptoms", "Initial Questions", "Evidence to Collect", "Troubleshooting Steps", "Stop Conditions", "Escalation Criteria", "Resolution Verification", "Documentation Output")


def test_windows_support_playbooks_are_complete():
    playbooks = {item.path.name: item for item in load_playbooks()}
    for name in ("event-viewer.md", "services.md", "registry.md"):
        for section in REQUIRED:
            assert f"## {section}" in playbooks[name].content


def test_windows_support_scenarios_match():
    playbooks = load_playbooks()
    scenarios = {
        "Event Viewer shows a repeating application crash event ID": "event-viewer.md",
        "Windows service fails to start because a dependency stopped": "services.md",
        "Registry value is overwritten by Group Policy": "registry.md",
    }
    for problem, expected in scenarios.items():
        assert expected in {item.path.name for item in match_playbooks(problem, playbooks)}
