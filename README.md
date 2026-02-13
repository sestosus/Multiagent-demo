# Multi-Agent Demo (Working Example)

This repository contains a complete and runnable multi-agent setup in Python.

## Agents

The demo includes four specialized agents:

1. **Planner**: creates an execution plan.
2. **Researcher**: adds technical guidance.
3. **Coder**: drafts an implementation approach.
4. **Reviewer**: validates quality and approves output.

An orchestrator runs the agents sequentially, shares context between them, and builds a final answer.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e . pytest
pytest
python -m multiagent_demo.cli "Build a reliable multi-agent architecture"
```

## Why this is a real working demo

- It is executable via a CLI.
- It has automated tests.
- It rejects invalid input (empty task).
- It produces deterministic, inspectable output for every agent.
