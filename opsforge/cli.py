from __future__ import annotations

import argparse
from pathlib import Path

from .loader import load_agent_docs, load_playbooks, repo_root
from .matcher import match_playbooks
from .responder import build_response


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="opsforge")
    subparsers = parser.add_subparsers(dest="command", required=True)

    ask = subparsers.add_parser("ask", help="Create a local troubleshooting plan")
    ask.add_argument("problem", help="Problem or symptom to investigate")
    ask.add_argument(
        "--root",
        type=Path,
        default=repo_root(),
        help="Repository root containing agent/ and playbooks/",
    )
    ask.add_argument(
        "--out",
        type=Path,
        help="Save the troubleshooting plan as a Markdown file",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "ask":
        load_agent_docs(args.root)
        playbooks = load_playbooks(args.root)
        matched = match_playbooks(args.problem, playbooks)
        response = build_response(args.problem, matched)
        print(response)

        if args.out:
            try:
                args.out.parent.mkdir(parents=True, exist_ok=True)
                args.out.write_text(f"{response}\n", encoding="utf-8")
            except OSError as error:
                parser.error(f"could not save report to {args.out}: {error}")
        return 0

    parser.error(f"unknown command: {args.command}")
    return 2
