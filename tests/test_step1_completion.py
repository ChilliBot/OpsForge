"""Test Step 1: Make the CLI feel useful - extract playbook sections."""

import subprocess
import sys


def run_opsforge(problem: str) -> str:
    result = subprocess.run(
        [sys.executable, "-m", "opsforge", "ask", problem],
        capture_output=True,
        text=True,
        cwd="C:\\Dev\\opsforge"
    )
    return result.stdout


def test_windows_update_scenario():
    print("\n" + "="*70)
    print("TEST 1: Windows Update Failure Scenario")
    print("="*70)
    
    output = run_opsforge("Windows Update fails with 0x800f081f")
    
    assert "Problem" in output
    assert "Investigation Path" in output
    assert "Windows Update" in output
    assert "Update repeatedly fails" in output
    assert "What is the exact error code?" in output
    
    print("[PASS] Windows Update scenario produces detailed output")
    print("\nOutput:")
    print(output)
    return True


def test_network_scenario():
    print("\n" + "="*70)
    print("TEST 2: Network/Connectivity Scenario")
    print("="*70)
    
    output = run_opsforge("Cannot connect to network")
    
    assert "Investigation Path" in output
    assert "Problem" in output
    
    print("[PASS] Network scenario produces structured output")
    print("\nOutput:")
    print(output)
    return True


def test_response_is_concise():
    print("\n" + "="*70)
    print("TEST 3: Response Conciseness")
    print("="*70)
    
    output = run_opsforge("System is slow")
    
    lines = output.split("\n")
    assert len(lines) < 50, f"Response too long: {len(lines)} lines"
    assert len(output) < 3000, f"Response too long: {len(output)} characters"
    
    print(f"[PASS] Response is concise: {len(lines)} lines, {len(output)} characters")
    print("\nOutput:")
    print(output)
    return True


def test_extraction_functions():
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
    
    assert windows_update is not None
    
    symptoms = extract_symptoms_from_playbook(windows_update)
    assert len(symptoms) > 0
    assert any("fail" in s.lower() for s in symptoms)
    print(f"[PASS] Extracted {len(symptoms)} symptoms")
    
    questions = extract_questions_from_playbook(windows_update)
    assert len(questions) > 0
    print(f"[PASS] Extracted {len(questions)} questions")
    
    evidence = extract_evidence_from_playbook(windows_update)
    assert len(evidence) > 0
    print(f"[PASS] Extracted {len(evidence)} evidence items")
    
    return True


def main():
    print("\n" + "="*70)
    print("STEP 1 COMPLETION VERIFICATION TESTS")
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
            print(f"[FAIL] Test failed: {e}")
        except Exception as e:
            failed += 1
            print(f"[FAIL] Error: {e}")
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print(f"Passed: {passed}/{passed + failed}")
    print(f"Failed: {failed}/{passed + failed}")
    
    if failed == 0:
        print("\n[ALL TESTS PASSED]")
        return 0
    else:
        print(f"\n[FAILED: {failed} test(s)]")
        return 1


if __name__ == "__main__":
    sys.exit(main())
