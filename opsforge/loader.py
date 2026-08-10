from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MarkdownDocument:
    path: Path
    title: str
    content: str


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def read_markdown(path: Path) -> MarkdownDocument:
    content = path.read_text(encoding="utf-8").strip()
    title = path.stem.replace("-", " ").title()
    for line in content.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            break
    return MarkdownDocument(path=path, title=title, content=content)


def load_agent_docs(root: Path | None = None) -> list[MarkdownDocument]:
    base = (root or repo_root()) / "agent"
    if not base.exists():
        return []
    return [read_markdown(path) for path in sorted(base.glob("*.md"))]


def load_playbooks(root: Path | None = None) -> list[MarkdownDocument]:
    base = (root or repo_root()) / "playbooks"
    if not base.exists():
        return []
    paths = []
    for path in sorted(base.rglob("*.md")):
        relative = path.relative_to(base)
        if path.name == "index.md" or "templates" in relative.parts:
            continue
        paths.append(path)
    return [read_markdown(path) for path in paths]
