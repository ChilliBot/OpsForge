from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks


REQUIRED = ("Common Symptoms", "Initial Questions", "Evidence to Collect", "Troubleshooting Steps", "Stop Conditions", "Escalation Criteria", "Resolution Verification", "Documentation Output")


def test_identity_playbooks_are_complete():
    playbooks = {item.path.name: item for item in load_playbooks()}
    for name in ("active-directory.md", "entra-id.md"):
        for section in REQUIRED:
            assert f"## {section}" in playbooks[name].content


def test_identity_scenarios_match():
    playbooks = load_playbooks()
    scenarios = {
        "Active Directory account locks out and Kerberos sign-in fails": "active-directory.md",
        "Entra ID MFA sign-in blocked by Conditional Access": "entra-id.md",
    }
    for problem, expected in scenarios.items():
        assert expected in {item.path.name for item in match_playbooks(problem, playbooks)}
