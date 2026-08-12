from __future__ import annotations

import re

from .loader import MarkdownDocument
from .matcher import Match


SECTIONS = ("Problem", "Investigation Path", "Next Steps")


def extract_section(content: str, section_name: str) -> str | None:
    """Extract markdown section by heading name."""
    pattern = rf"^(#+)\s+{re.escape(section_name)}\s*$"
    lines = content.splitlines()
    
    section_start = None
    heading_level = None
    
    for i, line in enumerate(lines):
        match = re.match(pattern, line, re.IGNORECASE)
        if match:
            section_start = i + 1
            heading_level = len(match.group(1))
            break
    
    if section_start is None:
        return None
    
    section_lines = []
    for i in range(section_start, len(lines)):
        line = lines[i]
        if line.startswith("#"):
            heading_match = re.match(r"^(#+)", line)
            if heading_match and len(heading_match.group(1)) <= heading_level:
                break
        section_lines.append(line)
    
    content = "\n".join(section_lines).strip()
    return content if content else None


def extract_symptoms_from_playbook(playbook: MarkdownDocument) -> list[str]:
    """Get Common Symptoms from playbook."""
    symptoms_text = extract_section(playbook.content, "Common Symptoms")
    if not symptoms_text:
        return []
    
    items = []
    for line in symptoms_text.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(line[2:].strip())
    return items[:3]


def extract_questions_from_playbook(playbook: MarkdownDocument) -> list[str]:
    """Get Initial Questions from playbook."""
    questions_text = extract_section(playbook.content, "Initial Questions")
    if not questions_text:
        return []
    
    items = []
    for line in questions_text.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(line[2:].strip())
    return items[:3]


def extract_evidence_from_playbook(playbook: MarkdownDocument) -> list[str]:
    """Get Evidence to Collect from playbook."""
    evidence_text = extract_section(playbook.content, "Evidence to Collect")
    if not evidence_text:
        return []
    
    items = []
    for line in evidence_text.splitlines():
        line = line.strip()
        if line.startswith("- ") and not line.startswith("  "):
            items.append(line[2:].strip())
        elif line.startswith("### "):
            items.append(line[4:].strip())
    return items[:3]


def build_playbook_insights(matches: list[Match] | list[MarkdownDocument]) -> str:
    """Build investigation path from playbook content and match reasons."""
    if not matches:
        return "No specific playbook matched. Start with the general methodology."
    
    lines = []
    
    lines.append("**Matched playbooks:**")
    
    for item in matches:
        if isinstance(item, Match):
            lines.append(f"- {display_path(item.playbook)}")
            lines.append(f"  (matched: {item.reason})")
            playbook = item.playbook
        else:
            lines.append(f"- {display_path(item)}")
            playbook = item
    
    lines.append("")
    
    if matches:
        pb = matches[0].playbook if isinstance(matches[0], Match) else matches[0]
        
        symptoms = extract_symptoms_from_playbook(pb)
        if symptoms:
            lines.append("**Look for these symptoms:**")
            for symptom in symptoms:
                lines.append(f"- {symptom}")
            lines.append("")
        
        questions = extract_questions_from_playbook(pb)
        if questions:
            lines.append("**Ask these questions first:**")
            for question in questions:
                lines.append(f"- {question}")
            lines.append("")
        
        evidence = extract_evidence_from_playbook(pb)
        if evidence:
            lines.append("**Collect this evidence first:**")
            for item in evidence:
                lines.append(f"- {item}")
            lines.append("")
    
    return "\n".join(lines).rstrip()


def build_response(problem: str, playbooks: list[MarkdownDocument]) -> str:
    """Build troubleshooting plan from matched playbooks."""
    insights = build_playbook_insights(playbooks)
    
    next_steps = [
        "Collect the evidence listed above.",
        "Compare your findings against the playbooks.",
        "Try the lowest-risk diagnostic action first.",
        "Verify the result and document your findings.",
    ]

    return "\n\n".join(
        [
            "# OpsForge Troubleshooting Plan",
            f"## Problem\n\n{problem.strip()}",
            f"## Investigation Path\n\n{insights}",
            "## Next Steps\n\n"
            + "\n".join(f"{index}. {step}" for index, step in enumerate(next_steps, 1)),
        ]
    )


def build_response_with_reasons(
    problem: str, matches: list[Match]
) -> str:
    """Build troubleshooting plan with match explanations."""
    insights = build_playbook_insights(matches)
    
    next_steps = [
        "Collect the evidence listed above.",
        "Compare your findings against the playbooks.",
        "Try the lowest-risk diagnostic action first.",
        "Verify the result and document your findings.",
    ]

    return "\n\n".join(
        [
            "# OpsForge Troubleshooting Plan",
            f"## Problem\n\n{problem.strip()}",
            f"## Investigation Path\n\n{insights}",
            "## Next Steps\n\n"
            + "\n".join(f"{index}. {step}" for index, step in enumerate(next_steps, 1)),
        ]
    )


def display_path(playbook: MarkdownDocument) -> str:
    """Format playbook path for display."""
    parts = playbook.path.parts
    if "playbooks" in parts:
        return "/".join(parts[parts.index("playbooks") :])
    return playbook.path.as_posix()
