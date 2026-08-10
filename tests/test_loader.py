from opsforge.loader import load_agent_docs, load_playbooks


def test_load_agent_docs_finds_markdown_files():
    docs = load_agent_docs()

    assert docs
    assert any(doc.path.name == "system-prompt.md" for doc in docs)


def test_load_playbooks_finds_nested_markdown_files():
    playbooks = load_playbooks()

    assert playbooks
    assert any("windows-update.md" in doc.path.as_posix() for doc in playbooks)
