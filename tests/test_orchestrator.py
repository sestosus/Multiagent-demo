from multiagent_demo.orchestrator import MultiAgentOrchestrator, run_demo


def test_orchestrator_runs_full_pipeline():
    result = MultiAgentOrchestrator().run("Create API integration plan")

    assert {"planner", "researcher", "coder", "reviewer", "final"}.issubset(result.keys())
    assert "Status: APPROVED" in result["reviewer"]
    assert "Final multi-agent answer" in result["final"]


def test_empty_task_rejected():
    orchestrator = MultiAgentOrchestrator()
    try:
        orchestrator.run("   ")
        raised = False
    except ValueError:
        raised = True

    assert raised


def test_run_demo_returns_final_text():
    output = run_demo("Write deployment checklist")
    assert "deployment checklist" in output.lower()
