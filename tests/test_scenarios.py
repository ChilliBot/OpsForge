import pytest

from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks
from opsforge.responder import SECTIONS, build_response


SCENARIOS = (
    ("Windows Update fails with 0x800f081f", {"windows-update.md"}),
    ("VPN connects but internal DNS names do not resolve", {"vpn.md", "dns.md"}),
    ("Printer is stuck in the queue", {"printing.md"}),
    (
        "User cannot sign in to Active Directory because the account is locked",
        {"active-directory.md"},
    ),
    ("NVMe disk health warning", {"storage.md"}),
)


@pytest.mark.parametrize(("problem", "expected"), SCENARIOS)
def test_real_world_scenario(problem, expected):
    matches = match_playbooks(problem, load_playbooks())
    names = {match.path.name for match in matches}
    response = build_response(problem, matches)

    assert expected <= names
    for section in SECTIONS:
        assert f"## {section}" in response
    assert problem in response
    assert "Collect this evidence first" in response
    assert len(response.splitlines()) < 50
    assert len(response) < 3000
