from __future__ import annotations

import re
from dataclasses import dataclass

from .loader import MarkdownDocument


WORD_RE = re.compile(r"[a-z0-9]+")
STOP_WORDS = {
    "a", "an", "and", "but", "for", "in", "is", "it", "of", "on", "or",
    "the", "to", "with", "be", "are", "was", "were", "as", "at", "by",
}

# Words that are too common to indicate a real match
WEAK_WORDS = {
    "windows", "issue", "error", "problem", "fail", "failed", "fails",
    "check", "update", "system", "file", "data", "user", "network",
}


@dataclass
class Match:
    """A playbook match with scoring info."""
    playbook: MarkdownDocument
    score: int
    identity_score: int
    body_score: int
    reason: str


def tokenize(text: str) -> set[str]:
    return {word for word in WORD_RE.findall(text.lower()) if word not in STOP_WORDS}


def get_match_reason(
    query: set[str],
    identity_tokens: set[str],
    body_tokens: set[str],
    identity_match: set[str],
    body_match: set[str],
) -> str:
    """Explain why a playbook matched."""
    reasons = []
    
    # Identity matches are strong signals
    if identity_match:
        strong_identity = identity_match - WEAK_WORDS
        if strong_identity:
            matched = ", ".join(sorted(strong_identity)[:2])
            reasons.append(f"playbook name/path: {matched}")
        else:
            matched = ", ".join(sorted(identity_match)[:2])
            reasons.append(f"playbook name: {matched}")
    
    # Body matches
    if body_match:
        strong_body = body_match - WEAK_WORDS
        if strong_body:
            matched = ", ".join(sorted(strong_body)[:2])
            reasons.append(f"content: {matched}")
        elif reasons:  # Only add weak body match if we have other reasons
            matched = ", ".join(sorted(body_match)[:1])
            reasons.append(f"also has: {matched}")
    
    return " | ".join(reasons) if reasons else "weak match"


def is_weak_match(
    identity_match: set[str], body_match: set[str], total_score: int
) -> bool:
    """Check if a match is too weak to be useful."""
    # No identity match = weaker
    if not identity_match:
        # If only body match and it's all weak words, reject
        if body_match and body_match.issubset(WEAK_WORDS):
            return True
        # If only body match with few tokens, reject
        if body_match and len(body_match) <= 1:
            return True
    
    # If score is very low, it's weak
    if total_score < 2:
        return True
    
    return False


def match_playbooks(
    problem: str, playbooks: list[MarkdownDocument], limit: int = 3
) -> list[MarkdownDocument]:
    """Match playbooks to problem, returning top matches."""
    query = tokenize(problem)
    matches: list[Match] = []
    
    for playbook in playbooks:
        identity = f"{playbook.path.stem} {playbook.path.parent.name} {playbook.title}"
        identity_tokens = tokenize(identity)
        body_tokens = tokenize(playbook.content)
        
        # Find overlaps
        identity_match = query & identity_tokens
        body_match = query & body_tokens
        
        # Calculate scores
        identity_score = len(identity_match)
        body_score = len(body_match)
        total_score = (identity_score * 3) + body_score
        
        # Skip weak matches
        if is_weak_match(identity_match, body_match, total_score):
            continue
        
        if total_score > 0:
            reason = get_match_reason(
                query, identity_tokens, body_tokens, identity_match, body_match
            )
            matches.append(Match(
                playbook=playbook,
                score=total_score,
                identity_score=identity_score,
                body_score=body_score,
                reason=reason,
            ))
    
    # Filter to strong identity matches if any exist
    if any(m.identity_score > 0 for m in matches):
        matches = [m for m in matches if m.identity_score > 0]
    
    # Sort by score, then path
    matches.sort(key=lambda m: (-m.score, m.playbook.path.as_posix()))
    
    return [m.playbook for m in matches[:limit]]


def match_playbooks_with_reasons(
    problem: str, playbooks: list[MarkdownDocument], limit: int = 3
) -> list[Match]:
    """Match playbooks and return with match reasons."""
    query = tokenize(problem)
    matches: list[Match] = []
    
    for playbook in playbooks:
        identity = f"{playbook.path.stem} {playbook.path.parent.name} {playbook.title}"
        identity_tokens = tokenize(identity)
        body_tokens = tokenize(playbook.content)
        
        identity_match = query & identity_tokens
        body_match = query & body_tokens
        
        identity_score = len(identity_match)
        body_score = len(body_match)
        total_score = (identity_score * 3) + body_score
        
        if is_weak_match(identity_match, body_match, total_score):
            continue
        
        if total_score > 0:
            reason = get_match_reason(
                query, identity_tokens, body_tokens, identity_match, body_match
            )
            matches.append(Match(
                playbook=playbook,
                score=total_score,
                identity_score=identity_score,
                body_score=body_score,
                reason=reason,
            ))
    
    if any(m.identity_score > 0 for m in matches):
        matches = [m for m in matches if m.identity_score > 0]
    
    matches.sort(key=lambda m: (-m.score, m.playbook.path.as_posix()))
    return matches[:limit]
