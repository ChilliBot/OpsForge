from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks
from opsforge.responder import build_response


REQUIRED_SECTIONS = (
    "Common Symptoms",
    "Initial Questions",
    "Evidence to Collect",
    "Troubleshooting Steps",
    "Stop Conditions",
    "Escalation Criteria",
    "Resolution Verification",
    "Documentation Output",
)


def test_networking_playbooks_have_required_sections():
    playbooks = {item.path.name: item for item in load_playbooks()}

    for name in ("dns.md", "dhcp.md", "vpn.md", "wifi.md"):
        content = playbooks[name].content
        for section in REQUIRED_SECTIONS:
            assert f"## {section}" in content, f"{name} is missing {section}"


def test_networking_scenarios_select_expected_playbooks():
    scenarios = {
        "Internal hostname does not resolve but its IP responds": "dns.md",
        "Client has a 169.254 address and cannot renew DHCP": "dhcp.md",
        "VPN authenticates but corporate routes are missing": "vpn.md",
        "Laptop cannot connect to the office Wi-Fi SSID": "wifi.md",
    }

    playbooks = load_playbooks()
    for problem, expected in scenarios.items():
        names = {item.path.name for item in match_playbooks(problem, playbooks)}
        assert expected in names, f"{problem!r} did not select {expected}"


def test_networking_response_stays_terminal_friendly():
    playbooks = load_playbooks()
    matches = match_playbooks("VPN connects but internal DNS fails", playbooks)
    response = build_response("VPN connects but internal DNS fails", matches)

    assert "vpn.md" in response
    assert "dns.md" in response
    assert len(response.splitlines()) < 50
    assert len(response) < 3000
