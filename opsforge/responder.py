from __future__ import annotations

import re

from .loader import MarkdownDocument


def extract_section(content: str, section_name: str) -> str | None:
    """Extract a markdown section by heading name.
    
    Returns the content under the heading until the next same-level heading,
    or None if the section is not found.
    """
    # Match heading pattern (## Section Name or # Section Name)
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
    
    # Find the next heading at the same or higher level
    section_lines = []
    for i in range(section_start, len(lines)):
        line = lines[i]
        # Check if this is a heading at the same or higher level
        if line.startswith("#"):
            heading_match = re.match(r"^(#+)", line)
            if heading_match and len(heading_match.group(1)) <= heading_level:
                break
        section_lines.append(line)
    
    content = "\n".join(section_lines).strip()
    return content if content else None


def extract_symptoms_from_playbook(playbook: MarkdownDocument) -> list[str]:
    """Extract common symptoms from a playbook."""
    symptoms_text = extract_section(playbook.content, "Common Symptoms")
    if not symptoms_text:
        return []
    
    # Extract bullet points
    items = []
    for line in symptoms_text.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(line[2:].strip())
    return items[:3]  # Return first 3 symptoms


def extract_questions_from_playbook(playbook: MarkdownDocument) -> list[str]:
    """Extract initial diagnostic questions from a playbook."""
    questions_text = extract_section(playbook.content, "Initial Questions")
    if not questions_text:
        return []
    
    # Extract bullet points
    items = []
    for line in questions_text.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(line[2:].strip())
    return items[:3]  # Return first 3 questions


def extract_evidence_from_playbook(playbook: MarkdownDocument) -> list[str]:
    """Extract key evidence items to collect from a playbook."""
    evidence_text = extract_section(playbook.content, "Evidence to Collect")
    if not evidence_text:
        return []
    
    # Extract top-level bullet points and subsection headers
    items = []
    for line in evidence_text.splitlines():
        line = line.strip()
        # Get bullet points (not code blocks or sub-items)
        if line.startswith("- ") and not line.startswith("  "):
            items.append(line[2:].strip())
        # Get subsection headers (### level)
        elif line.startswith("### "):
            items.append(line[4:].strip())
    return items[:3]  # Return first 3 items


def build_playbook_insights(playbooks: list[MarkdownDocument]) -> str:
    """Build a concise summary pulling from matched playbooks."""
    if not playbooks:
        return "No specific playbook matched. Start with the general methodology."
    
    lines = []
    
    # List the matched playbooks
    lines.append("**Matched playbooks:**")
    for playbook in playbooks:
        lines.append(f"- {display_path(playbook)}")
    lines.append("")
    
    # Extract and show insights from first playbook
    if playbooks:
        pb = playbooks[0]
        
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
    """Build a troubleshooting response using matched playbook content."""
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


def display_path(playbook: MarkdownDocument) -> str:
    """Format the playbook path for display."""
    parts = playbook.path.parts
    if "playbooks" in parts:
        return "/".join(parts[parts.index("playbooks") :])
    return playbook.path.as_posix()
