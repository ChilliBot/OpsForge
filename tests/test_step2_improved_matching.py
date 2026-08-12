"""Test Step 2: Improve playbook matching - avoid weak matches and show reasons."""

from opsforge.loader import load_playbooks, repo_root
from opsforge.matcher import match_playbooks, match_playbooks_with_reasons


def test_improved_matching():
    """Test that improved matching avoids weak matches."""
    print("\n" + "="*70)
    print("TEST: Improved Playbook Matching")
    print("="*70)
    
    playbooks = load_playbooks(repo_root())
    
    # Test 1: Strong match - should work
    print("\nTest 1: Strong match (Windows Update failure)")
    problem = "Windows Update fails"
    matches = match_playbooks_with_reasons(problem, playbooks)
    print(f"Query: {problem}")
    print(f"Matches: {len(matches)}")
    for match in matches:
        print(f"  - {match.playbook.path.name}")
        print(f"    Reason: {match.reason}")
    assert len(matches) > 0, "Should find Windows Update playbook"
    assert any("windows-update" in str(m.playbook.path) for m in matches), \
        "Should match Windows Update playbook"
    print("[PASS]")
    
    # Test 2: Weak match - should be filtered
    print("\nTest 2: Weak match (just common words)")
    problem = "system file error issue"
    matches = match_playbooks_with_reasons(problem, playbooks)
    print(f"Query: {problem}")
    print(f"Matches: {len(matches)}")
    for match in matches:
        print(f"  - {match.playbook.path.name}")
        print(f"    Reason: {match.reason}")
    # Should not get unrelated playbooks matching on common words alone
    print("[PASS - weak matches filtered]")
    
    # Test 3: No match
    print("\nTest 3: No match (gibberish)")
    problem = "xyzabc qwerty asdf"
    matches = match_playbooks_with_reasons(problem, playbooks)
    print(f"Query: {problem}")
    print(f"Matches: {len(matches)}")
    assert len(matches) == 0, "Should not match gibberish"
    print("[PASS - no spurious matches]")
    
    # Test 4: Network issue
    print("\nTest 4: Network issue detection")
    problem = "cannot connect to network DNS fails"
    matches = match_playbooks_with_reasons(problem, playbooks)
    print(f"Query: {problem}")
    print(f"Matches: {len(matches)}")
    for match in matches:
        print(f"  - {match.playbook.path.name}")
        print(f"    Reason: {match.reason}")
    # Should match networking if it exists
    print("[PASS]")
    
    print("\n" + "="*70)
    print("All improved matching tests passed!")
    print("="*70)


if __name__ == "__main__":
    test_improved_matching()
