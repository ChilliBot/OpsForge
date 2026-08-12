from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks


REQUIRED = ("Common Symptoms", "Initial Questions", "Evidence to Collect", "Troubleshooting Steps", "Stop Conditions", "Escalation Criteria", "Resolution Verification", "Documentation Output")


def test_hardware_playbooks_are_complete():
    playbooks = {item.path.name: item for item in load_playbooks()}
    for name in ("storage.md", "memory.md", "bios.md"):
        for section in REQUIRED:
            assert f"## {section}" in playbooks[name].content


def test_hardware_scenarios_match():
    playbooks = load_playbooks()
    scenarios = {
        "NVMe storage drive reports SMART health warning": "storage.md",
        "memory diagnostic reports RAM errors": "memory.md",
        "BIOS firmware update failed and Secure Boot changed": "bios.md",
    }
    for problem, expected in scenarios.items():
        assert expected in {item.path.name for item in match_playbooks(problem, playbooks)}
