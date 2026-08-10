from opsforge.loader import load_playbooks
from opsforge.matcher import match_playbooks
from opsforge.responder import SECTIONS, build_response


def test_response_includes_required_sections():
    matches = match_playbooks("Windows Update fails", load_playbooks())
    response = build_response("Windows Update fails", matches)

    for section in SECTIONS:
        assert f"## {section}" in response
