"""Core agent implementations for the multi-agent demo."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class Agent(Protocol):
    name: str

    def act(self, task: str, context: str) -> str:
        """Perform one step toward solving the task."""


@dataclass
class PlannerAgent:
    """Creates an execution plan for a user task."""

    name: str = "planner"

    def act(self, task: str, context: str) -> str:
        return (
            f"Plan for task '{task}':\n"
            "1. Clarify requirements and expected output.\n"
            "2. Gather relevant technical facts.\n"
            "3. Produce a concrete implementation proposal.\n"
            "4. Validate quality and edge cases."
        )


@dataclass
class ResearcherAgent:
    """Provides technical insights based on the plan."""

    name: str = "researcher"

    def act(self, task: str, context: str) -> str:
        return (
            f"Research notes for '{task}':\n"
            "- Use deterministic rules to keep demo reproducible.\n"
            "- Separate each agent responsibility for clarity.\n"
            "- Capture agent outputs in shared memory for traceability."
        )


@dataclass
class CoderAgent:
    """Builds a draft solution from plan + research."""

    name: str = "coder"

    def act(self, task: str, context: str) -> str:
        return (
            f"Draft solution for '{task}':\n"
            "- Compose ordered agent pipeline.\n"
            "- Feed prior outputs as context to next agent.\n"
            "- Return a final response that includes all contributions."
        )


@dataclass
class ReviewerAgent:
    """Reviews draft for quality and acceptance criteria."""

    name: str = "reviewer"

    def act(self, task: str, context: str) -> str:
        checks = [
            "All agents produced output",
            "Output includes explicit execution flow",
            "Result is understandable without external dependencies",
        ]
        rendered_checks = "\n".join(f"- {item}" for item in checks)
        return f"Review for '{task}':\n{rendered_checks}\nStatus: APPROVED"
