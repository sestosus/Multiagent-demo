"""Command-line interface for running the multi-agent demo."""

from __future__ import annotations

import argparse

from .orchestrator import run_demo


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the multi-agent demo")
    parser.add_argument("task", help="Task statement for the agents")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    print(run_demo(args.task))


if __name__ == "__main__":
    main()
