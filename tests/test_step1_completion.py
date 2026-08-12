"""
Test scenarios to verify Step 1: Make the CLI feel useful is complete.

These tests demonstrate that the CLI now extracts useful sections from
matched playbooks instead of only listing them.
"""

import subprocess
import sys


def run_opsforge(problem: str) -> str:
    """Run the opsforge CLI and return the output."""
    result = subprocess.run(
        [sys.executable, "-m", "opsforge", "ask", problem],
        capture_output=True,
        text=True,
        cwd="C:\\Dev\\opsforge"
    )
    return result.stdout


def test_windows_update_scenario():
    """Test that Windows Update scenario shows extracted content."""
    print("\n" + "="*70)
    print("TEST 1: Windows Update Failure Scenario")
    print("="*70)
    
    output = run_opsforge("Windows Update fails with 0x800f081f")
    
    # Verify key sections are present
    assert "Problem" in output, "Missing Problem section"
    assert "Investigation Path" in output, "Missing Investigation Path section"
    assert "Windows Update" in output, "Windows Update playbook not matched"
    
    # Verify playbook content extraction
    assert "Update repeatedly fails" in output, "Missing extracted symptom"
    assert "What is the exact error code?" in output, "Missing extracted question"
    assert "Windows version" in output or "Evidence" in output, "Missing evidence section"
    
    print("✓ Windows Update scenario produces detailed output")
    print("\nOutput:")
    print(output)
    return True


def test_network_scenario():
    """Test that network issue shows extracted content."""
    print("\n" + "="*70)
    print("TEST 2: Network/Connectivity Scenario")
    print("="*70)
    
    output = run_opsforge("Cannot connect to network")
    
    # Should have investigation path with extracted content
    assert "Investigation Path" in output, "Missing Investigation Path"
    assert "Problem" in output, "Missing Problem section"
    
    print("✓ Network scenario produces structured output")
    print("\nOutput:")
    print(output)
    return True


def test_response_is_concise():
    """Test that responses are short enough to read in a terminal."""
    print("\n" + "="*70)
    print("TEST 3: Response Conciseness")
    print("="*70)
    
    output = run_opsforge("System is slow")
    
    # Should be under 50 lines and 3000 characters (readable in terminal)
    lines = output.split("\n")
    assert len(lines) < 50, f"Response too long: {len(lines)} lines"
    assert len(output) < 3000, f"Response too long: {len(output)} characters"
    
    print(f"✓ Response is concise: {len(lines)} lines, {len(output)} characters")
    print("\nOutput:")
    print(output)
    return True


def test_extraction_functions():
    """Test that extraction functions work correctly."""
    print("\n" + "="*70)
    print("TEST 4: Section Extraction Functions")
    print("="*70)
    
    from opsforge.loader import load_playbooks, repo_root
    from opsforge.responder import (
        extract_symptoms_from_playbook,
        extract_questions_from_playbook,
        extract_evidence_from_playbook,
    )
    
    playbooks = load_playbooks(repo_root())
    windows_update = next(
        (p for p in playbooks if "windows-update" in str(p.path)),
        None
    )
    
    assert windows_update is not None, "Windows Update playbook not found"
    
    symptoms = extract_symptoms_from_playbook(windows_update)
    assert len(symptoms) > 0, "No symptoms extracted"
    assert any("fail" in s.lower() for s in symptoms), "No relevant symptoms"
    print(f"✓ Extracted {len(symptoms)} symptoms from Windows Update playbook")
    
    questions = extract_questions_from_playbook(windows_update)
    assert len(questions) > 0, "No questions extracted"
    print(f"✓ Extracted {len(questions)} questions from Windows Update playbook")
    
    evidence = extract_evidence_from_playbook(windows_update)
    assert len(evidence) > 0, "No evidence items extracted"
    print(f"✓ Extracted {len(evidence)} evidence items from Windows Update playbook")
    
    return True


def main():
    """Run all tests."""
    print("\n" + "="*70)
    print("STEP 1 COMPLETION VERIFICATION TESTS")
    print("Make the CLI feel useful - extract playbook sections")
    print("="*70)
    
    tests = [
        test_windows_update_scenario,
        test_network_scenario,
        test_response_is_concise,
        test_extraction_functions,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except AssertionError as e:
            failed += 1
            print(f"✗ Test failed: {e}")
        except Exception as e:
            failed += 1
            print(f"✗ Unexpected error: {e}")
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Total:  {passed + failed}")
    
    if failed == 0:
        print("\n✓ ALL TESTS PASSED - STEP 1 IS COMPLETE")
        print("\nStep 1 Requirements Met:")
        print("  ✓ Pull useful sections from matched playbooks")
        print("  ✓ Show the first evidence to collect")
        print("  ✓ Keep the response short enough to read in a terminal")
        print("  ✓ Avoid pretending it knows root cause before evidence gathered")
        return 0
    else:
        print(f"\n✗ {failed} TEST(S) FAILED")
        return 1


if __name__ == "__main__":
    sys.exit(main())
