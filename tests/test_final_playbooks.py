from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks


REQUIRED = ("Common Symptoms", "Initial Questions", "Evidence to Collect", "Troubleshooting Steps", "Stop Conditions", "Escalation Criteria", "Resolution Verification", "Documentation Output")


def test_printing_and_documentation_playbooks_are_complete():
    playbooks = {item.path.name: item for item in load_playbooks()}
    for name in ("printing.md", "documentation.md"):
        for section in REQUIRED:
            assert f"## {section}" in playbooks[name].content


def test_final_playbook_scenarios_match():
    playbooks = load_playbooks()
    scenarios = {
        "printer queue is stuck and the Windows spooler reports an error": "printing.md",
        "write documentation for the incident handoff and resolution notes": "documentation.md",
    }
    for problem, expected in scenarios.items():
        assert expected in {item.path.name for item in match_playbooks(problem, playbooks)}


def test_no_current_playbooks_are_placeholders():
    for playbook in load_playbooks():
        if playbook.path.name == "index.md" or "templates" in playbook.path.parts:
            continue
        for section in REQUIRED:
            assert f"## {section}" in playbook.content, f"{playbook.path} is missing {section}"
