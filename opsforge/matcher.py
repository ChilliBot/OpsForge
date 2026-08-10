from __future__ import annotations

import re

from .loader import MarkdownDocument


WORD_RE = re.compile(r"[a-z0-9]+")
STOP_WORDS = {
    "a",
    "an",
    "and",
    "but",
    "for",
    "in",
    "is",
    "it",
    "of",
    "on",
    "or",
    "the",
    "to",
    "with",
}


def tokenize(text: str) -> set[str]:
    return {word for word in WORD_RE.findall(text.lower()) if word not in STOP_WORDS}


def match_playbooks(
    problem: str, playbooks: list[MarkdownDocument], limit: int = 3
) -> list[MarkdownDocument]:
    query = tokenize(problem)
    scored: list[tuple[int, int, str, MarkdownDocument]] = []
    for playbook in playbooks:
        identity = f"{playbook.path.stem} {playbook.path.parent.name} {playbook.title}"
        body = playbook.content
        identity_score = len(query & tokenize(identity))
        body_score = len(query & tokenize(body))
        score = (identity_score * 3) + body_score
        if score:
            scored.append((score, identity_score, playbook.path.as_posix(), playbook))

    if any(identity_score for _, identity_score, _, _ in scored):
        scored = [item for item in scored if item[1] > 0]

    scored.sort(key=lambda item: (-item[0], item[2]))
    return [playbook for _, _, _, playbook in scored[:limit]]
