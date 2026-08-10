from __future__ import annotations

from .loader import MarkdownDocument


SECTIONS = (
    "Problem",
    "Relevant Playbooks",
    "Observations",
    "Evidence Needed",
    "Likely Causes",
    "Lowest-Risk Next Steps",
    "Verification",
    "Documentation Notes",
)


def build_response(problem: str, playbooks: list[MarkdownDocument]) -> str:
    matched = "\n".join(
        f"- {display_path(playbook)} ({playbook.title})" for playbook in playbooks
    )
    if not matched:
        matched = "- No specific playbook matched. Start with the general methodology."

    evidence = [
        "exact symptoms and error messages",
        "when the issue started and what changed recently",
        "affected users, devices, services, or locations",
        "commands already run and their results",
    ]

    steps = [
        "Confirm the scope before changing anything.",
        "Collect the smallest evidence set needed for the next decision.",
        "Compare findings against the matched playbooks.",
        "Try the lowest-risk diagnostic action first.",
    ]

    return "\n\n".join(
        [
            "# OpsForge Troubleshooting Plan",
            f"## Problem\n\n{problem.strip()}",
            f"## Relevant Playbooks\n\n{matched}",
            "## Observations\n\n- Treat the user report as the starting point, not proof of root cause.",
            "## Evidence Needed\n\n" + "\n".join(f"- {item}" for item in evidence),
            "## Likely Causes\n\n- Rank likely causes after evidence is collected.",
            "## Lowest-Risk Next Steps\n\n"
            + "\n".join(f"{index}. {step}" for index, step in enumerate(steps, 1)),
            "## Verification\n\n- Confirm the symptom is gone and no new issue was introduced.",
            "## Documentation Notes\n\n- Record the evidence, action taken, result, and remaining risk.",
        ]
    )



def display_path(playbook: MarkdownDocument) -> str:
    parts = playbook.path.parts
    if "playbooks" in parts:
        return "/".join(parts[parts.index("playbooks") :])
    return playbook.path.as_posix()
