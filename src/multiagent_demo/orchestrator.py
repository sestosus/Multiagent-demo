"""Orchestrator that coordinates multiple specialized agents."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from .agents import CoderAgent, PlannerAgent, ResearcherAgent, ReviewerAgent


@dataclass
class MultiAgentOrchestrator:
    """Run a fixed pipeline of agents and aggregate their outputs."""

    agents: Iterable = field(
        default_factory=lambda: [
            PlannerAgent(),
            ResearcherAgent(),
            CoderAgent(),
            ReviewerAgent(),
        ]
    )

    def run(self, task: str) -> dict[str, str]:
        if not task.strip():
            raise ValueError("task must not be empty")

        shared_context = ""
        transcript: dict[str, str] = {}

        for agent in self.agents:
            output = agent.act(task=task, context=shared_context)
            transcript[agent.name] = output
            shared_context += f"\n[{agent.name}]\n{output}\n"

        transcript["final"] = self._build_final_response(task, transcript)
        return transcript

    @staticmethod
    def _build_final_response(task: str, transcript: dict[str, str]) -> str:
        return (
            f"Final multi-agent answer for: {task}\n\n"
            f"{transcript['planner']}\n\n"
            f"{transcript['researcher']}\n\n"
            f"{transcript['coder']}\n\n"
            f"{transcript['reviewer']}"
        )


def run_demo(task: str) -> str:
    """Helper used by the CLI."""
    orchestrator = MultiAgentOrchestrator()
    return orchestrator.run(task)["final"]
