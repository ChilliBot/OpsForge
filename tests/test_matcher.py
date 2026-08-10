from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks


def test_match_playbooks_finds_windows_update():
    matches = match_playbooks("Windows Update fails with 0x800f081f", load_playbooks())

    assert matches
    assert matches[0].path.name == "windows-update.md"


def test_match_playbooks_finds_vpn_and_dns():
    matches = match_playbooks(
        "VPN connects but internal DNS names do not resolve", load_playbooks()
    )
    names = {match.path.name for match in matches}

    assert "vpn.md" in names
    assert "dns.md" in names
